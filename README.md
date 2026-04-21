# Installing 
setup a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e . 
```

# Building c++ project 
setup virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
```
also install pybind11
```bash
pip install pybind11
```

build the c++ project
```bash
cmake -S . -B build
cmake --build build
```

# Running
run the python script
```bash
python main.py
```
