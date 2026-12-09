// Correctly rounded hyperbolic tangent function for binary64 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanh/tanh.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly rounded hyperbolic tangent function for binary64 values.
pub fn cr_tanh<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f64>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f64>> {
    let out = numpy::PyArrayDyn::<f64>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            (*out) = core_math_rust_port::f64::cr_tanh(*x);
        });
    out
}
