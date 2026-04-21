import random

class Agent:
    def __init__(self, strategy):
        self.strategy = strategy  # 'trend' or 'revert'
        self.holdings = 10
        self.cash = 1000.0

    def get_order(self, price_history):
        if len(price_history) < 5:
            return 0 # Not enough data to decide
        
        current_price = price_history[-1]
        
        if self.strategy == 'trend':
            # Buy if price is higher than 3 steps ago
            return 1 if current_price > price_history[-3] else -1
        
        elif self.strategy == 'revert':
            # Buy if price is below the 5-day average
            avg = sum(price_history[-5:]) / 5
            return 1 if current_price < avg else -1
        
        return random.choice([-1,0, 1]) # Noise
