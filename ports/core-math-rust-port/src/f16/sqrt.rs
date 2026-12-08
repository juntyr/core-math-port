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
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        crate::utils::check_unary_f16(
            (0..=u16::MAX).into_iter().map(f16::from_bits),
            super::cr_sqrtf16,
            core_math::sqrtf16,
            "sqrt",
        );
    }
}
