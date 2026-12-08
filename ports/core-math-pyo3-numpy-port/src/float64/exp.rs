// Correctly rounded exponential function for binary64 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/84fef47b7c7759ef389d370cb1f20d645062f7b4/src/binary64/exp/exp.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly rounded exponential function for binary64 values.
pub fn cr_exp<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f64>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f64>> {
    let out = numpy::PyArrayDyn::<f64>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            *out = core_math_rust_port::f64::cr_exp(*x);
        });
    out
}
