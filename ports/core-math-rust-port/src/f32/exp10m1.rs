// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/exp10m1/exp10m1f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_exp10m1f(x: f32) -> f32 {
    let c: &[f64; 6] = &[
        0.043321698784995886_f64,
        0.0009383847928200837_f64,
        1.3550807712983854e-5_f64,
        1.4676119301623784e-7_f64,
        1.271309415715539e-9_f64,
        9.382438953978075e-12_f64,
    ];
    let tb: &[f64; 16] = &[
        1.0_f64,
        1.0442737824274138_f64,
        1.0905077326652577_f64,
        1.1387886347566916_f64,
        1.189207115002721_f64,
        1.241857812073484_f64,
        1.2968395546510096_f64,
        1.3542555469368927_f64,
        1.4142135623730951_f64,
        1.4768261459394993_f64,
        1.5422108254079405_f64,
        1.6104903319492543_f64,
        1.681792830507429_f64,
        1.7562521603732995_f64,
        1.8340080864093424_f64,
        1.9152065613971474_f64,
    ];
    let q: &[[f32; 2]; 2] = &[
        [3.4028235e38_f32, 3.4028235e38_f32],
        [-1.0_f32, 1.4901161e-8_f32],
    ];
    let mut iln10h: f64 = 0.0_f64;
    iln10h = 53.15084946155548_f64;
    let mut iln10l: f64 = 0.0_f64;
    iln10l = 5.664231660889386e-8_f64;
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(t);
    let mut ax: u32 = 0_u32;
    ax = (ux) & (2147483647_u32);
    if ::core::hint::unlikely((ux) > (3237008113_u32)) {
        if (ax) > (2139095040_u32) {
            return (x) + (x);
        }
        return if (ux) == (4286578688_u32) {
            (&(q)[1_usize])[0_usize]
        } else {
            ((&(q)[1_usize])[0_usize]) + ((&(q)[1_usize])[1_usize])
        };
    } else {
        if ::core::hint::unlikely((ax) > (1109008538_u32)) {
            if (ax) >= (2139095040_u32) {
                return (x) + (x);
            }
            return ((&(q)[0_usize])[0_usize]) + ((&(q)[0_usize])[1_usize]);
        } else {
            if ::core::hint::unlikely((ax) < (1032439300_u32)) {
                let mut z2: f64 = 0.0_f64;
                z2 = (z) * (z);
                let mut r: f64 = 0.0_f64;
                if ::core::hint::unlikely((ax) < (1024860923_u32)) {
                    if ::core::hint::unlikely((ax) < (1015772835_u32)) {
                        if ::core::hint::unlikely((ax) < (1003285764_u32)) {
                            if ::core::hint::unlikely((ax) < (986657771_u32)) {
                                if ::core::hint::unlikely((ax) < (962238059_u32)) {
                                    if ::core::hint::unlikely((ax) < (922634827_u32)) {
                                        if ::core::hint::unlikely((ax) < (843087673_u32)) {
                                            if ::core::hint::unlikely((ax) < (610163673_u32)) {
                                                r = 2.302585092994046_f64;
                                            } else {
                                                if ::core::hint::unlikely((ux) == (748243835_u32)) {
                                                    return 1.0032137e-11_f32;
                                                }
                                                r = (2.302585092994046_f64)
                                                    + ((z) * (2.650949055239199_f64));
                                            }
                                        } else {
                                            if ::core::hint::unlikely((ux) == (3069845851_u32)) {
                                                return -1.716439e-5_f32;
                                            }
                                            r = (2.302585092994046_f64)
                                                + ((z)
                                                    * ((2.6509490552896504_f64)
                                                        + ((z) * (2.034678592293455_f64))));
                                        }
                                    } else {
                                        let cp: &[f64; 4] = &[
                                            2.3025850929940455_f64,
                                            2.650949055239199_f64,
                                            2.034678615732987_f64,
                                            1.1712551489193503_f64,
                                        ];
                                        r = (((cp)[0_usize]) + ((z) * ((cp)[1_usize])))
                                            + ((z2) * (((cp)[2_usize]) + ((z) * ((cp)[3_usize]))));
                                    }
                                } else {
                                    let cp: &[f64; 5] = &[
                                        2.302585092994046_f64,
                                        2.650949055238795_f64,
                                        2.034678592293874_f64,
                                        1.1712557955234444_f64,
                                        0.5393829294086526_f64,
                                    ];
                                    r = (((cp)[0_usize]) + ((z) * ((cp)[1_usize])))
                                        + ((z2)
                                            * (((cp)[2_usize])
                                                + ((z)
                                                    * (((cp)[3_usize])
                                                        + ((z) * ((cp)[4_usize]))))));
                                }
                            } else {
                                let cp: &[f64; 6] = &[
                                    2.302585092994046_f64,
                                    2.6509490552391983_f64,
                                    2.0346785922348913_f64,
                                    1.171255148951638_f64,
                                    0.5393869237082198_f64,
                                    0.20699584816918598_f64,
                                ];
                                r = (((cp)[0_usize]) + ((z) * ((cp)[1_usize])))
                                    + ((z2)
                                        * ((((cp)[2_usize]) + ((z) * ((cp)[3_usize])))
                                            + ((z2)
                                                * (((cp)[4_usize]) + ((z) * ((cp)[5_usize]))))));
                            }
                        } else {
                            let cp: &[f64; 7] = &[
                                2.302585092994046_f64,
                                2.650949055239251_f64,
                                2.0346785922933694_f64,
                                1.1712551474718793_f64,
                                0.5393829299326581_f64,
                                0.20700578860031116_f64,
                                0.06808936498242465_f64,
                            ];
                            r = (((cp)[0_usize]) + ((z) * ((cp)[1_usize])))
                                + ((z2)
                                    * ((((cp)[2_usize]) + ((z) * ((cp)[3_usize])))
                                        + ((z2)
                                            * (((cp)[4_usize])
                                                + ((z)
                                                    * (((cp)[5_usize])
                                                        + ((z) * ((cp)[6_usize]))))))));
                        }
                    } else {
                        let cp: &[f64; 8] = &[
                            2.3025850929940455_f64,
                            2.6509490552391997_f64,
                            2.0346785922965154_f64,
                            1.1712551489080671_f64,
                            0.5393829178836791_f64,
                            0.20699585338612078_f64,
                            0.0681028377687012_f64,
                            0.01959769448346071_f64,
                        ];
                        r = ((((cp)[0_usize]) + ((z) * ((cp)[1_usize])))
                            + ((z2) * (((cp)[2_usize]) + ((z) * ((cp)[3_usize])))))
                            + (((z2) * (z2))
                                * ((((cp)[4_usize]) + ((z) * ((cp)[5_usize])))
                                    + ((z2) * (((cp)[6_usize]) + ((z) * ((cp)[7_usize]))))));
                    }
                } else {
                    let cp: &[f64; 9] = &[
                        2.3025850929940455_f64,
                        2.650949055239182_f64,
                        2.0346785922935298_f64,
                        1.1712551489623777_f64,
                        0.5393829291431032_f64,
                        0.20699580881200672_f64,
                        0.06808937899251749_f64,
                        0.019609449708105794_f64,
                        0.005013928912273835_f64,
                    ];
                    r = ((((cp)[0_usize]) + ((z) * ((cp)[1_usize])))
                        + ((z2) * (((cp)[2_usize]) + ((z) * ((cp)[3_usize])))))
                        + (((z2) * (z2))
                            * ((((cp)[4_usize]) + ((z) * ((cp)[5_usize])))
                                + ((z2)
                                    * (((cp)[6_usize])
                                        + ((z) * (((cp)[7_usize]) + ((z) * ((cp)[8_usize]))))))));
                }
                r *= z;
                return (r) as f32;
            } else {
                if ::core::hint::unlikely(((ux) << (11_u32)) == (0_u32)) {
                    let mut k: u32 = 0_u32;
                    k = u32::wrapping_sub((ux) >> (21_u32), 508_u32);
                    if (k) <= (11_u32) {
                        if (k) == (0_u32) {
                            return 9.0_f32;
                        }
                        if (k) == (4_u32) {
                            return 99.0_f32;
                        }
                        if (k) == (6_u32) {
                            return 999.0_f32;
                        }
                        if (k) == (8_u32) {
                            return 9999.0_f32;
                        }
                        if (k) == (9_u32) {
                            return 99999.0_f32;
                        }
                        if (k) == (10_u32) {
                            return 999999.0_f32;
                        }
                        if (k) == (11_u32) {
                            return 9999999.0_f32;
                        }
                    }
                }
                let mut a: f64 = 0.0_f64;
                a = (iln10h) * (z);
                let mut ia: f64 = 0.0_f64;
                ia = f64::floor(a);
                let mut h: f64 = 0.0_f64;
                h = ((a) - (ia)) + ((iln10l) * (z));
                let mut i: i64 = 0_i64;
                i = (ia) as i64;
                let mut j: i64 = 0_i64;
                j = (i) & (15_i64);
                let mut e: i64 = 0_i64;
                e = (i) - (j);
                e >>= 4_i64;
                let mut s: f64 = 0.0_f64;
                s = (tb)[(j) as usize];
                let mut su: f64 = 0.0_f64;
                su = f64::from_bits(i64::cast_unsigned(((e) + (1023_i64)) << (52_i64)));
                s *= su;
                let mut h2: f64 = 0.0_f64;
                h2 = (h) * (h);
                let mut c0: f64 = 0.0_f64;
                c0 = ((c)[0_usize]) + ((h) * ((c)[1_usize]));
                let mut c2: f64 = 0.0_f64;
                c2 = ((c)[2_usize]) + ((h) * ((c)[3_usize]));
                let mut c4: f64 = 0.0_f64;
                c4 = ((c)[4_usize]) + ((h) * ((c)[5_usize]));
                c0 += (h2) * ((c2) + ((h2) * (c4)));
                let mut w: f64 = 0.0_f64;
                w = (s) * (h);
                return (((s) - (1.0_f64)) + ((w) * (c0))) as f32;
            }
        }
    }
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_exp10m1f(x);
            let y2 = core_math::exp10m1f(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "exp10m1f({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
