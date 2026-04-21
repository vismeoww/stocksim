#pragma once

#include <vector>
#include <random>

struct Candle {
  double open;
  double high;
  double low;
  double close;
  double volume;
};

enum Strategy { TREND, REVERT, NOISE };

class Agent {
public:
  Agent(Strategy strategy) : strategy(strategy) {}
  Strategy strategy;
  float holdings;
  float cash;
  int get_order(const std::vector<float> &price_history);
};

class MarketSimulation {
public:
  MarketSimulation(float initial_price);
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
  static std::mt19937 gen; // Mersenne Twister engine
  std::normal_distribution<float> distribution{0, VOLATILITY};
};
