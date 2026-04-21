cmake_minimum_required(VERSION 3.12)
project(stocksim)

# compile commands json for lsp
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# 1. Find Python first
find_package(Python COMPONENTS Interpreter Development REQUIRED)

# 2. Get the pybind11 path and FORCE it into the cache
execute_process(
    COMMAND "${Python_EXECUTABLE}" -c "import pybind11; print(pybind11.get_cmake_dir())"
    OUTPUT_VARIABLE PYBIND11_PATH
    OUTPUT_STRIP_TRAILING_WHITESPACE
)

# This line is the magic fix: it tells CMake exactly where to look
set(pybind11_DIR "${PYBIND11_PATH}")

# Debug message: This will print during 'cmake ..' so you can verify the path
message(STATUS "Found pybind11 at: ${pybind11_DIR}")

# 3. Now find_package will definitely work because pybind11_DIR is set
find_package(pybind11 CONFIG REQUIRED)

# 4. Build your module
pybind11_add_module(stocksim 
  src/lib.cpp 
  src/agent.cpp
  src/bindings.cpp
)
target_include_directories(stocksim PRIVATE include)

install(TARGETS stocksim DESTINATION .)
