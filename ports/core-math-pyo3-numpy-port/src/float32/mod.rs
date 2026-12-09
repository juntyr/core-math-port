// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

mod acos;
mod acosh;
mod acospi;
mod asin;
mod asinh;
mod asinpi;
mod atan;
mod atan2;
mod atan2pi;
mod atanh;
mod atanpi;
mod cbrt;
mod compound;
mod cosh;
mod cospi;
mod erf;
mod erfc;
mod exp;
mod exp10;
mod exp10m1;
mod exp2;
mod exp2m1;
mod expm1;
mod hypot;
mod log;
mod log10;
mod log1p;
mod log2;
mod pow;
mod rsqrt;
mod sinpi;
mod tanh;
mod tanpi;
#[numpy::pyo3::pymodule(crate = "numpy::pyo3")]
/// Correctly-rounded functions for binary32 values.
pub mod float32 {
    #[pymodule_export]
    use super::acos::acos;
    #[pymodule_export]
    use super::acosh::acosh;
    #[pymodule_export]
    use super::acospi::acospi;
    #[pymodule_export]
    use super::asin::asin;
    #[pymodule_export]
    use super::asinh::asinh;
    #[pymodule_export]
    use super::asinpi::asinpi;
    #[pymodule_export]
    use super::atan::atan;
    #[pymodule_export]
    use super::atan2::atan2;
    #[pymodule_export]
    use super::atan2pi::atan2pi;
    #[pymodule_export]
    use super::atanh::atanh;
    #[pymodule_export]
    use super::atanpi::atanpi;
    #[pymodule_export]
    use super::cbrt::cbrt;
    #[pymodule_export]
    use super::compound::compound;
    #[pymodule_export]
    use super::cosh::cosh;
    #[pymodule_export]
    use super::cospi::cospi;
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
    use super::log::log;
    #[pymodule_export]
    use super::log1p::log1p;
    #[pymodule_export]
    use super::log2::log2;
    #[pymodule_export]
    use super::log10::log10;
    #[pymodule_export]
    use super::pow::pow;
    #[pymodule_export]
    use super::rsqrt::rsqrt;
    #[pymodule_export]
    use super::sinpi::sinpi;
    #[pymodule_export]
    use super::tanh::tanh;
    #[pymodule_export]
    use super::tanpi::tanpi;
}
