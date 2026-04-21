import matplotlib.pyplot as plt
import pandas as pd
import mplfinance as mpf
import matplotlib.animation as animation
import numpy as np
import random
from datetime import datetime, timedelta
from agent import Agent

# --- Simulation Parameters ---
INITIAL_PRICE = 100.0
NUM_AGENTS = 50
PRICE_SENSITIVITY = 0.1  # How much volume affects price
VOLATILITY = 0.05
N_VIEW = 100           # Number of candles to show
ITER = 10   # number of iterations for a single candle


# Initialize Agents
agents = ([Agent('trend') for _ in range(15)] + 
          [Agent('revert') for _ in range(15)] + 
          [Agent('noise') for _ in range(20)])

prices = [INITIAL_PRICE]


def generate_candle():
    global prices

    open_p = prices[-1]
    high_p = open_p
    low_p = open_p
    total_volume = 0
    for _ in range(ITER):
        # 1. Collect all orders (Sum of Demand)
        # Positive = Buy demand, Negative = Sell pressure
        orders = [a.get_order(prices) for a in agents]
        net_demand = sum(orders)
        total_volume += sum(abs(o) for o in orders)
        # 2. Price Discovery Logic
        # Price Change = (Net Demand * Sensitivity) + Random Noise
        change = (net_demand * PRICE_SENSITIVITY) + np.random.normal(0, VOLATILITY)
        new_price = max(1.0, prices[-1] + change)
        prices.append(new_price)
        close_p = prices[-1]
        high_p = max(high_p, close_p)
        low_p = min(low_p, close_p)
    timestamp = datetime.now() 
    point = {
            'Date': timestamp,
            'Open': open_p,
            'High': high_p,
            'Low': low_p,
            'Close': close_p,
            'Volume': total_volume # Simulated volume
        }
    return point


data_list = [generate_candle() for _ in range(N_VIEW)]

fig, axlist = mpf.plot(
    pd.DataFrame(data_list).set_index('Date'),
    type='candle',
    style='charles',
    returnfig=True,
    title="Live Agent Market (mplfinance)",
    volume=True
)

def update(frame):
    new_candle = generate_candle()
    data_list.append(new_candle)
    
    current_window = data_list[-N_VIEW:]
    df = pd.DataFrame(current_window).set_index('Date')
    
    axlist[0].clear() # Candle axis
    axlist[2].clear() # Volume axis
    
    mpf.plot(
        df,
        type='candle',
        ax=axlist[0],
        volume=axlist[2],
        style='charles'
    )


ani = animation.FuncAnimation(fig, update, interval=0, cache_frame_data=False)
plt.show()
