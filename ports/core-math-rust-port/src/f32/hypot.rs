// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/d350cca6c3c22d4b5e57f6f0073869fc67627e38/src/binary32/hypot/hypotf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_hypotf(x: f32, y: f32) -> f32 {
    let ax: f32 = f32::abs(x);
    let mut ay: f32;
    ay = f32::abs(y);
    let tx: f32 = ax;
    let ty: f32 = ay;
    if ::core::hint::unlikely(
        ((f32::to_bits(tx)) >= (2139095040_u32)) || ((f32::to_bits(ty)) >= (2139095040_u32)),
    ) {
        let snan_x: i32 = i32::from(
            ((f32::to_bits(tx)) > (2139095040_u32))
                && ((((f32::to_bits(tx)) >> (22_u32)) & (1_u32)) == (0_u32)),
        );
        let snan_y: i32 = i32::from(
            ((f32::to_bits(ty)) > (2139095040_u32))
                && ((((f32::to_bits(ty)) >> (22_u32)) & (1_u32)) == (0_u32)),
        );
        if ((snan_x) != (0_i32)) || ((snan_y) != (0_i32)) {
            return (x) + (y);
        }
        if (f32::to_bits(tx)) == (2139095040_u32) {
            return ax;
        }
        if (f32::to_bits(ty)) == (2139095040_u32) {
            return ay;
        }
        return (ax) + (ay);
    }
    let at: f32 = f32::max(ax, ay);
    let c: f32;
    ay = f32::min(ax, ay);
    let xd: f64 = f64::from(at);
    let yd: f64 = f64::from(ay);
    let x2: f64 = (xd) * (xd);
    let y2: f64 = (yd) * (yd);
    let r2: f64 = (x2) + (y2);
    if ::core::hint::unlikely((yd) < ((xd) * (0.00024414061044808477_f64))) {
        c = f32::mul_add(0.00012207031_f32, ay, at);
        return c;
    }
    let r: f64 = f64::sqrt(r2);
    let mut t: f64;
    t = r;
    c = (r) as f32;
    if (f64::to_bits(t)) > (5183643170566569984_u64) {
        return c;
    }
    if ::core::hint::likely(
        ((u64::wrapping_add(f64::to_bits(t), 1_u64)) & (268435455_u64)) > (2_u64),
    ) {
        return c;
    }
    let cd: f64 = f64::from(c);
    if ((((cd) * (cd)) - (x2)) - (y2)) == (0_f64) {
        return c;
    }
    let ir2: f64 = (0.5_f64) / (r2);
    let dr2: f64 = ((x2) - (r2)) + (y2);
    let rs: f64 = (r) * (ir2);
    let dz: f64 = (dr2) - (f64::mul_add(r, r, -(r2)));
    let dr: f64 = (rs) * (dz);
    let rh: f64 = (r) + (dr);
    let rl: f64 = (dr) + ((r) - (rh));
    t = rh;
    if ::core::hint::likely(((f64::to_bits(t)) & (268435455_u64)) == (0_u64)) {
        if (rl) > (0_f64) {
            t += f64::from_bits((1_i32) as u64);
        }
        if (rl) < (0_f64) {
            t -= f64::from_bits((1_i32) as u64);
        }
    }
    (t) as f32
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_hypotf(x);
            let y2 = core_math::hypotf(x);
            assert_eq!(
                y1.to_bits(),
                y2.to_bits(),
                "hypotf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
