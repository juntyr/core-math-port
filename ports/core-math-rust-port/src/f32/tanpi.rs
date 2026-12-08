// Correctly-rounded tangent of binary32 value for angles in half-revolutions
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanpi/tanpif.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

/// Correctly-rounded tangent of binary32 value for angles in half-revolutions
#[must_use]
pub fn cr_tanpif(x: f32) -> f32 {
    let mut ix: f32 = 0.0_f32;
    ix = x;
    let mut e: u32 = 0_u32;
    e = (f32::to_bits(ix)) & (2139095040_u32);
    if crate::utils::unlikely((e) > (1258291200_u32)) {
        if (e) == (2139095040_u32) {
            if ((f32::to_bits(ix)) << (9_u32)) == (0_u32) {
                return f32::NAN;
            }
            return (x) + (x);
        }
        return (f64::copysign(0.0_f64, f64::from(x))) as f32;
    }
    let mut x4: f32 = 0.0_f32;
    x4 = (4.0_f32) * (x);
    let mut nx4: f32 = 0.0_f32;
    nx4 = f32::round_ties_even(x4);
    let mut dx4: f32 = 0.0_f32;
    dx4 = (x4) - (nx4);
    let mut ni: f32 = 0.0_f32;
    ni = f32::round_ties_even(x);
    let mut zf: f32 = 0.0_f32;
    zf = (x) - (ni);
    if crate::utils::unlikely((dx4) == (0.0_f32)) {
        let mut k: i32 = 0_i32;
        k = (x4) as i32;
        if ((k) & (1_i32)) != (0_i32) {
            return f32::copysign(1.0_f32, zf);
        }
        k &= 6_i32;
        if (k) == (0_i32) {
            return f32::copysign(0.0_f32, x);
        }
        if (k) == (4_i32) {
            return -(f32::copysign(0.0_f32, x));
        }
        if (k) == (2_i32) {
            return f32::INFINITY;
        }
        return f32::NEG_INFINITY;
    }
    ix = zf;
    let mut a: u32 = 0_u32;
    a = (f32::to_bits(ix)) & (2147483647_u32);
    if crate::utils::unlikely((a) == (1049835522_u32)) {
        return (f32::copysign(1.2687947_f32, zf)) + (f32::copysign(2.9802322e-8_f32, zf));
    }
    if crate::utils::unlikely((a) == (955410053_u32)) {
        return (f32::copysign(0.00036312273_f32, zf)) + (f32::copysign(7.275958e-12_f32, zf));
    }
    let mut z: f64 = 0.0_f64;
    z = f64::from(zf);
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let cn: &[f64; 4] = &[
        0.7853981633974484_f64,
        -0.2805387264887832_f64,
        0.02201158908691473_f64,
        -0.00023103959012326923_f64,
    ];
    let cd: &[f64; 4] = &[
        1.0_f64,
        -0.6470611340915767_f64,
        0.0973140255480054_f64,
        -0.0032269805489163333_f64,
    ];
    let mut z4: f64 = 0.0_f64;
    z4 = (z2) * (z2);
    let mut r: f64 = 0.0_f64;
    r = (((z) - ((z) * (z2)))
        * ((((cn)[0_usize]) + ((z2) * ((cn)[1_usize])))
            + ((z4) * (((cn)[2_usize]) + ((z2) * ((cn)[3_usize]))))))
        / (((((cd)[0_usize]) + ((z2) * ((cd)[1_usize])))
            + ((z4) * (((cd)[2_usize]) + ((z2) * ((cd)[3_usize])))))
            * ((0.25_f64) - (z2)));
    return (r) as f32;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        crate::utils::check_unary_f32(
            (0..=u32::MAX).into_iter().map(f32::from_bits),
            super::cr_tanpif,
            core_math::tanpif,
            "tanpi",
        );
    }
}
