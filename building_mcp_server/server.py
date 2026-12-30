from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
STOCK = {"brake pads": 2, "chain": 0, "tyre": 5}



mcp = MCPServer("bike-shop")

@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=True,destructive_hint=False
    ),
)
async def check_stock(part: str) -> int: 
    
    part = part.strip().lower()
    
    """Returns how many of a bike part are in stock. Use it before selling a part or answering questions about availability."""
    if not part:
        raise ToolError("Please provide the part you would like to check the availablity")
    if part not in STOCK:
        raise ToolError(f"We don't sell {part}. Available parts: {', '.join(STOCK)}")
    return STOCK[part]
if __name__ == "__main__" :
    mcp.run()
