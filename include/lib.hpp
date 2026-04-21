#pragma once

struct Candle {
    double open;
    double high;
    double low;
    double close;
    double volume;
};

class MarketSimulation {
public:
    MarketSimulation() = default;
    float current_price = 100.0;
    Candle generate_candle();
private:
    static const int STEPS_PER_CANDLE = 5;
};
