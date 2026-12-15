'''
code: build_functional_diagram.py 
by: Michael Roberts
last updated: 12/15/26

## code description:
this code will build a functional diagram using graphviz. the dot file will be generated from the function and connection csv files.

Build python environment:
python3 -m venv myenv
source myenv/bin/activate
pip install ... 

## example script call:
python3 ./script.py \
    --var1 20

'''

import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="")
    parser.add_argument("--var1", type=int, required=True, help="variable description")
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    var1 = args.var1

