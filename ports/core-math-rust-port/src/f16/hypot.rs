// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary16/hypot/hypotf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn is_qnan(u: u16) -> i32 {
    return i32::from((32256_i32) <= ((i32::from(u)) & (32767_i32)));
}
fn is_inf(u: u16) -> i32 {
    return i32::from(((i32::from(u)) == (31744_i32)) || ((i32::from(u)) == (64512_i32)));
}
pub fn cr_hypotf16(x: f16, y: f16) -> f16 {
    let mut sx: f16 = 0.0_f16;
    sx = x;
    let mut sy: f16 = 0.0_f16;
    sy = y;
    let mut tx: f64 = 0.0_f64;
    tx = f64::from(x);
    let mut ty: f64 = 0.0_f64;
    ty = f64::from(y);
    let mut ret: f64 = 0.0_f64;
    ret = f64::sqrt(((tx) * (tx)) + ((ty) * (ty)));
    if ((is_inf(f16::to_bits(sx))) != (0_i32)) && ((is_qnan(f16::to_bits(sy))) != (0_i32)) {
        return ((tx) * (tx)) as f16;
    }
    if ((is_inf(f16::to_bits(sy))) != (0_i32)) && ((is_qnan(f16::to_bits(sx))) != (0_i32)) {
        return ((ty) * (ty)) as f16;
    }
    return (ret) as f16;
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
                assert!(
                    (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                    "hypotf16({x1} @ {b1:#04x}, {x2} @ {b2:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                    y1b = y1.to_bits(),
                    y2b = y2.to_bits()
                );
            }
        }
    }
}
