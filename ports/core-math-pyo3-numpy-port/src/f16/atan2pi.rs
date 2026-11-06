// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan2pi/atan2pif16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};
use pyo3::prelude::*;
#[pyfunction]
pub fn cr_atan2pif16<'py>(
    py: Python<'py>,
    yf16: PyReadonlyArrayDyn<'py, half::f16>,
    xf16: PyReadonlyArrayDyn<'py, half::f16>,
) -> Bound<'py, PyArrayDyn<half::f16>> {
    let out = PyArrayDyn::<half::f16>::zeros(py, yf16.dims(), false);
    ndarray::Zip::from(yf16.as_array())
        .and(xf16.as_array())
        .and(out.readwrite().as_array_mut())
        .for_each(|yf16, xf16, out| {
            *out = half::f16::from_bits(
                core_math_rust_port::f16::cr_atan2pif16(
                    f16::from_bits(yf16.to_bits()),
                    f16::from_bits(xf16.to_bits()),
                )
                .to_bits(),
            );
        });
    out
}
