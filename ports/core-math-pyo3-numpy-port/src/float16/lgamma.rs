// Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/lgamma/lgammaf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value.
pub fn cr_lgammaf16<'py>(
    py: numpy::pyo3::Python<'py>,
    xf16: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> (
    numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>>,
    numpy::pyo3::Bound<'py, numpy::PyArrayDyn<i32>>,
) {
    let out = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*xf16), false);
    let signgam = numpy::PyArrayDyn::<i32>::zeros(py, numpy::PyArrayMethods::dims(&*xf16), false);
    numpy::ndarray::Zip::from(xf16.as_array())
        .and(numpy::PyArrayMethods::readwrite(&signgam).as_array_mut())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|xf16, signgam, out| {
            let out_f16: f16;
            (out_f16, *signgam) =
                core_math_rust_port::f16::cr_lgammaf16(f16::from_bits(xf16.to_bits()));
            *out = half::f16::from_bits(out_f16.to_bits());
        });
    (out, signgam)
}
