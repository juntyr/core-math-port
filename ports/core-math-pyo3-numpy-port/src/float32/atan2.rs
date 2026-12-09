// Correctly-rounded arctangent function of two binary32 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/f83ac5e3483a8fcb82a051f0efdf7f1f408dd617/src/binary32/atan2/atan2f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded arctangent function of two binary32 values.
pub fn cr_atan2f<'py>(
    py: numpy::pyo3::Python<'py>,
    y: numpy::PyReadonlyArrayDyn<'py, f32>,
    x: numpy::PyReadonlyArrayDyn<'py, f32>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f32>> {
    let out = numpy::PyArrayDyn::<f32>::zeros(py, numpy::PyArrayMethods::dims(&*y), false);
    numpy::ndarray::Zip::from(y.as_array())
        .and(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|y, x, out| {
            (*out) = core_math_rust_port::f32::cr_atan2f(*y, *x);
        });
    out
}
