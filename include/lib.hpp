#pragma once

#include <random>
#include <vector>

#include "agent.hpp"

struct Candle {
  double open;
  double high;
  double low;
  double close;
  double volume;
  int demand;
};

class MarketSimulation {
public:
  MarketSimulation(float initial_price, int seed);
  float current_price;
  Candle generate_candle();

private:
  static const int STEPS_PER_CANDLE = 5;
  static const int NUM_AGENTS = 50;
  static const float PRICE_SENSITIVITY;
  static const float VOLATILITY;
  std::vector<float> price_history;
  std::vector<Agent> agents;
  std::vector<int> agent_orders;
  int step = 0;
  // normal distribution
  std::mt19937 gen; // Mersenne Twister engine
  std::normal_distribution<float> volatility_normal_dist{0, VOLATILITY};
  std::uniform_int_distribution<int> agent_seed_select{0, 100};
};
