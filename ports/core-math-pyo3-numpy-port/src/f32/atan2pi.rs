// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/atan2pi/atan2pif.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
pub fn cr_atan2pif<'py>(
    py: numpy::pyo3::Python<'py>,
    y: numpy::PyReadonlyArrayDyn<'py, f32>,
    x: numpy::PyReadonlyArrayDyn<'py, f32>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f32>> {
    let out = numpy::PyArrayDyn::<f32>::zeros(py, numpy::PyArrayMethods::dims(&*y), false);
    numpy::ndarray::Zip::from(y.as_array())
        .and(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|y, x, out| {
            *out = core_math_rust_port::f32::cr_atan2pif(*y, *x);
        });
    out
}
