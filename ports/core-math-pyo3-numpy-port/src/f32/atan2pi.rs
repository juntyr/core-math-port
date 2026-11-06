// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary32/atan2pi/atan2pif.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};
use pyo3::prelude::*;
#[pyfunction]
pub fn cr_atan2pif<'py>(
    py: Python<'py>,
    y: PyReadonlyArrayDyn<'py, f32>,
    x: PyReadonlyArrayDyn<'py, f32>,
) -> Bound<'py, PyArrayDyn<f32>> {
    let out = PyArrayDyn::<f32>::zeros(py, y.dims(), false);
    ndarray::Zip::from(y.as_array())
        .and(x.as_array())
        .and(out.readwrite().as_array_mut())
        .for_each(|y, x, out| {
            *out = core_math_rust_port::f32::cr_atan2pif(*y, *x);
        });
    out
}
