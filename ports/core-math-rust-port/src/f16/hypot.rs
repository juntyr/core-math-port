// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/0311b824d1ead2fbe6c1ddf9544aaee78c7686e1/src/binary16/hypot/hypotf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_hypotf16(x: f16, y: f16) -> f16 {
    let tx: f64 = f64::from(x);
    let ty: f64 = f64::from(y);
    let ret: f64 = f64::sqrt(((tx) * (tx)) + ((ty) * (ty)));
    (ret) as f16
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b1 in 0..=u16::MAX {
            for b2 in 0..=u16::MAX {
                let x1 = f16::from_bits(b1);
                let x2 = f16::from_bits(b2);
                let y1 = super::cr_hypotf16(x1, x2);
                let y2 = core_math::hypotf16(x1, x2);
                assert_eq!(
                    y1.to_bits(),
                    y2.to_bits(),
                    "hypotf16({x1} @ {b1:#04x}, {x2} @ {b2:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                    y1b = y1.to_bits(),
                    y2b = y2.to_bits()
                );
            }
        }
    }
}
