// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary32/hypot/hypotf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};
use pyo3::prelude::*;
#[pyfunction]
pub fn cr_hypotf<'py>(
    py: Python<'py>,
    x: PyReadonlyArrayDyn<'py, f32>,
    y: PyReadonlyArrayDyn<'py, f32>,
) -> Bound<'py, PyArrayDyn<f32>> {
    let out = PyArrayDyn::<f32>::zeros(py, x.dims(), false);
    ndarray::Zip::from(x.as_array())
        .and(y.as_array())
        .and(out.readwrite().as_array_mut())
        .for_each(|x, y, out| {
            *out = core_math_rust_port::f32::cr_hypotf(*x, *y);
        });
    out
}
