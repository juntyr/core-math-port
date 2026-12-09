#![expect(clippy::needless_pass_by_value)]
#![expect(clippy::doc_markdown)]

//! Human-written automatic PyO3 port of [CORE-MATH],
//! providing correctly-rounded math functions.
//!
//! [CORE-MATH]: https://core-math.gitlabpages.inria.fr/

#![cfg_attr(feature = "float16", feature(f16))]

#[cfg(feature = "float16")]
mod float16;
mod float32;
mod float64;

#[numpy::pyo3::pymodule(crate = "numpy::pyo3")]
/// Human-written automatic PyO3 port of [CORE-MATH],
/// providing correctly-rounded math functions.
///
/// [CORE-MATH]: https://core-math.gitlabpages.inria.fr/
mod core_math_pyo3_numpy_port {
    #[cfg(feature = "float16")]
    #[pymodule_export]
    use super::float16::float16;
    #[pymodule_export]
    use super::float32::float32;
    #[pymodule_export]
    use super::float64::float64;
}
