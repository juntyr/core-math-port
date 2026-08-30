// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/d350cca6c3c22d4b5e57f6f0073869fc67627e38/src/binary16/sqrt/sqrtf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_sqrtf16(x: f16) -> f16 {
    (f32::sqrt(f32::from(x))) as f16
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_sqrtf16(x);
            let y2 = core_math::sqrtf16(x);
            assert_eq!(
                y1.to_bits(),
                y2.to_bits(),
                "sqrtf16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
