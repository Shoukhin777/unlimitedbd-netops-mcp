# Created and owned by Shoukhin.
import unittest,sys,json
from pathlib import Path
try:
    from mcp import Client,StdioServerParameters
except ImportError:
    Client=None

def params():
    return StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("server.py"))]+[],cwd=str(Path(__file__).parent))

@unittest.skipIf(Client is None,"MCP SDK dependency unavailable")
class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovery(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.list_tools()
            self.assertEqual(set(t.name for t in result.tools),set(["list_interfaces","read_interface_counters"]))
            self.assertTrue(all(t.annotations.read_only_hint is True and t.annotations.destructive_hint is False for t in result.tools))
    async def test_call_1(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("list_interfaces",json.loads("{}"))
            self.assertFalse(result.is_error)
            data=result.structured_content
            self.assertIsInstance(data,dict)
            self.assertIsInstance(data["interfaces"],list)
    async def test_call_2(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("read_interface_counters",json.loads("{}"))
            self.assertFalse(result.is_error)
            data=result.structured_content
            self.assertIsInstance(data,dict)
            self.assertIs(type(data["supported"]),bool)
    async def test_unknown_tool(self):
        async with Client(params(),read_timeout_seconds=10) as client:
            result=await client.call_tool("not_a_registered_tool",{})
            self.assertTrue(result.is_error)
