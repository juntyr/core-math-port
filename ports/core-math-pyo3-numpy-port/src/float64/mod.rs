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
    use super::acos::cr_acos;
    #[pymodule_export]
    use super::asin::cr_asin;
    #[pymodule_export]
    use super::atan::cr_atan;
    #[pymodule_export]
    use super::atanpi::cr_atanpi;
    #[pymodule_export]
    use super::cos::cr_cos;
    #[pymodule_export]
    use super::cosh::cr_cosh;
    #[pymodule_export]
    use super::erf::cr_erf;
    #[pymodule_export]
    use super::erfc::cr_erfc;
    #[pymodule_export]
    use super::exp::cr_exp;
    #[pymodule_export]
    use super::exp2::cr_exp2;
    #[pymodule_export]
    use super::exp2m1::cr_exp2m1;
    #[pymodule_export]
    use super::exp10::cr_exp10;
    #[pymodule_export]
    use super::exp10m1::cr_exp10m1;
    #[pymodule_export]
    use super::expm1::cr_expm1;
    #[pymodule_export]
    use super::hypot::cr_hypot;
    #[pymodule_export]
    use super::log1p::cr_log1p;
    #[pymodule_export]
    use super::sin::cr_sin;
    #[pymodule_export]
    use super::sinh::cr_sinh;
    #[pymodule_export]
    use super::tanh::cr_tanh;
    #[pymodule_export]
    use super::tanpi::cr_tanpi;
}
