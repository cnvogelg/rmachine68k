#!/usr/bin/env python3
#
# rm68k-cli - small client test program

import sys
import argparse

from .client import create_client


# ----- main -----
def main():
    # parse args
    parser = argparse.ArgumentParser(
        prog="rm68k-cli", description="rpyc client for machine68k"
    )
    parser.add_argument(
        "-p",
        "--port",
        type=int,
        default=18861,
        help="set port of server",
    )
    parser.add_argument(
        "-H",
        "--host",
        default="localhost",
        help="set port of server",
    )
    args = parser.parse_args()

    # main loop
    print("Welcome to rm68k-cli!")
    print(f"Connecting on rpyc {args.host}:{args.port}")
    c = create_client(port=args.port, host=args.host)
    mach = c.get_machine("68000", 1024)

    cpu = mach.cpu
    mem = mach.mem
    traps = mach.traps

    print("done")
    c.release_machine()
    c.close()


if __name__ == "__main__":
    main()
