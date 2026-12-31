# core-math-port

[![image](https://img.shields.io/github/actions/workflow/status/juntyr/core-math-port/ci.yml?branch=main)](https://github.com/juntyr/core-math-port/actions/workflows/ci.yml?query=branch%3Amain)
[![image](https://readthedocs.org/projects/core-math-port/badge/?version=latest)](https://core-math-port.readthedocs.io/en/latest/?badge=latest)
[![image](https://zenodo.org/badge/DOI/10.5281/zenodo.25038336.svg)](https://doi.org/10.5281/zenodo.25038336)

Correctly-rounded math functions for Rust, NumPy, and the Python Array API using human-written automatic ports of [CORE-MATH]:

- `core-math-rust`: [![image](https://img.shields.io/crates/v/core-math-rust)](https://crates.io/crates/core-math-rust)
  - Scalar
- `core-math-numpy`: [![image](https://img.shields.io/pypi/v/core_math_numpy.svg)](https://pypi.org/project/core-math-numpy)
  - Externally vectorised using `numpy.vectorize` but internally scalar, i.e. no vectorised performance
- `core-math-array-api`: [![image](https://img.shields.io/pypi/v/core_math_array_api.svg)](https://pypi.org/project/core-math-array-api)
  - Fully vectorised

## Related Projects

- [`core-math`]: safe Rust bindings to the [CORE-MATH] C library, via the [`core-math-sys`] crate, which we use to test these ports
- [`metallic-rs`]: AI-generated correctly-rounded math functions in Rust
- [`core_math_rs`]: AI-generated port of the [CORE-MATH] C library to Rust
- [`core_math_wasm`]: Zig-built WebAssembly library based on [CORE-MATH]

[CORE-MATH]: https://core-math.gitlabpages.inria.fr/
[`core-math`]: https://github.com/jdh8/core-math
[`core-math-sys`]: https://github.com/jdh8/core-math-sys
[`metallic-rs`]: https://github.com/jdh8/metallic-rs
[`core_math_rs`]: https://github.com/pmarreck/core_math_rs
[`core_math_wasm`]: https://github.com/pmarreck/core_math_wasm

## Porting Progress

| Format | Function | Rust | NumPy | Array API |
| ------ | -------- | ---- | ----- | --------- |
| f16    | acos     | ✅   | ✅    | ✅        |
| f16    | acosh    | ✅   | ✅    | ✅        |
| f16    | acospi   | ✅   | ✅    | ✅        |
| f16    | asin     | ✅   | ✅    | ✅        |
| f16    | asinh    | ✅   | ✅    | ✅        |
| f16    | asinpi   | ✅   | ✅    | ✅        |
| f16    | atan     | ✅   | ✅    | ✅        |
| f16    | atan2    | ✅   | ✅    | ✅        |
| f16    | atan2pi  | ✅   | ✅    | ✅        |
| f16    | atanh    | ✅   | ✅    | ✅        |
| f16    | atanpi   | ✅   | ✅    | ✅        |
| f16    | cbrt     | ✅   | ✅    | ✅        |
| f16    | compound | ✅   | ✅    | ✅        |
| f16    | cos      | ✅   | ✅    | ✅        |
| f16    | cosh     | ✅   | ✅    | ✅        |
| f16    | cospi    | ✅   | ✅    | ✅        |
| f16    | erf      | ✅   | ✅    | ✅        |
| f16    | erfc     | ✅   | ✅    | ✅        |
| f16    | exp      | ✅   | ✅    | ✅        |
| f16    | exp10    | ✅   | ✅    | ✅        |
| f16    | exp10m1  | ✅   | ✅    | ✅        |
| f16    | exp2     | ✅   | ✅    | ✅        |
| f16    | exp2m1   | ✅   | ✅    | ✅        |
| f16    | expm1    | ✅   | ✅    | ✅        |
| f16    | hypot    | ✅   | ✅    | ✅        |
| f16    | lgamma   | ✅   | ✅    | ✅        |
| f16    | log      | ✅   | ✅    | ✅        |
| f16    | log10    | ✅   | ✅    | ✅        |
| f16    | log10p1  | ✅   | ✅    | ✅        |
| f16    | log1p    | ✅   | ✅    | ✅        |
| f16    | log2     | ✅   | ✅    | ✅        |
| f16    | log2p1   | ✅   | ✅    | ✅        |
| f16    | pow      | ✅   | ✅    | ✅        |
| f16    | rsqrt    | ✅   | ✅    | ✅        |
| f16    | sin      | ✅   | ✅    | ✅        |
| f16    | sincos   | ✅   | ✅    | ✅        |
| f16    | sinh     | ✅   | ✅    | ✅        |
| f16    | sinpi    | ✅   | ✅    | ✅        |
| f16    | sqrt     | ✅   | ✅    | ✅        |
| f16    | tan      | ✅   | ✅    | ✅        |
| f16    | tanh     | ✅   | ✅    | ✅        |
| f16    | tanpi    | ✅   | ✅    | ✅        |
| f16    | tgamma   | ✅   | ✅    | ✅        |
| f32    | acos     | ✅   | ✅    | ✅        |
| f32    | acosh    | ✅   | ✅    | ✅        |
| f32    | acospi   | ✅   | ✅    | ✅        |
| f32    | asin     | ✅   | ✅    | ✅        |
| f32    | asinh    | ✅   | ✅    | ✅        |
| f32    | asinpi   | ✅   | ✅    | ✅        |
| f32    | atan     | ✅   | ✅    | ✅        |
| f32    | atan2    | ✅   | ✅    | ✅        |
| f32    | atan2pi  | ✅   | ✅    | ✅        |
| f32    | atanh    | ✅   | ✅    | ✅        |
| f32    | atanpi   | ✅   | ✅    | ✅        |
| f32    | cbrt     | ✅   | ✅    | ✅        |
| f32    | compound | ✅   | ✅    | ✅        |
| f32    | cos      | ❌   | ❌    | ❌        |
| f32    | cosh     | ✅   | ✅    | ✅        |
| f32    | cospi    | ✅   | ✅    | ✅        |
| f32    | erf      | ✅   | ✅    | ✅        |
| f32    | erfc     | ✅   | ✅    | ✅        |
| f32    | exp      | ✅   | ✅    | ✅        |
| f32    | exp10    | ✅   | ✅    | ✅        |
| f32    | exp10m1  | ✅   | ✅    | ✅        |
| f32    | exp2     | ✅   | ✅    | ✅        |
| f32    | exp2m1   | ✅   | ✅    | ✅        |
| f32    | expm1    | ✅   | ✅    | ✅        |
| f32    | hypot    | ✅   | ✅    | ✅        |
| f32    | lgamma   | ❌   | ❌    | ❌        |
| f32    | log      | ✅   | ✅    | ✅        |
| f32    | log10    | ✅   | ✅    | ✅        |
| f32    | log10p1  | ❌   | ❌    | ❌        |
| f32    | log1p    | ✅   | ✅    | ✅        |
| f32    | log2     | ✅   | ✅    | ✅        |
| f32    | log2p1   | ❌   | ❌    | ❌        |
| f32    | pow      | ✅   | ✅    | ✅        |
| f32    | rsqrt    | ✅   | ✅    | ✅        |
| f32    | sin      | ❌   | ❌    | ❌        |
| f32    | sincos   | ❌   | ❌    | ❌        |
| f32    | sinh     | ❌   | ❌    | ❌        |
| f32    | sinpi    | ✅   | ✅    | ✅        |
| f32    | tan      | ❌   | ❌    | ❌        |
| f32    | tanh     | ✅   | ✅    | ✅        |
| f32    | tanpi    | ✅   | ✅    | ✅        |
| f32    | tgamma   | ❌   | ❌    | ❌        |
| f64    | acos     | ✅   | ✅    | ✅        |
| f64    | acosh    | ❌   | ❌    | ❌        |
| f64    | acospi   | ❌   | ❌    | ❌        |
| f64    | asin     | ✅   | ✅    | ✅        |
| f64    | asinh    | ❌   | ❌    | ❌        |
| f64    | asinpi   | ❌   | ❌    | ❌        |
| f64    | atan     | ✅   | ✅    | ✅        |
| f64    | atan2    | ❌   | ❌    | ❌        |
| f64    | atan2pi  | ❌   | ❌    | ❌        |
| f64    | atanh    | ❌   | ❌    | ❌        |
| f64    | atanpi   | ✅   | ✅    | ✅        |
| f64    | cbrt     | ❌   | ❌    | ❌        |
| f64    | cos      | ✅   | ✅    | ✅        |
| f64    | cosh     | ✅   | ✅    | ✅        |
| f64    | cospi    | ❌   | ❌    | ❌        |
| f64    | erf      | ✅   | ✅    | ✅        |
| f64    | erfc     | ✅   | ✅    | ✅        |
| f64    | exp      | ✅   | ✅    | ✅        |
| f64    | exp10    | ✅   | ✅    | ✅        |
| f64    | exp10m1  | ✅   | ✅    | ✅        |
| f64    | exp2     | ✅   | ✅    | ✅        |
| f64    | exp2m1   | ✅   | ✅    | ✅        |
| f64    | expm1    | ✅   | ✅    | ✅        |
| f64    | hypot    | ✅   | ✅    | ✅        |
| f64    | lgamma   | ❌   | ❌    | ❌        |
| f64    | log      | ❌   | ❌    | ❌        |
| f64    | log10    | ❌   | ❌    | ❌        |
| f64    | log10p1  | ❌   | ❌    | ❌        |
| f64    | log1p    | ✅   | ✅    | ✅        |
| f64    | log2     | ❌   | ❌    | ❌        |
| f64    | log2p1   | ❌   | ❌    | ❌        |
| f64    | pow      | ❌   | ❌    | ❌        |
| f64    | rsqrt    | ❌   | ❌    | ❌        |
| f64    | sin      | ✅   | ✅    | ✅        |
| f64    | sincos   | ❌   | ❌    | ❌        |
| f64    | sinh     | ✅   | ✅    | ✅        |
| f64    | sinpi    | ❌   | ❌    | ❌        |
| f64    | tan      | ❌   | ❌    | ❌        |
| f64    | tanh     | ✅   | ✅    | ✅        |
| f64    | tanpi    | ✅   | ✅    | ✅        |
| f64    | tgamma   | ❌   | ❌    | ❌        |
| f80    | \*       | ❌   | ❌    | ❌        |
| f128   | \*       | ❌   | ❌    | ❌        |
| f16b   | \*       | ❌   | ❌    | ❌        |

## Citation

Please cite this work as follows:

> Tyree, J. (2026). core-math-port [Software]. _Zenodo_. Available from: [doi:10.5281/zenodo.25038336](https://doi.org/10.5281/zenodo.25038336).

Please also refer to the [CITATION.cff](CITATION.cff) file and refer to <https://citation-file-format.github.io> to extract the citation in a format of your choice.

## License

Licensed under the Mozilla Public License, Version 2.0 ([LICENSE](LICENSE) or https://www.mozilla.org/en-US/MPL/2.0/), unless specified below:

The [`core-math-src`](core-math-src) directory is licensed under the MIT License ([core-math-src/LICENSE](core-math-src/LICENSE) https://gitlab.inria.fr/core-math/core-math/-/blob/master/LICENSE).

The ports in the [`ports`](ports) directory are licensed under the MIT License ([ports/LICENSE](ports/LICENSE) or https://gitlab.inria.fr/core-math/core-math/-/blob/master/LICENSE).

## Funding

The `core-math-port` repository has been developed as part of [ESiWACE3](https://www.esiwace.eu), the third phase of the Centre of Excellence in Simulation of Weather and Climate in Europe.

Funded by the European Union. This work has received funding from the European High Performance Computing Joint Undertaking (JU) under grant agreement No 101093054.
