#include "lib.hpp"
#include <algorithm>

MarketSimulation::MarketSimulation(float initial_price) {
  current_price = initial_price;
  for (int i = 0; i < NUM_AGENTS; i++) {
    if (i < 25) {
      agents.push_back(Agent(NOISE));
    } else if (i < 40) {
      agents.push_back(Agent(REVERT));
    } else {
      agents.push_back(Agent(TREND));
    }
    agent_orders.push_back(0);
  }
}

std::mt19937 MarketSimulation::gen(std::random_device{}());
const float MarketSimulation::PRICE_SENSITIVITY = 0.1;
const float MarketSimulation::VOLATILITY = 0.05;

Candle MarketSimulation::generate_candle() {
  Candle candle;
  int volume = 0;
  candle.open = current_price;
  for (int i = 0; i < STEPS_PER_CANDLE; i++) {
    int demand = 0;
    for (int j = 0; j < agents.size(); j++) {
      agent_orders[j] = agents[j].get_order(price_history);
      demand += agent_orders[j];
      volume += std::abs(agent_orders[j]);
    }
    double change = std::rand() % 100 - 50;
    current_price = std::max(1.0, current_price + change);
    change = (demand * PRICE_SENSITIVITY) + distribution(gen);
    candle.close = current_price;
    candle.high = std::max(candle.open, candle.close);
    candle.low = std::min(candle.open, candle.close);
  }
  candle.volume = volume;
  return candle;
}

int Agent::get_order(const std::vector<float> &price_history) {
  if (price_history.size() < 5) {
    return 0; // Not enough data to decide
  }

  float current_price = price_history.back();
  int price_index = price_history.size() - 1;

  if (strategy == TREND) {
    // Buy if price is higher than 3 steps ago
    for (int i = price_index; i > price_index - 3 && i >= 0; i--) {
      if (current_price < price_history[i]) {
        return -1;
      }
    }
    return 1;
    // return current_price > price_history.back() - 3;
  } else if (strategy == REVERT) {
    // Buy if price is below the 5-day average
    float avg = 0;
    int c = 0;
    for (int i = price_index; i > price_index - 5 && i >= 0; i--) {
      avg += price_history[i];
      c++;
    }
    avg /= c;
    return current_price < avg;
  }
  // Noise
  return (rand() % 3) - 1;
}
