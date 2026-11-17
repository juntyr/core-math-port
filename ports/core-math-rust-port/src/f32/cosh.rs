// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/cosh/coshf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_coshf(x: f32) -> f32 {
    let c: &[f64; 4] = &[
        1.0_f64,
        0.021660849391257477_f64,
        0.0002345984913513542_f64,
        1.6938658699950235e-6_f64,
    ];
    let ch: &[f64; 7] = &[
        1.0_f64,
        0.02166084939249829_f64,
        0.0002345961982022468_f64,
        1.6938509724129055e-6_f64,
        9.172562701702629e-9_f64,
        3.973729405780548e-11_f64,
        1.4345723178374038e-13_f64,
    ];
    let tb: &[u64; 32] = &[
        4602678819172646912_u64,
        4602777435163166068_u64,
        4602878210562689295_u64,
        4602981192656116561_u64,
        4603086429763752315_u64,
        4603193971263977898_u64,
        4603303867616420408_u64,
        4603416170385628897_u64,
        4603530932265269013_u64,
        4603648207102847435_u64,
        4603768049924977698_u64,
        4603890516963199277_u64,
        4604015665680362023_u64,
        4604143554797588354_u64,
        4604274244321825833_u64,
        4604407795574003077_u64,
        4604544271217802189_u64,
        4604683735289061236_u64,
        4604826253225820551_u64,
        4604971891899026963_u64,
        4605120719643910363_u64,
        4605272806292047333_u64,
        4605428223204126864_u64,
        4605587043303433565_u64,
        4605749341110064045_u64,
        4605915192775892551_u64,
        4606084676120302236_u64,
        4606257870666698857_u64,
        4606434857679824007_u64,
        4606615720203885407_u64,
        4606800543101522138_u64,
        4606989413093623104_u64,
    ];
    let mut iln2: f64 = 0.0_f64;
    iln2 = 46.16624130844683_f64;
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if ::core::hint::unlikely((ax) > (2238032376_u32)) {
        if (ax) >= (4278190080_u32) {
            return (x) * (x);
        }
        let mut r: f32 = 0.0_f32;
        r = f32::INFINITY;
        return r;
    }
    if ::core::hint::unlikely((ax) < (2080374784_u32)) {
        if ::core::hint::unlikely((ax) < (1946157056_u32)) {
            if ::core::hint::unlikely((ax) < (1711276032_u32)) {
                return f32::mul_add(f32::abs(x), 2.9802322e-8_f32, 1.0_f32);
            }
            return (((0.5_f32) * (x)) * (x)) + (1.0_f32);
        }
        let cp: &[f64; 4] = &[
            0.4999999999999984_f64,
            0.04166666666748819_f64,
            0.0013888887416776143_f64,
            2.4812354013894482e-5_f64,
        ];
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        return ((1.0_f64)
            + ((z2)
                * ((((cp)[0_usize]) + ((z2) * ((cp)[1_usize])))
                    + ((z4) * (((cp)[2_usize]) + ((z2) * ((cp)[3_usize])))))))
            as f32;
    }
    let mut a: f64 = 0.0_f64;
    a = (iln2) * (z);
    let mut ia: f64 = 0.0_f64;
    ia = f64::round_ties_even(a);
    let mut h: f64 = 0.0_f64;
    h = (a) - (ia);
    let mut h2: f64 = 0.0_f64;
    h2 = (h) * (h);
    let mut ja: f64 = 0.0_f64;
    ja = (ia) + (6755399441055744.0_f64);
    let mut jp: i64 = 0_i64;
    jp = u64::cast_signed(f64::to_bits(ja));
    let mut jm: i64 = 0_i64;
    jm = -(jp);
    let mut sp: f64 = 0.0_f64;
    sp = f64::from_bits(u64::wrapping_add(
        (tb)[((jp) & (31_i64)) as usize],
        (i64::cast_unsigned((jp) >> (5_i64))) << (52_u64),
    ));
    let mut sm: f64 = 0.0_f64;
    sm = f64::from_bits(u64::wrapping_add(
        (tb)[((jm) & (31_i64)) as usize],
        (i64::cast_unsigned((jm) >> (5_i64))) << (52_u64),
    ));
    let mut te: f64 = 0.0_f64;
    te = ((c)[0_usize]) + ((h2) * ((c)[2_usize]));
    let mut to: f64 = 0.0_f64;
    to = ((c)[1_usize]) + ((h2) * ((c)[3_usize]));
    let mut rp: f64 = 0.0_f64;
    rp = (sp) * ((te) + ((h) * (to)));
    let mut rm: f64 = 0.0_f64;
    rm = (sm) * ((te) - ((h) * (to)));
    let mut r: f64 = 0.0_f64;
    r = (rp) + (rm);
    let mut ub: f32 = 0.0_f32;
    ub = (r) as f32;
    let mut lb: f32 = 0.0_f32;
    lb = ((r) - ((1.45e-10_f64) * (r))) as f32;
    if ::core::hint::unlikely((ub) != (lb)) {
        let mut iln2h: f64 = 0.0_f64;
        iln2h = 46.16624128818512_f64;
        let mut iln2l: f64 = 0.0_f64;
        iln2l = 2.026170940661134e-8_f64;
        h = (((iln2h) * (z)) - (ia)) + ((iln2l) * (z));
        h2 = (h) * (h);
        te = (((ch)[0_usize]) + ((h2) * ((ch)[2_usize])))
            + (((h2) * (h2)) * (((ch)[4_usize]) + ((h2) * ((ch)[6_usize]))));
        to = ((ch)[1_usize]) + ((h2) * (((ch)[3_usize]) + ((h2) * ((ch)[5_usize]))));
        r = ((sp) * ((te) + ((h) * (to)))) + ((sm) * ((te) - ((h) * (to))));
        ub = (r) as f32;
    }
    return ub;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_coshf(x);
            let y2 = core_math::coshf(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "coshf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
