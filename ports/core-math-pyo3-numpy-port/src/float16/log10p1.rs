// Correctly-rounded base-10 biased logarithm function for binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log10p1/log10p1f16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded base-10 biased logarithm function for binary16 value.
pub fn cr_log10p1f16<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>> {
    let out = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, out| {
            let out_f16: f16 = core_math_rust_port::f16::cr_log10p1f16(f16::from_bits(x.to_bits()));
            *out = half::f16::from_bits(out_f16.to_bits());
        });
    out
}
