import os
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce

from dotenv import load_dotenv

# Load variables from .env into environment
load_dotenv()

# 1. Initialize your Alpaca Paper Trading Client
# Make sure to use your Paper API keys, NOT your live keys
# API_KEY = "YOUR_PAPER_API_KEY"
# SECRET_KEY = "YOUR_PAPER_SECRET_KEY"
API_KEY = os.getenv('ALPACA_PAPER_API_KEY')
print(f"Using Alpaca API Key: {API_KEY}...")  # Print first 5 chars for verification
SECRET_KEY = os.getenv("ALPACA_PAPER_SECRET_KEY")
print(f"Using Alpaca Secret Key: {SECRET_KEY}...")  # Print first 5 chars for verification

# By setting paper=True, we ensure this hits the virtual simulator and not the real stock market
trading_client = TradingClient(API_KEY, SECRET_KEY, paper=True)

# 2. Verify account details (Buying power, etc.)
account = trading_client.get_account()
print(f"Account Status: {account.status}")
print(f"Virtual Buying Power: ${account.buying_power}")

market_order = input("Do you want to BUY or SELL? (Enter 'BUY' or 'SELL'): ").strip().upper()

if market_order not in ['BUY', 'SELL']:
    exit()
else:
    ticker = input("Enter the stock ticker or company name: ")
    units = int(input("Enter the quantity to trade: "))    


# 3. Define the trade parameters
# We will buy 1 share of AAPL at market price
if market_order == 'BUY':
    market_order_data = MarketOrderRequest(
    symbol=ticker,
    qty=units,
    side=OrderSide.BUY,
    time_in_force=TimeInForce.DAY
                                           )
    
elif market_order == 'SELL':
    market_order_data = MarketOrderRequest(
    symbol=ticker,
    qty=units,
    side=OrderSide.SELL,
    time_in_force=TimeInForce.DAY
                                           )    

# 4. Execute the paper trade
try:
    trade = trading_client.submit_order(order_data=market_order_data)
    print(f"\nSuccessfully executed paper trade!")
    print(f"Order ID: {trade.id}")
    print(f"Asset: {trade.symbol} | Quantity: {trade.qty} | Status: {trade.status}")
except Exception as e:
    print(f"An error occurred while placing the order: {e}")
