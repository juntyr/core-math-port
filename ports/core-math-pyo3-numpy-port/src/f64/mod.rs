// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

mod acos;
mod asin;
mod exp;
#[numpy::pyo3::pymodule(crate = "numpy::pyo3")]
pub mod f64 {
    #[pymodule_export]
    use super::acos::cr_acos;
    #[pymodule_export]
    use super::asin::cr_asin;
    #[pymodule_export]
    use super::exp::cr_exp;
}
