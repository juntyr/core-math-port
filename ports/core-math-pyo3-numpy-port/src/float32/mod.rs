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
    use super::acos::cr_acosf;
    #[pymodule_export]
    use super::acosh::cr_acoshf;
    #[pymodule_export]
    use super::acospi::cr_acospif;
    #[pymodule_export]
    use super::asin::cr_asinf;
    #[pymodule_export]
    use super::asinh::cr_asinhf;
    #[pymodule_export]
    use super::asinpi::cr_asinpif;
    #[pymodule_export]
    use super::atan::cr_atanf;
    #[pymodule_export]
    use super::atan2::cr_atan2f;
    #[pymodule_export]
    use super::atan2pi::cr_atan2pif;
    #[pymodule_export]
    use super::atanh::cr_atanhf;
    #[pymodule_export]
    use super::atanpi::cr_atanpif;
    #[pymodule_export]
    use super::cbrt::cr_cbrtf;
    #[pymodule_export]
    use super::compound::cr_compoundf;
    #[pymodule_export]
    use super::cosh::cr_coshf;
    #[pymodule_export]
    use super::cospi::cr_cospif;
    #[pymodule_export]
    use super::erf::cr_erff;
    #[pymodule_export]
    use super::erfc::cr_erfcf;
    #[pymodule_export]
    use super::exp::cr_expf;
    #[pymodule_export]
    use super::exp2::cr_exp2f;
    #[pymodule_export]
    use super::exp2m1::cr_exp2m1f;
    #[pymodule_export]
    use super::exp10::cr_exp10f;
    #[pymodule_export]
    use super::exp10m1::cr_exp10m1f;
    #[pymodule_export]
    use super::expm1::cr_expm1f;
    #[pymodule_export]
    use super::hypot::cr_hypotf;
    #[pymodule_export]
    use super::log::cr_logf;
    #[pymodule_export]
    use super::log1p::cr_log1pf;
    #[pymodule_export]
    use super::log2::cr_log2f;
    #[pymodule_export]
    use super::log10::cr_log10f;
    #[pymodule_export]
    use super::pow::cr_powf;
    #[pymodule_export]
    use super::rsqrt::cr_rsqrtf;
    #[pymodule_export]
    use super::sinpi::cr_sinpif;
    #[pymodule_export]
    use super::tanh::cr_tanhf;
    #[pymodule_export]
    use super::tanpi::cr_tanpif;
}
