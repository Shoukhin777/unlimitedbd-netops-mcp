# Created and owned by Shoukhin.
"""Read local interface metadata, with no network communication."""
import socket,platform
from pathlib import Path
MAX_INTERFACES=4096
MAX_BYTES=1024*1024
FIELDS=("rx_bytes","rx_packets","rx_errors","rx_dropped","tx_bytes","tx_packets","tx_errors","tx_dropped")
def interface_inventory():
    raw=socket.if_nameindex()
    if len(raw)>MAX_INTERFACES:raise ValueError("interface inventory exceeds limit")
    return {"interfaces":[{"index":i,"name":n} for i,n in sorted(raw)]}
def parse_linux_counters(text):
    if not isinstance(text,str) or len(text)>MAX_BYTES:raise ValueError("counter inventory exceeds limit")
    lines=text.splitlines()
    if len(lines)<2 or "Receive" not in lines[0] or "Transmit" not in lines[0]:raise ValueError("invalid procfs header")
    rows=[];seen=set()
    for line in lines[2:]:
        if not line.strip():continue
        name,sep,body=line.rpartition(":");name=name.strip()
        fields=body.split()
        if not sep or not name or len(name)>256 or name in seen or len(fields)!=16 or any(not v.isascii() or not v.isdecimal() or len(v)>20 for v in fields):
            raise ValueError("invalid interface row")
        nums=[int(v) for v in fields]
        if any(v>2**64-1 for v in nums):raise ValueError("counter out of bounds")
        seen.add(name)
        rows.append({"name":name,**dict(zip(FIELDS,nums[:4]+nums[8:12]))})
        if len(rows)>MAX_INTERFACES:raise ValueError("too many interfaces")
    return {"supported":True,"interfaces":sorted(rows,key=lambda r:r["name"])}
def interface_counters():
    if platform.system()!="Linux":return {"supported":False,"reason":"linux_procfs_required","interfaces":[]}
    try:
        with Path("/proc/net/dev").open("rb") as f:raw=f.read(MAX_BYTES+1)
        if len(raw)>MAX_BYTES:raise ValueError("counter inventory exceeds limit")
        return parse_linux_counters(raw.decode("utf-8"))
    except (OSError,UnicodeError,ValueError):return {"supported":False,"reason":"counter_source_unavailable_or_invalid","interfaces":[]}
