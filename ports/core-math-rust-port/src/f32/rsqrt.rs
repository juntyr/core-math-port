// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/e362598277cb03efd5de6e4fb78cea830a10f1a6/src/binary32/rsqrt/rsqrtf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_rsqrtf(x: f32) -> f32 {
    let mut xd: f64 = 0.0_f64;
    xd = f64::from(x);
    let mut ix: f32 = 0.0_f32;
    ix = x;
    if ::core::hint::unlikely(
        ((f32::to_bits(ix)) >= (2139095040_u32)) || ((f32::to_bits(ix)) == (0_u32)),
    ) {
        if ((f32::to_bits(ix)) << (1_u32)) == (0_u32) {
            return (1.0_f32) / (x);
        }
        if ((f32::to_bits(ix)) >> (31_u32)) != (0_u32) {
            ix = f32::from_bits((f32::to_bits(ix)) & ((!(0_u32)) >> (i32::cast_unsigned(1_i32))));
            if (f32::to_bits(ix)) > (2139095040_u32) {
                return (x) + (x);
            }
            return ::core::hint::black_box(f32::from_bits(2143289344))/*NaN*/;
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
    if ::core::hint::unlikely(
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
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_rsqrtf(x);
            let y2 = core_math::rsqrtf(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "rsqrtf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
