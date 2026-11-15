// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/a44b8b08c3e3feae8b51a9684b50464f9f24fb15/src/binary32/atan/atanf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_atanf(x: f32) -> f32 {
    let mut pi2: f64 = 0.0_f64;
    pi2 = 1.5707963267948966_f64;
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(((f32::to_bits(t)) >> (23_u32)) & (255_u32));
    let mut gt: i32 = 0_i32;
    gt = i32::from((e) >= (127_i32));
    let mut ta: u32 = 0_u32;
    ta = (f32::to_bits(t)) & (2147483647_u32);
    if ::core::hint::unlikely((ta) >= (1282409752_u32)) {
        if (ta) > (2139095040_u32) {
            return (x) + (x);
        }
        return (f64::copysign(pi2, f64::from(x))) as f32;
    }
    if ::core::hint::unlikely((e) < (114_i32)) {
        if ::core::hint::unlikely((e) < (102_i32)) {
            if ((f32::to_bits(t)) << (1_u32)) == (0_u32) {
                return x;
            }
            let mut res: f32 = 0.0_f32;
            res = f32::mul_add(-(x), f32::abs(x), x);
            return res;
        }
        return f32::mul_add((-0.33333334_f32) * (x), (x) * (x), x);
    }
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    if (gt) != (0_i32) {
        z = (1.0_f64) / (z);
    }
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0.0_f64;
    z4 = (z2) * (z2);
    let mut z8: f64 = 0.0_f64;
    z8 = (z4) * (z4);
    let cn: &[f64; 7] = &[
        0.33000489885804146_f64,
        0.8269936260181494_f64,
        0.7536692267812706_f64,
        0.3041250206581639_f64,
        0.052585465033265374_f64,
        0.0030928116297212196_f64,
        2.6680447001914062e-5_f64,
    ];
    let cd: &[f64; 7] = &[
        0.3300048988580414_f64,
        0.9369952589708292_f64,
        1.0_f64,
        0.4972028591750377_f64,
        0.1155090060414157_f64,
        0.0109022453539874_f64,
        0.00027322693677761577_f64,
    ];
    let mut cn0: f64 = 0.0_f64;
    cn0 = ((cn)[0_usize]) + ((z2) * ((cn)[1_usize]));
    let mut cn2: f64 = 0.0_f64;
    cn2 = ((cn)[2_usize]) + ((z2) * ((cn)[3_usize]));
    let mut cn4: f64 = 0.0_f64;
    cn4 = ((cn)[4_usize]) + ((z2) * ((cn)[5_usize]));
    let mut cn6: f64 = 0.0_f64;
    cn6 = (cn)[6_usize];
    cn0 += (z4) * (cn2);
    cn4 += (z4) * (cn6);
    cn0 += (z8) * (cn4);
    cn0 *= z;
    let mut cd0: f64 = 0.0_f64;
    cd0 = ((cd)[0_usize]) + ((z2) * ((cd)[1_usize]));
    let mut cd2: f64 = 0.0_f64;
    cd2 = ((cd)[2_usize]) + ((z2) * ((cd)[3_usize]));
    let mut cd4: f64 = 0.0_f64;
    cd4 = ((cd)[4_usize]) + ((z2) * ((cd)[5_usize]));
    let mut cd6: f64 = 0.0_f64;
    cd6 = (cd)[6_usize];
    cd0 += (z4) * (cd2);
    cd4 += (z4) * (cd6);
    cd0 += (z8) * (cd4);
    let mut r: f64 = 0.0_f64;
    r = (cn0) / (cd0);
    if (gt) == (0_i32) {
        return (r) as f32;
    }
    r = ((f64::copysign(0.008296326794896619_f64, z)) - (r)) + (f64::copysign(1.5625_f64, z));
    return (r) as f32;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_atanf(x);
            let y2 = core_math::atanf(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "atanf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
