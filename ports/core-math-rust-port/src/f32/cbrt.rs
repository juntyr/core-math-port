// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/cbrt/cbrtf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_cbrtf(x: f32) -> f32 {
    let escale: &[f64; 3] = &[1.0_f64, 1.2599210498948732_f64, 1.5874010519681996_f64];
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut u: u32 = 0_u32;
    u = f32::to_bits(t);
    let mut au: u32 = 0_u32;
    au = (u) << (1_u32);
    let mut sgn: u32 = 0_u32;
    sgn = (u) >> (31_u32);
    let mut e: u32 = 0_u32;
    e = (au) >> (24_u32);
    if ::core::hint::unlikely(!(16777216_u32..4278190080_u32).contains(&(au))) {
        if (au) >= (4278190080_u32) {
            return (x) + (x);
        }
        if (au) == (0_u32) {
            return x;
        }
        let mut nz: i32 = 0_i32;
        nz = (u32::cast_signed(u32::leading_zeros(au))) - (7_i32);
        au <<= i32::cast_unsigned(nz);
        e = u32::wrapping_sub(e, i32::cast_unsigned((nz) - (1_i32)));
    }
    let mut mant: u32 = 0_u32;
    mant = (au) & (16777215_u32);
    let mut cvt1: f64 = 0.0_f64;
    cvt1 = f64::from_bits(((u64::from(mant)) << (28_u64)) | (4607182418800017408_u64));
    e = u32::wrapping_add(e, 899_u32);
    let mut et: u32 = 0_u32;
    et = (e) / (3_u32);
    let mut it: u32 = 0_u32;
    it = (e) % (3_u32);
    let mut isc: u64 = 0_u64;
    isc = f64::to_bits((escale)[(it) as usize]);
    isc = u64::wrapping_add(isc, (u64::from(u32::wrapping_sub(et, 342_u32))) << (52_u64));
    isc |= (u64::from(sgn)) << (63_u64);
    let mut cvt2: f64 = 0.0_f64;
    cvt2 = f64::from_bits(isc);
    let c: &[f64; 8] = &[
        0.5685564078059381_f64,
        0.7024960185339382_f64,
        -0.39381000363475277_f64,
        0.21397507019181075_f64,
        -0.08593966563932363_f64,
        0.023134567971640832_f64,
        -0.003702862366439682_f64,
        0.00026571366637555694_f64,
    ];
    let mut z: f64 = 0.0_f64;
    z = cvt1;
    let mut r0: f64 = 0.0_f64;
    r0 = (-0.024975246527242426_f64) / (z);
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0.0_f64;
    z4 = (z2) * (z2);
    let mut f: f64 = 0.0_f64;
    f = (((((c)[0_usize]) + ((z) * ((c)[1_usize])))
        + ((z2) * (((c)[2_usize]) + ((z) * ((c)[3_usize])))))
        + ((z4)
            * ((((c)[4_usize]) + ((z) * ((c)[5_usize])))
                + ((z2) * (((c)[6_usize]) + ((z) * ((c)[7_usize])))))))
        + (r0);
    let mut r: f64 = 0.0_f64;
    r = (f) * (cvt2);
    let mut ub: f32 = 0.0_f32;
    ub = (r) as f32;
    let mut lb: f32 = 0.0_f32;
    lb = ((r) - ((cvt2) * (1.4182e-9_f64))) as f32;
    if ::core::hint::likely((ub) == (lb)) {
        cvt2 = r;
        return ub;
    }
    let mut u0: f64 = 0.0_f64;
    u0 = -13.34654827009379_f64;
    let mut h: f64 = 0.0_f64;
    h = (((f) * (f)) * (f)) - (z);
    f = (f) - ((((f) * (r0)) * (u0)) * (h));
    r = (f) * (cvt2);
    cvt1 = r;
    ub = (r) as f32;
    let mut m0: i64 = 0_i64;
    m0 = u64::cast_signed((f64::to_bits(cvt1)) << (19_u64));
    let mut m1: i64 = 0_i64;
    m1 = (m0) >> (63_i64);
    if ::core::hint::unlikely(((m0) ^ (m1)) < (2147483648_i64)) {
        cvt1 = f64::from_bits(
            (u64::wrapping_add(f64::to_bits(cvt1), ((1_i32) as u64) << ((31_i32) as u64)))
                & (18446744069414584320_u64),
        );
        ub = (cvt1) as f32;
    }
    return ub;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_cbrtf(x);
            let y2 = core_math::cbrtf(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "cbrtf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
