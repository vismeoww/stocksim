import pandas as pd
import numpy as np
import mplfinance as mpf
import datetime

def generate_stock_data(days=50,granularity=24):
    """Generates synthetic OHLC data using a random walk."""
    # np.random.seed(42)  # For reproducible results
    
    # Starting parameters
    price = 150.0
    data = []
    current_date = datetime.datetime.now()

    for i in range(days):
        # Calculate daily movement
        # change = np.random.normal(0, 2) 
        # open_p = price
        # close_p = price + change
        # high_p = max(open_p, close_p) + abs(np.random.normal(1, 0.5))
        # low_p = min(open_p, close_p) - abs(np.random.normal(1, 0.5))
        open_p = price 
        high_p = price 
        low_p = price
        for i in range(granularity):
            price = price + np.random.normal(0, 2)
            high_p = max(high_p, price)
            low_p = min(low_p, price)
        close_p = price
            
        
        data.append([current_date, open_p, high_p, low_p, close_p])
        
        # Setup for next day
        price = close_p
        current_date += datetime.timedelta(days=1)

    # Create DataFrame
    df = pd.DataFrame(data, columns=['Date', 'Open', 'High', 'Low', 'Close'])
    df.set_index('Date', inplace=True)
    return df

# 1. Generate the data
df = generate_stock_data(60)

# 2. Visualize with mplfinance
# 'type=candle' handles the OHLC logic automatically
# 'style=charles' provides the classic green/red look
mpf.plot(df, type='candle', style='charles', 
         title='Simulated Stock Market',
         ylabel='Price ($)',
         volume=False, 
         mav=(7, 14)) # Includes 7-day and 14-day Moving Averages
