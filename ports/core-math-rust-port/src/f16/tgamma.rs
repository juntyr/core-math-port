// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/77792c2c3933e950ae6b058e65018376402f0692/src/binary16/tgamma/tgammaf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_tgammaf16(xf16: f16) -> f16 {
    let mut x: f32 = 0_f32;
    x = f32::from(xf16);
    let mut t: f32 = 0_f32;
    t = x;
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if ::core::hint::unlikely((ax) >= (4278190080_u32)) {
        if (ax) == (4278190080_u32) {
            if ((f32::to_bits(t)) >> (31_u32)) != (0_u32) {
                return ((x) / (x)) as f16;
            }
            return (x) as f16;
        }
        return ((x) + (x)) as f16;
    }
    let mut z: f64 = 0_f64;
    z = f64::from(x);
    if ::core::hint::unlikely((ax) <= (1862270976_u32)) {
        let mut d: f64 = 0_f64;
        d = (((0.9890559953279725_f64) - ((0.9074790760808863_f64) * (z))) * (z))
            - (0.5772156649015329_f64);
        let mut f: f64 = 0_f64;
        f = ((1_f64) / (z)) + (d);
        let mut r: f16 = 0_f16;
        r = (f) as f16;
        return r;
    }
    let mut fx: f32 = 0_f32;
    fx = f32::floor(x);
    if ::core::hint::unlikely((x) >= (9.2265625_f32)) {
        return f16::INFINITY;
    }
    let mut k: i32 = 0_i32;
    k = (fx) as i32;
    if ::core::hint::unlikely((fx) == (x)) {
        if (x) == (0_f32) {
            return ((1_f32) / (x)) as f16;
        }
        if (x) < (0_f32) {
            return ((0_f32) / ::core::hint::black_box(0_f32)) as f16;
        }
        let mut t0: f64 = 0_f64;
        t0 = 1_f64;
        let mut x0: f64 = 0_f64;
        x0 = 1_f64;
        {
            let mut i: i32 = 0_i32;
            i = 1_i32;
            while (i) < (k) {
                t0 *= x0;
                i += 1_i32;
                x0 += 1_f64;
            }
        }
        return (t0) as f16;
    }
    if ::core::hint::unlikely((x) < (-16_f32)) {
        let sgn: &[f32; 2] = &[
            0.000000000000000000000000000000000000005877472_f32,
            -0.000000000000000000000000000000000000005877472_f32,
        ];
        return ((0.000000000000000000000000000000000000005877472_f32)
            * ((sgn)[((k) & (1_i32)) as usize])) as f16;
    }
    let c: &[f64; 16] = &[
        1.7877108988969403_f64,
        1.5591939012079508_f64,
        1.0510493266811867_f64,
        0.47065801829337245_f64,
        0.18881863831977497_f64,
        0.058831548411746724_f64,
        0.017825943652294146_f64,
        0.004228758148929772_f64,
        0.001097917853717287_f64,
        0.00019456568933897892_f64,
        0.00005197131759674315_f64,
        0.000004914144140610218_f64,
        0.000002437173471710669_f64,
        -0.00000014461519623063317_f64,
        0.00000018260131876052383_f64,
        -0.00000004919948895618967_f64,
    ];
    let mut m: f64 = 0_f64;
    m = (z) - (2.875_f64);
    let mut i: f64 = 0_f64;
    i = f64::round_ties_even(m);
    let mut step: f64 = 0_f64;
    step = f64::copysign(1_f64, i);
    let mut d: f64 = 0_f64;
    d = (m) - (i);
    let mut d2: f64 = 0_f64;
    d2 = (d) * (d);
    let mut d4: f64 = 0_f64;
    d4 = (d2) * (d2);
    let mut d8: f64 = 0_f64;
    d8 = (d4) * (d4);
    let mut f: f64 = 0_f64;
    f = (((((c)[0_usize]) + ((d) * ((c)[1_usize])))
        + ((d2) * (((c)[2_usize]) + ((d) * ((c)[3_usize])))))
        + ((d4)
            * ((((c)[4_usize]) + ((d) * ((c)[5_usize])))
                + ((d2) * (((c)[6_usize]) + ((d) * ((c)[7_usize])))))))
        + ((d8)
            * (((((c)[8_usize]) + ((d) * ((c)[9_usize])))
                + ((d2) * (((c)[10_usize]) + ((d) * ((c)[11_usize])))))
                + ((d4)
                    * ((((c)[12_usize]) + ((d) * ((c)[13_usize])))
                        + ((d2) * (((c)[14_usize]) + ((d) * ((c)[15_usize]))))))));
    let mut jm: i32 = 0_i32;
    jm = (f64::abs(i)) as i32;
    let mut w: f64 = 0_f64;
    w = 1_f64;
    if (jm) != (0_i32) {
        z -= (0.5_f64) + ((step) * (0.5_f64));
        w = z;
        {
            let mut j: i32 = 0_i32;
            j = (jm) - (1_i32);
            while (j) != (0_i32) {
                {
                    z -= step;
                    w *= z;
                }
                j -= 1_i32;
            }
        }
    }
    if (i) <= (-0.5_f64) {
        w = (1_f64) / (w);
    }
    f *= w;
    let mut r: f16 = 0_f16;
    r = (f) as f16;
    r
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_tgammaf16(x);
            let y2 = core_math::tgammaf16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "tgammaf16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
