from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from typing import Any
from stock import get_quantity, get_parts, get_low_stock, sell
import seqlog
import logging
seqlog.set_global_log_properties(Application="bike-shop")
seqlog.log_to_seq(
    server_url="http://localhost:5341/",
    level=logging.INFO,
    auto_flush_timeout=1,
    additional_handlers=[logging.StreamHandler()],
)
logger : Any = logging.getLogger("bike-shop")



mcp = MCPServer("bike-shop")

@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=True,destructive_hint=False
    ),
)
async def check_stock(part: str) -> int | None: 
    """Returns how many of a bike part are in stock. Use it before selling a part or answering questions about availability."""
    part = part.strip().lower()
    stock = await get_parts();
    logger.info("requested availability for {Part}", Part=part)
    if not part:
        raise ToolError("Please provide the part you would like to check the availablity")
    if part not in stock:
        raise ToolError(f"We don't sell {part}. Available parts: {', '.join(stock)}")
    parts_left = await get_quantity(part)
    return parts_left

@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=False,destructive_hint=True
    )
)
async def sell_part(part: str, quantity: int) -> int | None:
    """Sells a bike part and returns how many are left. Only use it when the customer has clearly asked to buy. This can't be undone."""
    part = part.strip().lower()
    if not quantity:
        raise ToolError(f"Please provide how many pieces of {part} you wish to sell")
    if quantity < 0 :
        raise ToolError("The value needs to be a positive integer")
        
    stock_quantity = await check_stock(part)
    left = await sell(part, quantity)

    if left is None:
        logger.warning(
            "Not enough stock: wanted {Quantity} x {Part}, {Left} left",
            Quantity=quantity,
            Part=part,
            Left=stock_quantity,
        )
        raise ToolError(f"We don't have enough {part}. Only {stock_quantity} left in stock")

    logger.info(
        "Sold {Quantity} x {Part}, {Left} left",
        Quantity=quantity,
        Part=part,
        Left=left,
    )
    return left

if __name__ == "__main__" :
    mcp.run()
