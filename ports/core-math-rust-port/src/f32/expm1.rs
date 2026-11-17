// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/expm1/expm1f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_expm1f(x: f32) -> f32 {
    let c: &[f64; 4] = &[
        1.0_f64,
        0.021660849391257477_f64,
        0.0002345984913513542_f64,
        1.6938658699950235e-6_f64,
    ];
    let ch: &[f64; 6] = &[
        0.02166084939249829_f64,
        0.0002345961982022468_f64,
        1.6938509724129055e-6_f64,
        9.172562701702629e-9_f64,
        3.973729405780548e-11_f64,
        1.4345723178374038e-13_f64,
    ];
    let td: &[f64; 32] = &[
        1.0_f64,
        1.0218971486541166_f64,
        1.0442737824274138_f64,
        1.0671404006768237_f64,
        1.0905077326652577_f64,
        1.1143867425958924_f64,
        1.1387886347566916_f64,
        1.1637248587775775_f64,
        1.189207115002721_f64,
        1.215247359980469_f64,
        1.241857812073484_f64,
        1.2690509571917332_f64,
        1.2968395546510096_f64,
        1.3252366431597413_f64,
        1.3542555469368927_f64,
        1.383909881963832_f64,
        1.4142135623730951_f64,
        1.4451808069770467_f64,
        1.4768261459394993_f64,
        1.5091644275934228_f64,
        1.5422108254079407_f64,
        1.5759808451078865_f64,
        1.6104903319492543_f64,
        1.645755478153965_f64,
        1.681792830507429_f64,
        1.718619298122478_f64,
        1.7562521603732995_f64,
        1.7947090750031072_f64,
        1.8340080864093424_f64,
        1.8741676341103_f64,
        1.9152065613971474_f64,
        1.9571441241754002_f64,
    ];
    let mut iln2: f64 = 0.0_f64;
    iln2 = 46.16624130844683_f64;
    let mut big: f64 = 0.0_f64;
    big = 6755399441055744.0_f64;
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(t);
    let mut ax: u32 = 0_u32;
    ax = (ux) << (1_u32);
    if ::core::hint::likely((ax) < (2084569088_u32)) {
        if ::core::hint::unlikely((ax) < (1735002600_u32)) {
            if ::core::hint::unlikely((ax) == (0_u32)) {
                return x;
            }
            let mut res: f32 = 0.0_f32;
            res = f32::mul_add(f32::abs(x), 2.9802322e-8_f32, x);
            return res;
        }
        let b: &[f64; 8] = &[
            0.49999999999999656_f64,
            0.16666666666667135_f64,
            0.041666666668544565_f64,
            0.008333333332479211_f64,
            0.0013888886118215516_f64,
            0.00019841274040338812_f64,
            2.4816724201894197e-5_f64,
            2.755731951095977e-6_f64,
        ];
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        let mut r: f64 = 0.0_f64;
        r = (z)
            + ((z2)
                * (((((b)[0_usize]) + ((z) * ((b)[1_usize])))
                    + ((z2) * (((b)[2_usize]) + ((z) * ((b)[3_usize])))))
                    + ((z4)
                        * ((((b)[4_usize]) + ((z) * ((b)[5_usize])))
                            + ((z2) * (((b)[6_usize]) + ((z) * ((b)[7_usize]))))))));
        return (r) as f32;
    }
    if ::core::hint::unlikely((ax) >= (2237850672_u32)) {
        if (ax) > (4278190080_u32) {
            return (x) + (x);
        }
        if ::core::hint::unlikely(((ux) >> (31_u32)) != (0_u32)) {
            if (ax) == (4278190080_u32) {
                return -1.0_f32;
            }
            return -1.0_f32;
        }
        if (ax) == (4278190080_u32) {
            return (x) * (x);
        }
        return (3.4028235e38_f32) * (x);
    }
    let mut a: f64 = 0.0_f64;
    a = (iln2) * (z);
    let mut ia: f64 = 0.0_f64;
    ia = f64::round_ties_even(a);
    let mut h: f64 = 0.0_f64;
    h = (a) - (ia);
    let mut h2: f64 = 0.0_f64;
    h2 = (h) * (h);
    let mut u: f64 = 0.0_f64;
    u = (ia) + (big);
    let mut c2: f64 = 0.0_f64;
    c2 = ((c)[2_usize]) + ((h) * ((c)[3_usize]));
    let mut c0: f64 = 0.0_f64;
    c0 = ((c)[0_usize]) + ((h) * ((c)[1_usize]));
    let tdl: &[f64; 32] = td;
    let mut sv: f64 = 0.0_f64;
    sv = f64::from_bits(u64::wrapping_add(
        f64::to_bits((tdl)[((f64::to_bits(u)) & (31_u64)) as usize]),
        ((f64::to_bits(u)) >> (5_u64)) << (52_u64),
    ));
    let mut r: f64 = 0.0_f64;
    r = (((c0) + ((h2) * (c2))) * (sv)) - (1.0_f64);
    let mut ub: f32 = 0.0_f32;
    ub = (r) as f32;
    let mut lb: f32 = 0.0_f32;
    lb = ((r) - ((sv) * (1.433306806575274e-10_f64))) as f32;
    if ::core::hint::unlikely((ub) != (lb)) {
        if ::core::hint::unlikely((ux) > (3247087907_u32)) {
            return -1.0_f32;
        }
        let mut iln2h: f64 = 0.0_f64;
        iln2h = 46.16624128818512_f64;
        let mut iln2l: f64 = 0.0_f64;
        iln2l = 2.026170940661134e-8_f64;
        let mut s: f64 = 0.0_f64;
        s = sv;
        h = (((iln2h) * (z)) - (ia)) + ((iln2l) * (z));
        h2 = (h) * (h);
        let mut w: f64 = 0.0_f64;
        w = (s) * (h);
        r = ((s) - (1.0_f64))
            + ((w)
                * ((((ch)[0_usize]) + ((h) * ((ch)[1_usize])))
                    + ((h2)
                        * ((((ch)[2_usize]) + ((h) * ((ch)[3_usize])))
                            + ((h2) * (((ch)[4_usize]) + ((h) * ((ch)[5_usize]))))))));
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
            let y1 = super::cr_expm1f(x);
            let y2 = core_math::expm1f(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "expm1f({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
