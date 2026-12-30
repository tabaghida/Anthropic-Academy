import asyncio
import os
from pathlib import Path
import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")
async def connect() : 
    return await psycopg.AsyncConnection.connect(
        host="localhost",
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=5
    )
async def get_quantity(part: str) -> int | None:
    return await fetch_value("select quantity from stock where part = %s", (part,))

async def get_low_stock(threshold : int ) -> list[str] :        
    return  await fetch_column("select part from stock where quantity <= %s order by part", (threshold,))

async def get_parts() -> list[str] : 
    return  await fetch_column("select part from stock order by part")
async def sell(part:str, quantity:int) -> int | None :
    return await fetch_value(
"""
update stock
set quantity = quantity - %s
where part = %s and quantity >= %s
returning quantity
""", [quantity, part, quantity]
)


async def fetch_column(sql, params=()):
    async with await connect() as conn:
        cur = await conn.execute(sql, params)
        rows = await cur.fetchall()
        return [row[0] for row in rows]
    
async def fetch_value(sql, params=()): # type: ignore
    async with await connect()  as conn :
        cur = await conn.execute(sql, params)
        row = await cur.fetchone()
        return None if row is None else row[0]




async def main():
    print(await get_low_stock(2))
    print(await get_parts())
    print(await get_quantity("tyre"))
   
        
if __name__ == "__main__" :
    asyncio.run(main())  
         
    