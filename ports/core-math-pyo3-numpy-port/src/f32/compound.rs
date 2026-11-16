// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary32/compound/compoundf.c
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
