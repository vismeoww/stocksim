#include "lib.hpp"
#include <pybind11/pybind11.h>

namespace py = pybind11;

PYBIND11_MODULE(stocksim, m) {
  py::class_<MarketSimulation>(m, "MarketSimulation")
      .def(py::init<float, int>()
          ,py::arg("initial_price") = 100.0f
          ,py::arg("seed") = 1)
      .def("generate_candle", &MarketSimulation::generate_candle);
  py::class_<Candle>(m, "Candle")
      .def(py::init<>())
      .def_readwrite("open", &Candle::open)
      .def_readwrite("high", &Candle::high)
      .def_readwrite("low", &Candle::low)
      .def_readwrite("close", &Candle::close)
      .def_readwrite("volume", &Candle::volume)
      .def_readwrite("demand", &Candle::demand);
}
