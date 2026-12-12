# rmachine68k - run machine68k as a remote service

- written by Christian Vogelgsang <chris@vogelgsang.org>
- under the GNU Public License V2

## Introduction

`rmachine68k` is a Python package that allows to access a
`machine68k` remotely.

## Prerequisites

- Python >= ```3.11```
- [rpyc][2]
- [machine68k][1] >= ```0.5.3```

## Installation

### Stable/Release Version

```bash
pip3 install rmachine68k
```

Note:

- on Linux/macOS may use ``sudo`` to install for all users
- the version may be a bit outdated. If you need recent changes use the
  current version.

### Current Version from GitHub

Ensure you have rpyc installed:

```bash
pip3 install rpyc
```

Then install `rmachine68k` directly from the git repository:

```bash
pip3 install -U git+https://github.com/cnvogelg/rmachine68k.git
```

Or if you have a local clone of the repository:

```bash
pip3 install .
```

Note:

- This will install the latest version found in the github repository.
- You find the latest features but it may also be unstable from time to time.
- Repeat this command to update to the latest version.

### Developers

- Follow this route if you want to hack around with the codebase
- Clone the Git repo: [`rmachine68k@git`](https://github.com/cnvogelg/rmachine68k)

- Enter the directory of the cloned repo and install via pip:

```bash
pip3 install -U -e .
```

This install `rmachine68k` in your current Python environment but takes the
source files still from this repository. So you can change the code there
and directly test the machine.

#### Using uv

As an alternative, install [uv](https://docs.astral.sh/uv/getting-started/installation/),
then create an environment and install the development dependencies and package:

```bash
uv python install "$(cat .python-version)"
uv venv
uv pip install -r requirements-dev.txt
uv pip install -e .
```

The Makefile targets use `uv` to run the tools. For example, run `make test` to
run the tests, `make format` to format Python files, `make fix` to apply Ruff
lint fixes, `make fix-unsafe` to also apply unsafe Ruff fixes (which may change
code behavior), and `make check` to check formatting and lint.

## Usage

### Tools

The package provides two executable scripts:

* `rm68kd` — the `machine68k` server process
* `rm68k-cli` — a small client to test the server

### Run the server

`rm68kd` starts an [rpyc][2] server that exposes a `machine68k` emulator to
remote clients. Run it with:

```bash
rm68kd
```

Without further arguments it listens on `localhost:18861` and prints:

```
Welcome to rm68kd!
Listening on rpyc localhost:18861
```

If the console script is not on your `PATH`, start the server as a module
instead:

```bash
python3 -m rmachine68k.server
```

#### Server options

| Option          | Default     | Description                          |
|-----------------|-------------|--------------------------------------|
| `-p`, `--port`  | `18861`     | TCP port the server listens on       |
| `-H`, `--host`  | `localhost` | host/interface the server binds to   |

Examples:

```bash
# listen on a different port
rm68kd -p 20000

# accept connections from other machines (bind to all interfaces)
rm68kd -H 0.0.0.0 -p 18861
```

#### What the server provides

The server exposes an rpyc service with the following remote methods:

* `create_machine(cpu_str, mem_size, himem_size_kib=0, himem_base=0x01000000)`
  — create and return a `machine68k.Machine`. `cpu_str` is a CPU name such as
  `"68000"`, `"68020"`, `"68030"`, or `"68040"` and `mem_size` is the low RAM
  size in KiB. Only one machine may be active per client connection; a second
  call without a matching `release_machine()` returns `None`.
* `release_machine()` — release the machine created on this connection and free
  its resources.

The server is a *forking* rpyc server: every client connection is handled in its
own child process, so clients are isolated from each other and each gets its own
machine. The rpyc protocol is configured with `allow_public_attrs` and
`import_custom_exceptions`, so that `machine68k` objects — including its
`MemoryError` — can be used transparently from the client.

#### Run the server from Python

Instead of the `rm68kd` script you can start the server from your own code:

```python
import rmachine68k

server = rmachine68k.create_service(host="localhost", port=18861, type="forking")
server.start()  # blocks until the server is stopped
```

`create_service()` accepts `type="forking"` (used by `rm68kd`) or
`type="threaded"`. The threaded variant serves all connections in a single
process and is convenient for tests:

```python
import threading
import rmachine68k

server = rmachine68k.create_service(port=18861, type="threaded")
threading.Thread(target=server.start, daemon=True).start()
```

`create_service()` returns `None` if `rpyc` is not installed.

#### Running the server in the background

To keep the server running, start it in the background or under a process
supervisor:

```bash
rm68kd -H 0.0.0.0 -p 18861 &
```

The server logs connection and machine lifecycle events to standard error.

> **Security:** the rpyc service is not authenticated and exposes public
> attributes of the emulator. Only run it on a trusted network, or bind it to
> `localhost` (the default).

### Run the client

While the server is running, issue `rm68k-cli` to test the connection:

```bash
rm68k-cli
```

The client connects to `localhost:18861`, creates a machine, prints its `cpu`,
`mem`, and `traps` objects, writes a small block of memory, and releases the
machine again.

#### Client options

| Option           | Default      | Description                                        |
|------------------|--------------|----------------------------------------------------|
| `-p`, `--port`   | `18861`      | server port                                        |
| `-H`, `--host`   | `localhost`  | server host                                        |
| `-C`, `--cpu`    | `68000`      | CPU type of the emulated machine                   |
| `-m`, `--ram-size` | `1024`     | low RAM size in KiB                                |
| `--himem-size`   | `0`          | high RAM (himem) size in KiB, `0` disables it      |
| `--himem-base`   | `0x01000000` | high RAM (himem) base address, 64 KiB aligned      |

Example:

```bash
rm68k-cli -H myhost -p 18861 -C 68020 -m 4096 --himem-size 8192
```

### Use the server from Python

The client API mirrors `machine68k`:

```python
import rmachine68k

client = rmachine68k.create_client(host="localhost", port=18861)
machine = rmachine68k.create_machine(client, cpu_name="68020", ram_size_kib=1024)

mem = machine.mem
mem.w32(0x100, 0xCAFEBABE)
assert mem.r32(0x100) == 0xCAFEBABE

machine.cleanup()  # release the machine and close the client
```

`rmachine68k.create_client()` returns a client with `create_machine()`,
`release_machine()`, and `close()`. The convenience wrapper
`rmachine68k.create_machine(client, ...)` creates the machine and, with the
default `auto_close=True`, closes the client when the machine is cleaned up.

### High memory (himem)

As of `machine68k` 0.5.3 a machine can have an optional high RAM block placed
above the 24-bit address space. This is mirrored by `rmachine68k`:

```python
import rmachine68k

client = rmachine68k.create_client()
# 4 MiB of himem at the default base 0x01000000 (requires a 32-bit CPU)
machine = rmachine68k.create_machine(
    client, cpu_name="68020", ram_size_kib=1024, himem_size_kib=4096
)
mem = machine.mem
mem.has_himem()  # True
mem.get_himem_base()  # 0x01000000
```

A custom, 64 KiB-aligned base can be given via `himem_base`. A base above
`0x00FFFFFF` requires a 32-bit addressing CPU (68020 or later). The `rm68k-cli`
tool exposes the same settings through `--himem-size` and `--himem-base`.


[1]: https://github.com/cnvogelg/machine68k
[2]: https://rpyc.readthedocs.io/en/latest/

