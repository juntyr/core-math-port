// Correctly-rounded square root function for binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/ab72c7588dd7a65314688efb6c2cacd134a2460c/src/binary16/sqrt/sqrtf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

/// Correctly-rounded square root function for binary16 value.
#[must_use]
pub fn cr_sqrtf16(x: f16) -> f16 {
    return (f32::sqrt(f32::from(x))) as f16;
}
