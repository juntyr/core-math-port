// Correctly-rounded compound function for binary16 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/17f1c5829a0ac7b3e185581e702bc6184b63410f/src/binary16/compound/compoundf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded compound function for binary16 values.
pub fn cr_compoundf16<'py>(
    py: numpy::pyo3::Python<'py>,
    xf16: numpy::PyReadonlyArrayDyn<'py, half::f16>,
    yf16: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>> {
    let out = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*xf16), false);
    numpy::ndarray::Zip::from(xf16.as_array())
        .and(yf16.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|xf16, yf16, out| {
            *out = half::f16::from_bits(
                core_math_rust_port::f16::cr_compoundf16(
                    f16::from_bits(xf16.to_bits()),
                    f16::from_bits(yf16.to_bits()),
                )
                .to_bits(),
            );
        });
    out
}
