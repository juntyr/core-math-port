// Correctly-rounded cubic root of binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/d088505854ae58ecc4e5ef3448d397281bdd8765/src/binary32/cbrt/cbrtf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded cubic root of binary32 value.
pub fn cr_cbrtf<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, f32>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<f32>> {
    let out = numpy::PyArrayDyn::<f32>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            (*out) = core_math_rust_port::f32::cr_cbrtf(*x);
        });
    out
}
