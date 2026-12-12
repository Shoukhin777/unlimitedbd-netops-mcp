# Created and owned by Shoukhin.
from typing import Any
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
import core
mcp=MCPServer("unlimitedbd-netops-mcp",version="0.1.0",instructions="Read-only diagnostics from the local host. Interface names are local information.")
READ=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)
@mcp.tool(annotations=READ,structured_output=True)
def list_interfaces()->dict[str,Any]:
    """List local interface names and indices, without addresses."""
    return core.interface_inventory()
@mcp.tool(annotations=READ,structured_output=True)
def read_interface_counters()->dict[str,Any]:
    """Read cumulative Linux interface counters, or report unsupported."""
    return core.interface_counters()
if __name__=="__main__":mcp.run(transport="stdio")
