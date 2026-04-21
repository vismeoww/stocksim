import matplotlib.pyplot as plt
import pandas as pd
import mplfinance as mpf
import matplotlib.animation as animation
from datetime import datetime, timedelta
from stocksim import MarketSimulation,Candle
import numpy as np

# --- Simulation Parameters ---
INITIAL_PRICE = 100.0
NUM_AGENTS = 50
PRICE_SENSITIVITY = 0.1  # How much volume affects price
VOLATILITY = 0.05
N_VIEW = 250           # Number of candles to show



market = MarketSimulation(initial_price=INITIAL_PRICE, seed=np.random.randint(0,1000))

def generate_candle():
    global prices
    global market
    c = market.generate_candle()
    open_p = c.open
    high_p = c.high
    low_p = c.low
    close_p = c.close
    total_volume = c.volume
    timestamp = datetime.now()
    point = {
            'Date': timestamp,
            'Open': open_p,
            'High': high_p,
            'Low': low_p,
            'Close': close_p,
            'Volume': total_volume 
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
