// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/d350cca6c3c22d4b5e57f6f0073869fc67627e38/src/binary32/atan/atanf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_atanf(x: f32) -> f32 {
    let pi2: f64 = 1.5707963267948966_f64;
    let t: f32 = x;
    let e: i32 = u32::cast_signed(((f32::to_bits(t)) >> (23_u32)) & (255_u32));
    let gt: i32 = i32::from((e) >= (127_i32));
    let ta: u32 = (f32::to_bits(t)) & (2147483647_u32);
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
            let res: f32 = f32::mul_add(-(x), f32::abs(x), x);
            return res;
        }
        return f32::mul_add((-0.33333334_f32) * (x), (x) * (x), x);
    }
    let mut z: f64;
    z = f64::from(x);
    if (gt) != (0_i32) {
        z = (1_f64) / (z);
    }
    let z2: f64 = (z) * (z);
    let z4: f64 = (z2) * (z2);
    let z8: f64 = (z4) * (z4);
    let cn: &[f64; 7] = &[
        0.33000489885804146_f64,
        0.8269936260181494_f64,
        0.7536692267812706_f64,
        0.3041250206581639_f64,
        0.052585465033265374_f64,
        0.0030928116297212196_f64,
        0.000026680447001914062_f64,
    ];
    let cd: &[f64; 7] = &[
        0.3300048988580414_f64,
        0.9369952589708292_f64,
        1_f64,
        0.4972028591750377_f64,
        0.1155090060414157_f64,
        0.0109022453539874_f64,
        0.00027322693677761577_f64,
    ];
    let mut cn0: f64;
    cn0 = ((cn)[0_usize]) + ((z2) * ((cn)[1_usize]));
    let cn2: f64 = ((cn)[2_usize]) + ((z2) * ((cn)[3_usize]));
    let mut cn4: f64;
    cn4 = ((cn)[4_usize]) + ((z2) * ((cn)[5_usize]));
    let cn6: f64 = (cn)[6_usize];
    cn0 += (z4) * (cn2);
    cn4 += (z4) * (cn6);
    cn0 += (z8) * (cn4);
    cn0 *= z;
    let mut cd0: f64;
    cd0 = ((cd)[0_usize]) + ((z2) * ((cd)[1_usize]));
    let cd2: f64 = ((cd)[2_usize]) + ((z2) * ((cd)[3_usize]));
    let mut cd4: f64;
    cd4 = ((cd)[4_usize]) + ((z2) * ((cd)[5_usize]));
    let cd6: f64 = (cd)[6_usize];
    cd0 += (z4) * (cd2);
    cd4 += (z4) * (cd6);
    cd0 += (z8) * (cd4);
    let mut r: f64;
    r = (cn0) / (cd0);
    if (gt) == (0_i32) {
        return (r) as f32;
    }
    r = ((f64::copysign(0.008296326794896619_f64, z)) - (r)) + (f64::copysign(1.5625_f64, z));
    (r) as f32
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_atanf(x);
            let y2 = core_math::atanf(x);
            assert_eq!(
                y1.to_bits(),
                y2.to_bits(),
                "atanf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
