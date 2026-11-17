// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary16/sqrt/sqrtf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_sqrtf16(x: f16) -> f16 {
    return (f32::sqrt(f32::from(x))) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_sqrtf16(x);
            let y2 = core_math::sqrtf16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "sqrtf16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
