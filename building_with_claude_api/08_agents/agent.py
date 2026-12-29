from academy.chat import add_user_message
from academy.conversation import run_conversation
STOCK = {"brake pads": 2, "chain": 0, "tyre": 5}

def check_stock(part) -> int:
    if not part:
        raise ValueError("Please provide the part you would like to check the availablity")
    if part not in STOCK:
        raise ValueError(f"We don't sell {part}. Available parts: {', '.join(STOCK)}")
    
    return STOCK[part]

def sell_part(part, quantity) -> int :
    if not quantity:
        raise ValueError(f"Please provide how many pieces of {part} you wish to sell")
    if quantity < 0 :
        raise ValueError("The value needs to be a positive integer")
    
    stock_quantity = check_stock(part)
    
    if(quantity > stock_quantity) :
        raise ValueError(f"We unfortunately have not enough {part} to fullfill the order. Only {stock_quantity} left in stock")
    
    confirm = input(f"Sell {quantity} x {part}? (y/n) ")
    if confirm.strip().lower() != "y" :
        raise ValueError("The customer declined the purchase")

    STOCK[part] = stock_quantity - quantity
    return STOCK[part]

check_stock_schema = {
    "name": "check_stock",
    "description": "Returns how many of a bike part are in stock. Use it before selling a part or answering questions about availability.",
    "input_schema": {
        "type": "object",
        "properties": {
            "part": {"type": "string", "description": "Name of the part, e.g. 'brake pads'"},
        },
        "required": ["part"],
    },
}
sell_part_schema = {
    "name": "sell_part", 
    "description": "Sells a bike part: lowers the stock and returns how many are left. It checks if there are enough parts available left in stock and returns how many of a bike parts are left in stock after a purchase. The quantity must be a positive number and the part must be in the stock",
    "input_schema": {
        "type": "object",
        "properties": {
            "part": {"type": "string", "description": "Name of the part, e.g. 'brake pads'"},
            "quantity": { "type": "integer", "description": "The amount of items wished to be purchased" }
        },
        "required": ["part", "quantity"],  
    }
}
prompt = """
Act as a sale agent who needs to check the availability of a part in stock and make the purchase. 
If the part is not found but you can see that it's only an obvious typo, ask if your educated guess is correct before you go ahead and complete the purchase.
"""

    
def main():
    messages = []
    while True :
        text = input("> ")
        if not text.strip():
            continue
        if text.strip().lower() == "quit":
            break
        add_user_message(messages, text)
        run_conversation(messages, system=prompt, tools=[check_stock_schema, sell_part_schema], functions={"sell_part": sell_part, "check_stock": check_stock})
    
    
if __name__ == "__main__":
    main()