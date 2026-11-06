// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/lgamma/lgammaf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};
use pyo3::prelude::*;
#[pyfunction]
pub fn cr_lgammaf16<'py>(
    py: Python<'py>,
    xf16: PyReadonlyArrayDyn<'py, half::f16>,
) -> (
    Bound<'py, PyArrayDyn<half::f16>>,
    Bound<'py, PyArrayDyn<i32>>,
) {
    let out = PyArrayDyn::<half::f16>::zeros(py, xf16.dims(), false);
    let signgam = PyArrayDyn::<i32>::zeros(py, xf16.dims(), false);
    ndarray::Zip::from(xf16.as_array())
        .and(signgam.readwrite().as_array_mut())
        .and(out.readwrite().as_array_mut())
        .for_each(|xf16, signgam, out| {
            *out = half::f16::from_bits(
                core_math_rust_port::f16::cr_lgammaf16(f16::from_bits(xf16.to_bits()), signgam)
                    .to_bits(),
            );
        });
    (out, signgam)
}
