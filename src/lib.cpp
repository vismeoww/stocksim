#include "lib.hpp"
#include <algorithm>


MarketSimulation::MarketSimulation(float initial_price, int seed) {
  gen = std::mt19937(seed);
  current_price = initial_price;
  for (int i = 0; i < NUM_AGENTS; i++) {
    if (i < (NUM_AGENTS * 0.4)) {
      agents.push_back(Agent(NOISE, agent_seed_select(gen)));
    } else if (i < (NUM_AGENTS * 0.8)) {
      agents.push_back(Agent(REVERT, agent_seed_select(gen)));
    } else {
      agents.push_back(Agent(TREND, agent_seed_select(gen)));
    }
    agent_orders.push_back(0);
  }
}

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
    double change = (demand * PRICE_SENSITIVITY) + volatility_normal_dist(gen);
    current_price = std::max(1.0, current_price + change);
    price_history.push_back(current_price);
    candle.close = current_price;
    candle.high = std::max(candle.open, candle.close);
    candle.low = std::min(candle.open, candle.close);
    candle.demand = demand;
  }
  candle.volume = volume;
  return candle;
}
