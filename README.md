# rmachine68k - run machine68k as a remote service

- written by Christian Vogelgsang <chris@vogelgsang.org>
- under the GNU Public License V2

## Introduction

`rmachine68k` is a Python package that allows to access a
`machine68k` remotely.

## Prerequisites

- Python >= ```3.9```
- [rpyc][2]
- [machine68k][1]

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

The package contains two executable scripts

* `rm68kd` the `machine68k` server process
* `rm68k-cli` a small client to test the server

### Run the server

Just run `m68kd` with arguments on a shell to get a default server running.

### Run the client

While the server is running issue `m68k-cli` to test the server connection.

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

