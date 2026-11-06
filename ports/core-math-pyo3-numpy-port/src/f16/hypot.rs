// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/hypot/hypotf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};
use pyo3::prelude::*;
#[pyfunction]
pub fn cr_hypotf16<'py>(
    py: Python<'py>,
    x: PyReadonlyArrayDyn<'py, half::f16>,
    y: PyReadonlyArrayDyn<'py, half::f16>,
) -> Bound<'py, PyArrayDyn<half::f16>> {
    let out = PyArrayDyn::<half::f16>::zeros(py, x.dims(), false);
    ndarray::Zip::from(x.as_array())
        .and(y.as_array())
        .and(out.readwrite().as_array_mut())
        .for_each(|x, y, out| {
            *out = half::f16::from_bits(
                core_math_rust_port::f16::cr_hypotf16(
                    f16::from_bits(x.to_bits()),
                    f16::from_bits(y.to_bits()),
                )
                .to_bits(),
            );
        });
    out
}
