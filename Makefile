# print out the mcp spec for testing. Requires jq to be installed
.PHONY: mcp-inspect-jq
mcp-inspect-jq:
	printf '%s\n' \
	'{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"test","version":"0.1"}}}' \
	'{"jsonrpc":"2.0","method":"notifications/initialized"}' \
	'{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
	| finopspp mcp | jq .

# pretty much the same as mcp-inspect-jq, but uses fx to add a nice
# pager for closer inspection
.PHONY: mcp-inspect-fx
mcp-inspect-fx:
	printf '%s\n' \
	'{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"test","version":"0.1"}}}' \
	'{"jsonrpc":"2.0","method":"notifications/initialized"}' \
	'{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
	| finopspp mcp | fx
