// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/sincos/sincosf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};
use pyo3::prelude::*;
#[pyfunction]
pub fn cr_sincosf16<'py>(
    py: Python<'py>,
    x: PyReadonlyArrayDyn<'py, half::f16>,
) -> (
    Bound<'py, PyArrayDyn<half::f16>>,
    Bound<'py, PyArrayDyn<half::f16>>,
) {
    let s = PyArrayDyn::<half::f16>::zeros(py, x.dims(), false);
    let c = PyArrayDyn::<half::f16>::zeros(py, x.dims(), false);
    ndarray::Zip::from(x.as_array())
        .and(s.readwrite().as_array_mut())
        .and(c.readwrite().as_array_mut())
        .for_each(|x, s, c| {
            let mut s_f16: f16 = f16::from_bits(s.to_bits());
            let mut c_f16: f16 = f16::from_bits(c.to_bits());
            core_math_rust_port::f16::cr_sincosf16(
                f16::from_bits(x.to_bits()),
                &mut s_f16,
                &mut c_f16,
            );
            *s = half::f16::from_bits(s_f16.to_bits());
            *c = half::f16::from_bits(c_f16.to_bits());
        });
    (s, c)
}
