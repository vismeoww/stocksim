#include "lib.hpp"
#include <algorithm>

Candle MarketSimulation::generate_candle() {
  Candle candle;
  candle.open = current_price;
  for (int i = 0; i < STEPS_PER_CANDLE; i++) {
    // Simulated Agent Net Demand (Random walk for demo)
    double change = std::rand() % 100 - 50;
    current_price = std::max(1.0, current_price + change);
    candle.close = current_price;
    candle.high = std::max(candle.open, candle.close);
    candle.low = std::min(candle.open, candle.close);
  }
  candle.volume = std::rand() % 1000;
  return candle;
}
