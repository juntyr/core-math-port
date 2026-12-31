# core-math-port

[![image](https://img.shields.io/github/actions/workflow/status/juntyr/core-math-port/ci.yml?branch=main)](https://github.com/juntyr/core-math-port/actions/workflows/ci.yml?query=branch%3Amain)
[![image](https://readthedocs.org/projects/core-math-port/badge/?version=latest)](https://core-math-port.readthedocs.io/en/latest/?badge=latest)
[![image](https://zenodo.org/badge/DOI/10.5281/zenodo.25038336.svg)](https://doi.org/10.5281/zenodo.25038336)

Correctly-rounded math functions for Rust, NumPy, and the Python Array API using human-written automatic ports of [CORE-MATH]:

- [`core-math-rust`](https://docs.rs/core-math-rust/latest/core_math_rust/): [![image](https://img.shields.io/crates/v/core-math-rust)](https://crates.io/crates/core-math-rust)
    - Scalar
- [`core-math-numpy`][core_math_numpy]: [![image](https://img.shields.io/pypi/v/core_math_numpy.svg)](https://pypi.org/project/core-math-numpy)
    - Externally vectorised using `numpy.vectorize` but internally scalar, i.e. no vectorised performance
- [`core-math-array-api`][core_math_array_api]: [![image](https://img.shields.io/pypi/v/core_math_array_api.svg)](https://pypi.org/project/core-math-array-api)
    - Fully vectorised

[CORE-MATH]: https://core-math.gitlabpages.inria.fr/

## Citation

Please cite this work as follows:

> Tyree, J. (2026). core-math-port [Software]. _Zenodo_. Available from: [doi:10.5281/zenodo.25038336](https://doi.org/10.5281/zenodo.25038336).

Please also refer to the [CITATION.cff](https://github.com/juntyr/core-math-port/blob/main/CITATION.cff) file and refer to <https://citation-file-format.github.io> to extract the citation in a format of your choice.

## Funding

The `core-math-port` repository has been developed as part of [ESiWACE3](https://www.esiwace.eu), the third phase of the Centre of Excellence in Simulation of Weather and Climate in Europe.

Funded by the European Union. This work has received funding from the European High Performance Computing Joint Undertaking (JU) under grant agreement No 101093054.
