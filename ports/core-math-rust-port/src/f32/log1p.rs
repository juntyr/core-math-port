// Correctly-rounded biased argument natural logarithm function for binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/aa7673af82c86099079846d8b76e3fe9d2f8a58c/src/binary32/log1p/log1pf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn as_special(x: f32) -> f32 {
    let mut t: f32 = 0.0_f32;
    t = x;
    if (f32::to_bits(t)) == (3212836864_u32) {
        return f32::NEG_INFINITY;
    }
    if (f32::to_bits(t)) == (2139095040_u32) {
        return x;
    }
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if (ax) > (4278190080_u32) {
        return (x) + (x);
    }
    return f32::NAN;
}
/// Correctly-rounded biased argument natural logarithm function for binary32 value.
#[must_use]
pub fn cr_log1pf(x: f32) -> f32 {
    let x0: &[f64; 32] = &[
        0.9846153259277344_f64,
        0.9552239179611206_f64,
        0.9275362491607666_f64,
        0.9014084339141846_f64,
        0.8767123222351074_f64,
        0.8533333539962769_f64,
        0.8311688899993896_f64,
        0.810126543045044_f64,
        0.790123462677002_f64,
        0.7710843086242676_f64,
        0.7529411315917969_f64,
        0.7356321811676025_f64,
        0.719101071357727_f64,
        0.7032966613769531_f64,
        0.6881721019744873_f64,
        0.6736842393875122_f64,
        0.6597938537597656_f64,
        0.6464647054672241_f64,
        0.6336634159088135_f64,
        0.6213592290878296_f64,
        0.6095237731933594_f64,
        0.5981308221817017_f64,
        0.5871559381484985_f64,
        0.5765765905380249_f64,
        0.5663716793060303_f64,
        0.5565217733383179_f64,
        0.5470085144042969_f64,
        0.5378150939941406_f64,
        0.5289256572723389_f64,
        0.5203251838684082_f64,
        0.5119999647140503_f64,
        0.5039370059967041_f64,
    ];
    let lix: &[f64; 32] = &[
        0.015504246151250851_f64,
        0.04580949692638588_f64,
        0.07522340262177525_f64,
        0.10379681231873428_f64,
        0.13157636524993893_f64,
        0.15860500597289098_f64,
        0.18492226772413786_f64,
        0.21056481754676373_f64,
        0.2355660638728254_f64,
        0.2599575617004688_f64,
        0.2837682327459302_f64,
        0.3070250390308412_f64,
        0.3297533590262705_f64,
        0.3519764827724638_f64,
        0.37371632412254996_f64,
        0.3949937654106705_f64,
        0.41582783554970704_f64,
        0.43623667551594897_f64,
        0.45623735526113346_f64,
        0.4758458955673773_f64,
        0.4950773264131371_f64,
        0.5139457827778414_f64,
        0.5324648417209502_f64,
        0.5506470937489146_f64,
        0.5685047390885981_f64,
        0.5860489835469292_f64,
        0.6032909110533698_f64,
        0.6202404693671432_f64,
        0.6369073914671951_f64,
        0.6533013092762884_f64,
        0.6694307228711411_f64,
        0.6853040068348488_f64,
    ];
    let b: &[f64; 8] = &[
        1.0_f64,
        -0.5_f64,
        0.333333333333704_f64,
        -0.2500000000005929_f64,
        0.1999999921853749_f64,
        -0.16666665744658113_f64,
        0.1429098594542405_f64,
        -0.125052714602758_f64,
    ];
    let c: &[f64; 4] = &[
        0.9999999964978914_f64,
        -0.49999999241150506_f64,
        0.33339251544971726_f64,
        -0.2500690494115668_f64,
    ];
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(t);
    if crate::utils::unlikely((ux) >= (3212836864_u32)) {
        return as_special(x);
    }
    let mut ax: u32 = 0_u32;
    ax = (ux) & (2147483647_u32);
    if crate::utils::unlikely((ax) >= (2139095040_u32)) {
        return as_special(x);
    }
    if crate::utils::likely((ax) < (1015545856_u32)) {
        if crate::utils::unlikely((ax) < (855638016_u32)) {
            if (ax) == (0_u32) {
                return x;
            }
            let mut res: f32 = 0.0_f32;
            res = f32::mul_add(x, -(x), x);
            return res;
        }
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        let mut f: f64 = 0.0_f64;
        f = (z2)
            * (((((b)[1_usize]) + ((z) * ((b)[2_usize])))
                + ((z2) * (((b)[3_usize]) + ((z) * ((b)[4_usize])))))
                + ((z4) * (((b)[5_usize]) + ((z) * (((b)[6_usize]) + ((z) * ((b)[7_usize])))))));
        let mut r: f64 = 0.0_f64;
        r = (z) + (f);
        if crate::utils::unlikely(((f64::to_bits(r)) & (268435455_u64)) == (0_u64)) {
            r = (r) + ((16384.0_f64) * ((f) + ((z) - (r))));
        }
        return (r) as f32;
    } else {
        let mut tp: f64 = 0.0_f64;
        tp = (z) + (1.0_f64);
        let mut e: i32 = 0_i32;
        e = (u64::wrapping_sub((f64::to_bits(tp)) >> (52_u64), 1023_u64)) as i32;
        let mut m52: u64 = 0_u64;
        m52 = (f64::to_bits(tp)) & (4503599627370495_u64);
        let mut j: u32 = 0_u32;
        j = (((f64::to_bits(tp)) >> (47_u64)) & (31_u64)) as u32;
        let mut xd: f64 = 0.0_f64;
        xd = f64::from_bits((m52) | (4607182418800017408_u64));
        z = ((xd) * ((x0)[(j) as usize])) - (1.0_f64);
        let mut ln2: f64 = 0.0_f64;
        ln2 = 0.6931471805599453_f64;
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut r: f64 = 0.0_f64;
        r = (((ln2) * (f64::from(e))) + ((lix)[(j) as usize]))
            + ((z)
                * ((((c)[0_usize]) + ((z) * ((c)[1_usize])))
                    + ((z2) * (((c)[2_usize]) + ((z) * ((c)[3_usize]))))));
        let mut eps: f64 = 0.0_f64;
        eps = 2.1555e-11_f64;
        let mut ub: f32 = 0.0_f32;
        ub = (r) as f32;
        let mut lb: f32 = 0.0_f32;
        lb = ((r) - (eps)) as f32;
        if crate::utils::unlikely((ub) != (lb)) {
            let mut z4: f64 = 0.0_f64;
            z4 = (z2) * (z2);
            let mut f: f64 = 0.0_f64;
            f = (z2)
                * (((((b)[1_usize]) + ((z) * ((b)[2_usize])))
                    + ((z2) * (((b)[3_usize]) + ((z) * ((b)[4_usize])))))
                    + ((z4)
                        * (((b)[5_usize]) + ((z) * (((b)[6_usize]) + ((z) * ((b)[7_usize])))))));
            let mut lj: f64 = 0.0_f64;
            lj = ((lix)[(j) as usize]) - (1.063904520037795e-11_f64);
            let mut ln2l: f64 = 0.0_f64;
            ln2l = 1.4286068203094173e-6_f64;
            let mut ln2h: f64 = 0.0_f64;
            ln2h = 0.693145751953125_f64;
            let mut Lh: f64 = 0.0_f64;
            Lh = (ln2h) * (f64::from(e));
            let mut Ll: f64 = 0.0_f64;
            Ll = (ln2l) * (f64::from(e));
            Ll += z;
            let mut rh: f64 = 0.0_f64;
            rh = (Lh) + (lj);
            let mut rl: f64 = 0.0_f64;
            rl = (((Lh) - (rh)) + (lj)) + ((Ll) + (f));
            let mut fh: f32 = 0.0_f32;
            fh = ((rh) + (rl)) as f32;
            let mut Fl: f64 = 0.0_f64;
            Fl = ((rh) - (f64::from(fh))) + (rl);
            let mut fl: f32 = 0.0_f32;
            fl = (Fl) as f32;
            let mut tfl: f32 = 0.0_f32;
            tfl = (fl) * (2.0_f32);
            if (((fh) + (tfl)) - (fh)) == (tfl) {
                fl = (fl)
                    + ((f32::copysign(0.5_f32, ((Fl) - (f64::from(fl))) as f32)) * (f32::abs(fl)));
            }
            ub = (fh) + (fl);
        }
        return ub;
    }
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        crate::utils::check_unary_f32(
            (0..=u32::MAX).into_iter().map(f32::from_bits),
            super::cr_log1pf,
            core_math::log1pf,
            "log1p",
        );
    }
}
