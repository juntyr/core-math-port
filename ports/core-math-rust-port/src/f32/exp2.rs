// Correctly-rounded 2^x function for binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2/exp2f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn as_special(x: f32) -> f32 {
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut ux: u32 = 0_u32;
    ux = (f32::to_bits(t)) << (1_u32);
    if (ux) >= (4278190080_u32) {
        if (ux) > (4278190080_u32) {
            return (x) + (x);
        }
        let ir: &[f32; 2] = &[f32::INFINITY, 0.0_f32];
        return (ir)[((f32::to_bits(t)) >> (31_u32)) as usize];
    }
    if (f32::to_bits(t)) >= (3272933376_u32) {
        let mut z: f64 = 0.0_f64;
        z = f64::from(x);
        let mut y: f64 = 0.0_f64;
        y = (1.401298464324817e-45_f64) + (((z) + (149.0_f64)) * (7.006492321624085e-46_f64));
        y = f64::max(y, 3.503246160812043e-46_f64);
        let mut r: f32 = 0.0_f32;
        r = (y) as f32;
        return r;
    }
    let mut r: f32 = 0.0_f32;
    r = f32::INFINITY;
    return r;
}
/// Correctly-rounded 2^x function for binary32 value.
#[must_use]
pub fn cr_exp2f(x: f32) -> f32 {
    let tb: &[f64; 64] = &[
        1.0_f64,
        1.0108892860517005_f64,
        1.0218971486541166_f64,
        1.0330248790212284_f64,
        1.0442737824274138_f64,
        1.0556451783605572_f64,
        1.0671404006768237_f64,
        1.0787607977571199_f64,
        1.0905077326652577_f64,
        1.102382583307841_f64,
        1.1143867425958924_f64,
        1.1265216186082418_f64,
        1.1387886347566916_f64,
        1.1511892299529827_f64,
        1.1637248587775775_f64,
        1.1763969916502812_f64,
        1.189207115002721_f64,
        1.202156731452703_f64,
        1.215247359980469_f64,
        1.22848053610687_f64,
        1.241857812073484_f64,
        1.255380757024691_f64,
        1.2690509571917332_f64,
        1.2828700160787783_f64,
        1.2968395546510096_f64,
        1.3109612115247644_f64,
        1.3252366431597413_f64,
        1.339667524053303_f64,
        1.3542555469368927_f64,
        1.3690024229745905_f64,
        1.383909881963832_f64,
        1.3989796725383112_f64,
        1.4142135623730951_f64,
        1.42961333839197_f64,
        1.4451808069770467_f64,
        1.460917794180647_f64,
        1.4768261459394993_f64,
        1.4929077282912648_f64,
        1.5091644275934228_f64,
        1.5255981507445384_f64,
        1.5422108254079407_f64,
        1.559004400237837_f64,
        1.5759808451078865_f64,
        1.593142151342267_f64,
        1.6104903319492543_f64,
        1.6280274218573478_f64,
        1.645755478153965_f64,
        1.6636765803267364_f64,
        1.681792830507429_f64,
        1.7001063537185235_f64,
        1.718619298122478_f64,
        1.7373338352737062_f64,
        1.7562521603732995_f64,
        1.7753764925265212_f64,
        1.7947090750031072_f64,
        1.8142521755003989_f64,
        1.8340080864093424_f64,
        1.8539791250833855_f64,
        1.8741676341103_f64,
        1.8945759815869656_f64,
        1.9152065613971474_f64,
        1.9360617934922943_f64,
        1.9571441241754002_f64,
        1.978456026387951_f64,
    ];
    let mut t: f32 = 0.0_f32;
    t = x;
    if crate::utils::unlikely(((f32::to_bits(t)) & (65535_u32)) == (0_u32)) {
        let mut k: i32 = 0_i32;
        k = u32::cast_signed(u32::wrapping_sub(
            ((f32::to_bits(t)) >> (23_u32)) & (255_u32),
            127_u32,
        ));
        if crate::utils::unlikely(
            (0_i32..9_i32).contains(&(k))
                && (((f32::to_bits(t)) << (i32::cast_unsigned((9_i32) + (k)))) == (0_u32)),
        ) {
            let mut msk: i32 = 0_i32;
            msk = (u32::cast_signed(f32::to_bits(t))) >> (31_i32);
            let mut m: i32 = 0_i32;
            m = u32::cast_signed(
                (((f32::to_bits(t)) & (8388607_u32)) | (8388608_u32))
                    >> (i32::cast_unsigned((23_i32) - (k))),
            );
            m = (((m) ^ (msk)) - (msk)) + (127_i32);
            if ((m) > (0_i32)) && ((m) < (255_i32)) {
                t = f32::from_bits(i32::cast_unsigned((m) << (23_i32)));
                return t;
            } else {
                if ((m) <= (0_i32)) && ((m) > (-23_i32)) {
                    t = f32::from_bits(i32::cast_unsigned((1_i32) << ((22_i32) + (m))));
                    return t;
                }
            }
        }
    }
    let mut ux: u32 = 0_u32;
    ux = (f32::to_bits(t)) << (1_u32);
    if crate::utils::unlikely(!(1694498816_u32..2248146944_u32).contains(&(ux))) {
        if crate::utils::likely((ux) < (1694498816_u32)) {
            return (1.0_f32) + (x);
        }
        if !(((f32::to_bits(t)) >= (3271557120_u32)) && ((f32::to_bits(t)) < (3272933376_u32))) {
            return as_special(x);
        }
    }
    let mut offd: f64 = 0.0_f64;
    offd = 105553116266496.0_f64;
    let mut xd: f64 = 0.0_f64;
    xd = f64::from(x);
    let mut h: f64 = 0.0_f64;
    h = (xd) - (((xd) + (offd)) - (offd));
    let mut h2: f64 = 0.0_f64;
    h2 = (h) * (h);
    let mut u: f32 = 0.0_f32;
    u = (x) + (196608.0_f32);
    let mut sv: f64 = 0.0_f64;
    sv = (tb)[((f32::to_bits(u)) & (63_u32)) as usize];
    sv = f64::from_bits(u64::wrapping_add(
        f64::to_bits(sv),
        (u64::from((f32::to_bits(u)) >> (6_u32))) << (52_u64),
    ));
    let b: &[f64; 4] = &[
        1.0_f64,
        0.6931471805202393_f64,
        0.2402288551437867_f64,
        0.05550459682799693_f64,
    ];
    let mut r: f64 = 0.0_f64;
    r = (sv)
        * ((((b)[0_usize]) + ((h) * ((b)[1_usize])))
            + ((h2) * (((b)[2_usize]) + ((h) * ((b)[3_usize])))));
    let mut eps: f64 = 0.0_f64;
    eps = 1.4438228390645236e-10_f64;
    let mut ub: f32 = 0.0_f32;
    ub = (r) as f32;
    let mut lb: f32 = 0.0_f32;
    lb = ((r) - ((r) * (eps))) as f32;
    if crate::utils::likely((ub) != (lb)) {
        if crate::utils::unlikely((ux) <= (2045203054_u32)) {
            if (f32::to_bits(t)) == (994221367_u32) {
                return 1.0020605_f32;
            }
            if (f32::to_bits(t)) == (3170085175_u32) {
                return 0.9795943_f32;
            }
            if (f32::to_bits(t)) == (3100889126_u32) {
                return 0.99992996_f32;
            }
        }
        let c: &[f64; 6] = &[
            0.6931471805599453_f64,
            0.24022650695910072_f64,
            0.05550410866402609_f64,
            0.009618129107500536_f64,
            0.001333362331326638_f64,
            0.00015403602972146417_f64,
        ];
        r = (sv)
            + (((sv) * (h))
                * ((((c)[0_usize]) + ((h) * ((c)[1_usize])))
                    + ((h2)
                        * ((((c)[2_usize]) + ((h) * ((c)[3_usize])))
                            + ((h2) * (((c)[4_usize]) + ((h) * ((c)[5_usize]))))))));
        ub = (r) as f32;
    }
    return ub;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        crate::utils::check_unary_f32(
            (0..=u32::MAX).into_iter().map(f32::from_bits),
            super::cr_exp2f,
            core_math::exp2f,
            "exp2",
        );
    }
}
