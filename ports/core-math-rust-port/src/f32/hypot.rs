// Correctly-rounded Euclidean distance function (hypot) for binary32 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/hypot/hypotf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

/// Correctly-rounded Euclidean distance function (hypot) for binary32 values.
#[must_use]
pub fn cr_hypotf(x: f32, y: f32) -> f32 {
    let mut ax: f32 = 0.0_f32;
    ax = f32::abs(x);
    let mut ay: f32 = 0.0_f32;
    ay = f32::abs(y);
    let mut tx: f32 = 0.0_f32;
    tx = ax;
    let mut ty: f32 = 0.0_f32;
    ty = ay;
    if crate::utils::unlikely(
        ((f32::to_bits(tx)) >= (2139095040_u32)) || ((f32::to_bits(ty)) >= (2139095040_u32)),
    ) {
        let mut snan_x: i32 = 0_i32;
        snan_x = i32::from(
            ((f32::to_bits(tx)) > (2139095040_u32))
                && ((((f32::to_bits(tx)) >> (22_u32)) & (1_u32)) == (0_u32)),
        );
        let mut snan_y: i32 = 0_i32;
        snan_y = i32::from(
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
    let mut at: f32 = 0.0_f32;
    at = f32::max(ax, ay);
    let mut c: f32 = 0.0_f32;
    ay = f32::min(ax, ay);
    let mut xd: f64 = 0.0_f64;
    xd = f64::from(at);
    let mut yd: f64 = 0.0_f64;
    yd = f64::from(ay);
    let mut x2: f64 = 0.0_f64;
    x2 = (xd) * (xd);
    let mut y2: f64 = 0.0_f64;
    y2 = (yd) * (yd);
    let mut r2: f64 = 0.0_f64;
    r2 = (x2) + (y2);
    if crate::utils::unlikely((yd) < ((xd) * (0.00024414061044808477_f64))) {
        c = f32::mul_add(0.00012207031_f32, ay, at);
        return c;
    }
    let mut r: f64 = 0.0_f64;
    r = f64::sqrt(r2);
    let mut t: f64 = 0.0_f64;
    t = r;
    c = (r) as f32;
    if (f64::to_bits(t)) > (5183643170566569984_u64) {
        return c;
    }
    if crate::utils::likely(
        ((u64::wrapping_add(f64::to_bits(t), 1_u64)) & (268435455_u64)) > (2_u64),
    ) {
        return c;
    }
    let mut cd: f64 = 0.0_f64;
    cd = f64::from(c);
    if ((((cd) * (cd)) - (x2)) - (y2)) == (0.0_f64) {
        return c;
    }
    let mut ir2: f64 = 0.0_f64;
    ir2 = (0.5_f64) / (r2);
    let mut dr2: f64 = 0.0_f64;
    dr2 = ((x2) - (r2)) + (y2);
    let mut rs: f64 = 0.0_f64;
    rs = (r) * (ir2);
    let mut dz: f64 = 0.0_f64;
    dz = (dr2) - (f64::mul_add(r, r, -(r2)));
    let mut dr: f64 = 0.0_f64;
    dr = (rs) * (dz);
    let mut rh: f64 = 0.0_f64;
    rh = (r) + (dr);
    let mut rl: f64 = 0.0_f64;
    rl = (dr) + ((r) - (rh));
    t = rh;
    if crate::utils::likely(((f64::to_bits(t)) & (268435455_u64)) == (0_u64)) {
        if (rl) > (0.0_f64) {
            t = f64::from_bits(u64::wrapping_add(f64::to_bits(t), 1_u64));
        }
        if (rl) < (0.0_f64) {
            t = f64::from_bits(u64::wrapping_sub(f64::to_bits(t), 1_u64));
        }
    }
    return (t) as f32;
}
#[cfg(test)]
mod tests {
    #[test]
    fn sample() {
        let xs = crate::utils::samples_f32();
        crate::utils::check_binary_f32(
            itertools::Itertools::cartesian_product(xs.iter().copied(), xs.iter().copied()),
            super::cr_hypotf,
            core_math::hypotf,
            "hypot",
        );
    }

    #[test]
    fn worst_cases() {
        crate::utils::check_binary_f32(
            crate::utils::parse_worst_cases_binary_f32(include_str!(concat!(
                env!("CORE_MATH_SRC"),
                "/src/binary32/hypot/hypotf.wc"
            ))),
            super::cr_hypotf,
            core_math::hypotf,
            "hypot",
        );
    }
}
