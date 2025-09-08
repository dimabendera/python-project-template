"""
ENV=local python3 ./scripts/index.py
"""
import os
import sys
import argparse

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.join(current_dir, "../")
sys.path.insert(0, root_dir)
from configs import config

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", "--name", default="queue_name",
                    required=False, type=str, help="Queue name")
    args = vars(ap.parse_args())
    return args


def main(name, **_):
    print(name, config)


if __name__ == "__main__":
    main(**parse_args())
