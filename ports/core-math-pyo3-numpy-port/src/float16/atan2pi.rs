// Correctly-rounded half revolution arctangent function of two binary16 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan2pi/atan2pif16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded half revolution arctangent function of two binary16 values.
pub fn cr_atan2pif16<'py>(
    py: numpy::pyo3::Python<'py>,
    yf16: numpy::PyReadonlyArrayDyn<'py, half::f16>,
    xf16: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>> {
    let out = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*yf16), false);
    numpy::ndarray::Zip::from(yf16.as_array())
        .and(xf16.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|yf16, xf16, out| {
            *out = half::f16::from_bits(
                core_math_rust_port::f16::cr_atan2pif16(
                    f16::from_bits(yf16.to_bits()),
                    f16::from_bits(xf16.to_bits()),
                )
                .to_bits(),
            );
        });
    out
}
