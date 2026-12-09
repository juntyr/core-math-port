// Correctly-rounded atanpi of binary64 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/21307d6af7cd3666b0defcd5812e93d165011bc5/src/binary64/atanpi/atanpi.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded atanpi of binary64 value.
pub fn cr_atanpi<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f64>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f64>> {
    let out = numpy::PyArrayDyn::<f64>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            (*out) = core_math_rust_port::f64::cr_atanpi(*x);
        });
    out
}
