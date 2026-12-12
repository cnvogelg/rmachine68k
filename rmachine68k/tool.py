#!/usr/bin/env python3
#
# rm68k-cli - small client test program

import argparse

from .client import HIMEM_DEFAULT_BASE, create_client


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
    parser.add_argument(
        "-C",
        "--cpu",
        default="68000",
        help="set CPU type of m68k machine",
    )
    parser.add_argument(
        "-m",
        "--ram-size",
        default=1024,
        type=int,
        help="set RAM size in KiB",
    )
    parser.add_argument(
        "--himem-size",
        default=0,
        type=int,
        help="set high RAM (himem) size in KiB, 0 disables it",
    )
    parser.add_argument(
        "--himem-base",
        default=HIMEM_DEFAULT_BASE,
        type=lambda v: int(v, 0),
        help="set high RAM (himem) base address, 64 KiB aligned (default 0x01000000)",
    )
    args = parser.parse_args()

    # main loop
    print("Welcome to rm68k-cli!")
    print(f"Connecting on rpyc {args.host}:{args.port}")
    c = create_client(port=args.port, host=args.host)
    mach = c.create_machine(
        args.cpu,
        args.ram_size,
        himem_size_kib=args.himem_size,
        himem_base=args.himem_base,
    )

    cpu = mach.cpu
    mem = mach.mem
    traps = mach.traps

    print("cpu:", cpu)
    print("mem:", mem)
    print("traps:", traps)

    mem.w_block(0, b"hello")

    print("done")
    c.release_machine()
    c.close()


if __name__ == "__main__":
    main()
