#![cfg_attr(feature = "f16", feature(f16))]

#[cfg(feature = "f16")]
mod f16;
mod f32;
mod f64;

#[numpy::pyo3::pymodule(crate = "numpy::pyo3")]
mod core_math_pyo3_numpy_port {
    #[cfg(feature = "f16")]
    #[pymodule_export]
    use super::f16::f16;
    #[pymodule_export]
    use super::f32::f32;
    #[pymodule_export]
    use super::f64::f64;
}
