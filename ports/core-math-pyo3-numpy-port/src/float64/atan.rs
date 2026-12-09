// Correctly-rounded arctangent of binary64 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/cd0b9d9091604338e9ea4f1fcb7bcd92233d6b08/src/binary64/atan/atan.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded arctangent of binary64 value.
pub fn cr_atan<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f64>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f64>> {
    let out = numpy::PyArrayDyn::<f64>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            (*out) = core_math_rust_port::f64::cr_atan(*x);
        });
    out
}
