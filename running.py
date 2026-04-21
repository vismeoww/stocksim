#!/usr/bin/env python3

import pandas as pd
import numpy as np
import mplfinance as mpf
import matplotlib.animation as animation
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

granularity = 24

# --- Setup Initial Data ---
def get_new_price(last_close):
    # change = np.random.normal(0, 2)
    # open_p = last_close
    # close_p = open_p + change
    # high_p = max(open_p, close_p) + abs(np.random.normal(0.5, 0.2))
    # low_p = min(open_p, close_p) - abs(np.random.normal(0.5, 0.2))
    open_p = last_close
    high_p = last_close
    low_p = last_close
    for i in range(granularity):
        last_close = last_close + np.random.normal(0, 2)
        high_p = max(high_p, last_close)
        low_p = min(low_p, last_close)
    close_p = last_close
    return open_p, high_p, low_p, close_p

# Start with 20 days of historical data
data = []
current_date = datetime.now()
price = 150.0

for i in range(20):
    o, h, l, c = get_new_price(price)
    data.append([current_date, o, h, l, c])
    price = c
    current_date += timedelta(days=1)

df = pd.DataFrame(data, columns=['Date', 'Open', 'High', 'Low', 'Close'])
df.set_index('Date', inplace=True)

# --- Animation Setup ---
fig, axes = mpf.plot(df, type='candle', style='charles', returnfig=True)
ax = axes[0]

def update(frame):
    global df, price, current_date
    
    # 1. Generate one new day of data
    o, h, l, c = get_new_price(price)
    price = c
    current_date += timedelta(days=1)
    
    new_row = pd.DataFrame([[o, h, l, c]], 
                           columns=['Open', 'High', 'Low', 'Close'], 
                           index=[current_date])
    
    # 2. Append to our DataFrame
    df = pd.concat([df, new_row])
    
    # 3. Limit to the last 40 days so the chart doesn't get too crowded
    df_slice = df.tail(180)
    
    # 4. Clear and Redraw
    ax.clear()
    mpf.plot(df_slice, type='candle', ax=ax, style='charles')

# interval=500 means the chart updates every 500ms (0.5 seconds)
ani = animation.FuncAnimation(fig, update, interval=0)

plt.show()
