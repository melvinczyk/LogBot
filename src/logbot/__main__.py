import os
import argparse


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description='logbot cli mode'
    )

    parser.add_argument(
        '--cli', 
        default=False,
        type=bool,
        help='runs the program in cli mode'
    )

    args = parser.parse_args()
    print(args.cli)