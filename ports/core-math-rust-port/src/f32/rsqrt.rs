// Correctly-rounded reciprocal square root of binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/e362598277cb03efd5de6e4fb78cea830a10f1a6/src/binary32/rsqrt/rsqrtf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

/// Correctly-rounded reciprocal square root of binary32 value.
#[must_use]
pub fn cr_rsqrtf(x: f32) -> f32 {
    let mut xd: f64 = 0.0_f64;
    xd = f64::from(x);
    let mut ix: f32 = 0.0_f32;
    ix = x;
    if crate::utils::unlikely(
        ((f32::to_bits(ix)) >= (2139095040_u32)) || ((f32::to_bits(ix)) == (0_u32)),
    ) {
        if ((f32::to_bits(ix)) << (1_u32)) == (0_u32) {
            return (1.0_f32) / (x);
        }
        if ((f32::to_bits(ix)) >> (31_u32)) != (0_u32) {
            ix = f32::from_bits((f32::to_bits(ix)) & (2147483647_u32));
            if (f32::to_bits(ix)) > (2139095040_u32) {
                return (x) + (x);
            }
            return f32::NAN;
        }
        if ((f32::to_bits(ix)) << (9_u32)) == (0_u32) {
            return 0.0_f32;
        }
        return (x) + (x);
    }
    let mut c: f64 = 0.0_f64;
    c = 1.0_f64;
    let mut sq: f64 = 0.0_f64;
    sq = f64::sqrt(xd);
    let mut m: u32 = 0_u32;
    m = (f32::to_bits(ix)) << (8_u32);
    if crate::utils::unlikely(
        (((f32::to_bits(ix)) == (3112490_u32)) || ((m) == (3187189760_u32)))
            || ((m) == (1438104832_u32)),
    ) {
        c = 0.9999999999999998_f64;
    }
    return ((sq) * ((c) / (xd))) as f32;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        crate::utils::check_unary_f32(
            (0..=u32::MAX).into_iter().map(f32::from_bits),
            super::cr_rsqrtf,
            core_math::rsqrtf,
            "rsqrt",
        );
    }
}
