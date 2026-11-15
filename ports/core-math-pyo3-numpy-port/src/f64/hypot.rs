// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/a44b8b08c3e3feae8b51a9684b50464f9f24fb15/src/binary64/hypot/hypot.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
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
            *out = core_math_rust_port::f64::cr_hypot(*x, *y);
        });
    out
}
