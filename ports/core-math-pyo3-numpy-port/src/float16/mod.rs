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
mod cos;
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
mod lgamma;
mod log;
mod log10;
mod log10p1;
mod log1p;
mod log2;
mod log2p1;
mod pow;
mod rsqrt;
mod sin;
mod sincos;
mod sinh;
mod sinpi;
mod sqrt;
mod tan;
mod tanh;
mod tanpi;
mod tgamma;
#[numpy::pyo3::pymodule(crate = "numpy::pyo3")]
/// Correctly-rounded functions for binary16 values.
pub mod float16 {
    #[pymodule_export]
    use super::acos::cr_acosf16;
    #[pymodule_export]
    use super::acosh::cr_acoshf16;
    #[pymodule_export]
    use super::acospi::cr_acospif16;
    #[pymodule_export]
    use super::asin::cr_asinf16;
    #[pymodule_export]
    use super::asinh::cr_asinhf16;
    #[pymodule_export]
    use super::asinpi::cr_asinpif16;
    #[pymodule_export]
    use super::atan::cr_atanf16;
    #[pymodule_export]
    use super::atan2::cr_atan2f16;
    #[pymodule_export]
    use super::atan2pi::cr_atan2pif16;
    #[pymodule_export]
    use super::atanh::cr_atanhf16;
    #[pymodule_export]
    use super::atanpi::cr_atanpif16;
    #[pymodule_export]
    use super::cbrt::cr_cbrtf16;
    #[pymodule_export]
    use super::compound::cr_compoundf16;
    #[pymodule_export]
    use super::cos::cr_cosf16;
    #[pymodule_export]
    use super::cosh::cr_coshf16;
    #[pymodule_export]
    use super::cospi::cr_cospif16;
    #[pymodule_export]
    use super::erf::cr_erff16;
    #[pymodule_export]
    use super::erfc::cr_erfcf16;
    #[pymodule_export]
    use super::exp::cr_expf16;
    #[pymodule_export]
    use super::exp2::cr_exp2f16;
    #[pymodule_export]
    use super::exp2m1::cr_exp2m1f16;
    #[pymodule_export]
    use super::exp10::cr_exp10f16;
    #[pymodule_export]
    use super::exp10m1::cr_exp10m1f16;
    #[pymodule_export]
    use super::expm1::cr_expm1f16;
    #[pymodule_export]
    use super::hypot::cr_hypotf16;
    #[pymodule_export]
    use super::lgamma::cr_lgammaf16;
    #[pymodule_export]
    use super::log::cr_logf16;
    #[pymodule_export]
    use super::log1p::cr_log1pf16;
    #[pymodule_export]
    use super::log2::cr_log2f16;
    #[pymodule_export]
    use super::log2p1::cr_log2p1f16;
    #[pymodule_export]
    use super::log10::cr_log10f16;
    #[pymodule_export]
    use super::log10p1::cr_log10p1f16;
    #[pymodule_export]
    use super::pow::cr_powf16;
    #[pymodule_export]
    use super::rsqrt::cr_rsqrtf16;
    #[pymodule_export]
    use super::sin::cr_sinf16;
    #[pymodule_export]
    use super::sincos::cr_sincosf16;
    #[pymodule_export]
    use super::sinh::cr_sinhf16;
    #[pymodule_export]
    use super::sinpi::cr_sinpif16;
    #[pymodule_export]
    use super::sqrt::cr_sqrtf16;
    #[pymodule_export]
    use super::tan::cr_tanf16;
    #[pymodule_export]
    use super::tanh::cr_tanhf16;
    #[pymodule_export]
    use super::tanpi::cr_tanpif16;
    #[pymodule_export]
    use super::tgamma::cr_tgammaf16;
}
