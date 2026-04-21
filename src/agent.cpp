#include "agent.hpp"

#include <random>

Agent::Agent(Strategy strategy, int seed) {
  gen = std::mt19937(seed);
  strategy = strategy;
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
    return current_price < avg ? 1 : -1;
  }
  // Noise
  return (noise_select(gen) - 1);
}
