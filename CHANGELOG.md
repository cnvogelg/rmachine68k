# Change Log

## [0.2.0][2] (2026-12-12)

* added optional high RAM block ("himem") support as of `machine68k` 0.5.3:
  `create_machine()` and the client's `create_machine()` accept the trailing
  `himem_size_kib` and `himem_base` arguments, `rm68k-cli` gained the
  `--himem-size` and `--himem-base` options, and `HIMEM_DEFAULT_BASE` is
  exported
* require `machine68k >= 0.5.3` and raise `requires-python` to `>= 3.11` to
  match it
* added GitHub Actions workflows for tests, wheel builds, and releases,
  including publishing to PyPI and TestPyPI
* switched development tooling to `uv` and `ruff`: the Makefile now mirrors
  machine68k (`format`, `fix`, `fix-unsafe`, `check`) and `ruff` replaces black
* expanded the README with detailed server and client usage documentation
* fixed `rm68k-cli` passing a `bytearray` to `w_block` (rpyc requires `bytes`)
* fixed the version scheme for PyPI/TestPyPI uploads by disabling the local
  version segment (`local_scheme = "no-local-version"`)

## [0.1.0][1] (2025-12-20)

* First public release


[2]: https://github.com/cnvogelg/rmachine68k/tree/v0.2.0
[1]: https://github.com/cnvogelg/rmachine68k/tree/v0.1.0
