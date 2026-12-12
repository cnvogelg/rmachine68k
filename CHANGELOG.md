# Change Log

## [Unreleased][unreleased]

* added optional high RAM block ("himem") support as of machine68k 0.5.3:
  `create_machine()` and the client's `create_machine()` accept the trailing
  `himem_size_kib` and `himem_base` arguments, and `rm68k-cli` gained the
  `--himem-size` and `--himem-base` options
* exported `HIMEM_DEFAULT_BASE`

## [0.1.0][1] (2025-12-20)

* First public release


[unreleased]: https://github.com/cnvogelg/rmachine68k/compare/v0.1.0...HEAD
[1]: https://github.com/cnvogelg/rmachine68k/tree/v0.1.0
