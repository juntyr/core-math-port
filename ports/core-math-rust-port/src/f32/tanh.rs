// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary32/tanh/tanhf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_tanhf(x: f32) -> f32 {
    let mut z: f64 = 0_f64;
    z = f64::from(x);
    let mut t: f32 = 0_f32;
    t = x;
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(t);
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(((ux) >> (23_u32)) & (255_u32));
    if ::core::hint::unlikely((e) == (255_i32)) {
        if ((ux) << (9_u32)) != (0_u32) {
            return (x) + (x);
        }
        let ir: &[f32; 2] = &[1_f32, -1_f32];
        return (ir)[((ux) >> (31_u32)) as usize];
    }
    if ::core::hint::unlikely((e) < (115_i32)) {
        if ::core::hint::unlikely((e) < (102_i32)) {
            if ::core::hint::unlikely(((ux) << (1_u32)) == (0_u32)) {
                return x;
            }
            let mut res: f32 = 0_f32;
            res = f32::mul_add(-(x), f32::abs(x), x);
            return res;
        }
        let mut x2: f32 = 0_f32;
        x2 = (x) * (x);
        return f32::mul_add(x, (-0.33333334_f32) * (x2), x);
    }
    if ((ux) << (1_u32)) > (2183158118_u32) {
        return (f32::copysign(1_f32, x)) - (f32::copysign(0.000000029802322_f32, x));
    }
    let mut z2: f64 = 0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0_f64;
    z4 = (z2) * (z2);
    let mut z8: f64 = 0_f64;
    z8 = (z4) * (z4);
    let cn: &[f64; 8] = &[
        1_f64,
        0.14869591254532963_f64,
        0.00551287098907202_f64,
        0.00007653349704714027_f64,
        0.00000044724281332217524_f64,
        0.0000000010666590627970085_f64,
        0.0000000000008352093632538344_f64,
        0.00000000000000009376645859884988_f64,
    ];
    let cd: &[f64; 8] = &[
        1_f64,
        0.4820292458786627_f64,
        0.03285595294862704_f64,
        0.0007262056643542124_f64,
        0.000006510296665448557_f64,
        0.000000024619801106746077_f64,
        0.000000000035204157099784045_f64,
        0.000000000000012726168760182741_f64,
    ];
    let mut n0: f64 = 0_f64;
    n0 = ((cn)[0_usize]) + ((z2) * ((cn)[1_usize]));
    let mut n2: f64 = 0_f64;
    n2 = ((cn)[2_usize]) + ((z2) * ((cn)[3_usize]));
    let mut n4: f64 = 0_f64;
    n4 = ((cn)[4_usize]) + ((z2) * ((cn)[5_usize]));
    let mut n6: f64 = 0_f64;
    n6 = ((cn)[6_usize]) + ((z2) * ((cn)[7_usize]));
    n0 += (z4) * (n2);
    n4 += (z4) * (n6);
    n0 += (z8) * (n4);
    let mut d0: f64 = 0_f64;
    d0 = ((cd)[0_usize]) + ((z2) * ((cd)[1_usize]));
    let mut d2: f64 = 0_f64;
    d2 = ((cd)[2_usize]) + ((z2) * ((cd)[3_usize]));
    let mut d4: f64 = 0_f64;
    d4 = ((cd)[4_usize]) + ((z2) * ((cd)[5_usize]));
    let mut d6: f64 = 0_f64;
    d6 = ((cd)[6_usize]) + ((z2) * ((cd)[7_usize]));
    d0 += (z4) * (d2);
    d4 += (z4) * (d6);
    d0 += (z8) * (d4);
    let mut r: f64 = 0_f64;
    r = ((z) * (n0)) / (d0);
    (r) as f32
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_tanhf(x);
            let y2 = core_math::tanhf(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "tanhf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
