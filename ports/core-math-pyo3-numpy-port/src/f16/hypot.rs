// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/6329007335102e37aba29b5b2ccfbe7b28f7379c/src/binary16/hypot/hypotf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
pub fn cr_hypotf16<'py>(
    py: numpy::pyo3::Python<'py>,
    x: numpy::PyReadonlyArrayDyn<'py, half::f16>,
    y: numpy::PyReadonlyArrayDyn<'py, half::f16>,
) -> numpy::pyo3::Bound<'py, numpy::PyArrayDyn<half::f16>> {
    let out = numpy::PyArrayDyn::<half::f16>::zeros(py, numpy::PyArrayMethods::dims(&*x), false);
    numpy::ndarray::Zip::from(x.as_array())
        .and(y.as_array())
        .and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())
        .for_each(|x, y, out| {
            *out = half::f16::from_bits(
                core_math_rust_port::f16::cr_hypotf16(
                    f16::from_bits(x.to_bits()),
                    f16::from_bits(y.to_bits()),
                )
                .to_bits(),
            );
        });
    out
}
