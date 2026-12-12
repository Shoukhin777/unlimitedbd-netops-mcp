# UnlimitedBD NetOps MCP

Created and owned by Shoukhin.

Serve local read-only network interface inventory and Linux cumulative interface counters through a narrowly scoped MCP server.

## Install and use

Use a new Python virtual environment and install the pinned official MCP SDK using `python -m pip install -r requirements.txt`. Launch from an MCP host that supports local stdio subprocesses. Set the host command to the environment Python interpreter, with the absolute server.py path as an argument. The server speaks MCP on stdout; it is not an interactive shell. No HTTP listener is started.

```sh
python server.py
```

## MCP tools

- `list_interfaces`: example arguments `{}`
- `read_interface_counters`: example arguments `{}`

## Testing

`python -m unittest -v` runs core and actual subprocess MCP client tests; protocol tests are skipped if the SDK is not installed. Install the pinned dependency for complete verification.

## AI integration

Input: No filesystem paths, URLs, addresses or shell commands are accepted. Counters are read from the fixed Linux procfs interface table.

Output: Local interface names and indices, plus Linux receive/transmit bytes, packets, errors and drops; explicit unsupported status on other systems.

Limitations: Local stdio only; no remote monitoring, configuration changes, packet capture, IP addresses, MAC addresses, traffic contents or probing. Interface names may reveal local topology; only connect trusted clients. Windows supports interface enumeration but not the Linux counter reader.

Read-only tool annotations are informational; trust and authorization are the operator’s responsibility. Use only authorized data and trusted local clients. No ChatGPT or Claude connection has been provisioned by this package.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Mcp #NetworkMonitoring #Netops #Linux #Windows #Telemetry #Python #UnlimitedbdLabs #Automation #OpenSource

## License

MIT. See LICENSE. The MCP SDK is installed separately and retains its own license.
