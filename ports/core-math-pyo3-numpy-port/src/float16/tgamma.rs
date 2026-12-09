// Correctly-rounded true gamma function for binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary16/tgamma/tgammaf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded true gamma function for binary16 value.
pub fn cr_tgammaf16<'py>(
    py: numpy::pyo3::Python<'py>,
    xf16: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>> {
    let out = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*xf16), false);
    numpy::ndarray::Zip::from(xf16.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|xf16, out| {
            let out_f16: f16 =
                core_math_rust_port::f16::cr_tgammaf16(f16::from_bits(xf16.to_bits()));
            *out = half::f16::from_bits(out_f16.to_bits());
        });
    out
}
