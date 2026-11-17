// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/compound/compoundf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
pub fn cr_compoundf<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f32>,
    y: numpy::PyReadonlyArrayDyn<'py, f32>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f32>> {
    let out = numpy::PyArrayDyn::<f32>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(y.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, y, out| {
            *out = core_math_rust_port::f32::cr_compoundf(*x, *y);
        });
    out
}
