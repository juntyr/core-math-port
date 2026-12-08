// Correctly-rounded Euclidean distance function (hypot) for binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/c765931fb285b2f5143556ccfb19c711f4bf3272/src/binary16/hypot/hypotf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[numpy::pyo3::pyfunction(crate = "numpy::pyo3")]
/// Correctly-rounded Euclidean distance function (hypot) for binary16 value.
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
