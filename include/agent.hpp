#pragma once

#include <vector>
#include <random>

enum Strategy { TREND, REVERT, NOISE };

class Agent {
public:
  Agent(Strategy strategy, int seed); 
  int get_order(const std::vector<float> &price_history);
private:
  Strategy strategy;
  float holdings;
  float cash;
  std::mt19937 gen; // Mersenne Twister engine
  std::uniform_int_distribution<int> noise_select{0, 2};
};
