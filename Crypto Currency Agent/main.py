# Crypto Currency Agent

from agents import Agent, Runner, function_tool
import requests
from connection import config


@function_tool
def usd_to_pkr() -> str:
    return "Today USD to PKR rate is 1 USD = 280 PKR."


@function_tool
def get_all_coins() -> list[dict]:
    """Fetches real-time prices of all coins."""
    url = "https://api.binance.com/api/v3/ticker/price"
    try:
        response = requests.get(url, timeout = 5)
        response.raise_for_status()
        data = response.json()
        return data[:10]
    except Exception as e:
        return f"Error fetching coins: {e}."
    
@function_tool
def get_coin_by_symbol(symbol:str) -> dict:
    """
    Fetches the price of the specific cryptocurrency by symbol from Binance.
    Example symbol: "BTCUSDT" for Bitcoin. "ETHUSDT" for Ethereum.
    """

    if not symbol.upper().endswith("USDT"):
        symbol = symbol.upper() + "USDT"

    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    try:
        response = requests.get(url, timeout = 5)
        response.raise_for_status()
        data = response.json()
        return data
    except Exception as e:
        return f"Error Fetching coins by symbol: {e}."

### Crypto Agent ###

agent = Agent(
    name = "Crypto Data Agent",
    instructions = 
    """
    You are a helpful assistant. 
    You can fetch real-time cryptocurrency prices for Binance.
    """,
    tools = [usd_to_pkr, get_all_coins, get_coin_by_symbol]

)

result = Runner.run_sync(agent, 
                        "What is the current price of BTCUSDT?",
                        run_config = config
                        )
##For all coins
# result = Runner.run_sync(agent,
#                         "Show me all coins?",
#                         run_config = config
#                         )

##For a singlecoin
# result = Runner.run_sync(agent,
#                         "What is the current price of ETHUSDT?",
#                         run_config = config
#                         )

print(result.final_output)



