// Correctly-rounded Euclidean distance function (hypot) for binary64 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/a0fce681ad2f73dcf4876a375ada09e0519dbf70/src/binary64/hypot/hypot.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded Euclidean distance function (hypot) for binary64 values.
pub fn cr_hypot<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f64>,
    y: numpy::PyReadonlyArrayDyn<'py, f64>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f64>> {
    let out = numpy::PyArrayDyn::<f64>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(y.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, y, out| {
            (*out) = core_math_rust_port::f64::cr_hypot(*x, *y);
        });
    out
}
