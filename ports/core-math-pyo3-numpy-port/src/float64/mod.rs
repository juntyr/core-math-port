// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

mod acos;
mod asin;
mod atan;
mod atanpi;
mod cos;
mod cosh;
mod erf;
mod erfc;
mod exp;
mod exp10;
mod exp10m1;
mod exp2;
mod exp2m1;
mod expm1;
mod hypot;
mod log1p;
mod sin;
mod sinh;
mod tanh;
mod tanpi;
#[numpy::pyo3::pymodule(crate = "numpy::pyo3")]
/// Correctly-rounded functions for binary64 values.
pub mod float64 {
    #[pymodule_export]
    use super::acos::acos;
    #[pymodule_export]
    use super::asin::asin;
    #[pymodule_export]
    use super::atan::atan;
    #[pymodule_export]
    use super::atanpi::atanpi;
    #[pymodule_export]
    use super::cos::cos;
    #[pymodule_export]
    use super::cosh::cosh;
    #[pymodule_export]
    use super::erf::erf;
    #[pymodule_export]
    use super::erfc::erfc;
    #[pymodule_export]
    use super::exp::exp;
    #[pymodule_export]
    use super::exp2::exp2;
    #[pymodule_export]
    use super::exp2m1::exp2m1;
    #[pymodule_export]
    use super::exp10::exp10;
    #[pymodule_export]
    use super::exp10m1::exp10m1;
    #[pymodule_export]
    use super::expm1::expm1;
    #[pymodule_export]
    use super::hypot::hypot;
    #[pymodule_export]
    use super::log1p::log1p;
    #[pymodule_export]
    use super::sin::sin;
    #[pymodule_export]
    use super::sinh::sinh;
    #[pymodule_export]
    use super::tanh::tanh;
    #[pymodule_export]
    use super::tanpi::tanpi;
}
