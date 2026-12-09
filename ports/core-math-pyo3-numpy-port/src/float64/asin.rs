// Correctly-rounded binary64 arcsine function.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/7f0987882e2412620af1da1f9dc9b909fdc88aed/src/binary64/asin/asin.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded binary64 arcsine function.
pub fn cr_asin<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f64>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f64>> {
    let out = numpy::PyArrayDyn::<f64>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            (*out) = core_math_rust_port::f64::cr_asin(*x);
        });
    out
}
