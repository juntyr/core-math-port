// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/pow/powf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
pub fn cr_powf<'py>(
    py: numpy::pyo3::Python<'py>,
    x0: numpy::PyReadonlyArrayDyn<'py, f32>,
    y0: numpy::PyReadonlyArrayDyn<'py, f32>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f32>> {
    let out = numpy::PyArrayDyn::<f32>::zeros(py, numpy::PyArrayMethods::dims(&*x0), false);
    numpy::ndarray::Zip::from(x0.as_array())
        .and(y0.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x0, y0, out| {
            *out = core_math_rust_port::f32::cr_powf(*x0, *y0);
        });
    out
}
