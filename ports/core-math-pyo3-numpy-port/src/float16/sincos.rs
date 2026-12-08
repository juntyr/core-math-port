// Correctly-rounded sincos of binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/sincos/sincosf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded sincos of binary16 value.
pub fn cr_sincosf16<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> (
    numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>>,
    numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>>,
) {
    let s = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    let c = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(numpy::PyArrayMethods::readwrite(&s).as_array_mut())
        .and(numpy::PyArrayMethods::readwrite(&c).as_array_mut())
        .for_each(|x, s, c| {
            let mut s_f16: f16 = f16::from_bits(s.to_bits());
            let mut c_f16: f16 = f16::from_bits(c.to_bits());
            core_math_rust_port::f16::cr_sincosf16(
                f16::from_bits(x.to_bits()),
                &mut s_f16,
                &mut c_f16,
            );
            *s = half::f16::from_bits(s_f16.to_bits());
            *c = half::f16::from_bits(c_f16.to_bits());
        });
    (s, c)
}
