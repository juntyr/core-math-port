// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/6329007335102e37aba29b5b2ccfbe7b28f7379c/src/binary32/exp2m1/exp2m1f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_exp2m1f(x: f32) -> f32 {
    let q: &[[f32; 2]; 3] = &[
        [3.4028235e38_f32, 3.4028235e38_f32],
        [3.4028235e38_f32, 1.0141205e31_f32],
        [-1.0_f32, 1.4901161e-8_f32],
    ];
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(t);
    let mut ax: u32 = 0_u32;
    ax = (ux) & (2147483647_u32);
    if ::core::hint::unlikely((ux) >= (3251109888_u32)) {
        if (ax) > (2139095040_u32) {
            return (x) + (x);
        }
        return if (ux) == (4286578688_u32) {
            (&(q)[2_usize])[0_usize]
        } else {
            ((&(q)[2_usize])[0_usize]) + ((&(q)[2_usize])[1_usize])
        };
    } else {
        if ::core::hint::unlikely((ax) >= (1124073472_u32)) {
            if (ax) > (2139095040_u32) {
                return (x) + (x);
            }
            let mut special: i32 = 0_i32;
            special = i32::from(
                ((x) == (128.0_f32))
                    && ((((&(q)[1_usize])[0_usize]) + ((&(q)[1_usize])[1_usize]))
                        == ((&(q)[1_usize])[0_usize])),
            );
            return if (ux) == (2139095040_u32) {
                x
            } else {
                ((&(q)[(special) as usize])[0_usize]) + ((&(q)[(special) as usize])[1_usize])
            };
        } else {
            if ::core::hint::unlikely((ax) < (1039752991_u32)) {
                let mut z2: f64 = 0.0_f64;
                z2 = (z) * (z);
                let mut r: f64 = 0.0_f64;
                if ::core::hint::unlikely((ax) < (1030202572_u32)) {
                    if ::core::hint::unlikely((ax) < (1017786350_u32)) {
                        if ::core::hint::unlikely((ax) < (1001133061_u32)) {
                            if ::core::hint::unlikely((ax) < (976586870_u32)) {
                                if ::core::hint::unlikely((ax) < (936586998_u32)) {
                                    if ::core::hint::unlikely((ax) < (857726338_u32)) {
                                        if ::core::hint::unlikely((ax) < (624470587_u32)) {
                                            r = 0.6931471805599453_f64;
                                        } else {
                                            r = (0.6931471805599454_f64)
                                                + ((z) * (0.24022650695910072_f64));
                                        }
                                    } else {
                                        if ::core::hint::unlikely((ux) == (3017297925_u32)) {
                                            return -6.98196e-8_f32;
                                        }
                                        if ::core::hint::unlikely((ux) == (859325069_u32)) {
                                            return 2.9736961e-8_f32;
                                        }
                                        let c: &[f64; 3] = &[
                                            0.6931471805599453_f64,
                                            0.24022650696367256_f64,
                                            0.05550410866482101_f64,
                                        ];
                                        r = ((c)[0_usize])
                                            + ((z) * (((c)[1_usize]) + ((z) * ((c)[2_usize]))));
                                    }
                                } else {
                                    if ::core::hint::unlikely((ux) == (948685391_u32)) {
                                        return 4.6204314e-5_f32;
                                    }
                                    let c: &[f64; 4] = &[
                                        0.6931471805599453_f64,
                                        0.24022650695910072_f64,
                                        0.05550410930422927_f64,
                                        0.009618129107686644_f64,
                                    ];
                                    r = (((c)[0_usize]) + ((z) * ((c)[1_usize])))
                                        + ((z2) * (((c)[2_usize]) + ((z) * ((c)[3_usize]))));
                                }
                            } else {
                                let c: &[f64; 5] = &[
                                    0.6931471805599453_f64,
                                    0.2402265069590641_f64,
                                    0.055504108664832436_f64,
                                    0.009618134417479019_f64,
                                    0.001333355815169557_f64,
                                ];
                                r = (((c)[0_usize]) + ((z) * ((c)[1_usize])))
                                    + ((z2)
                                        * (((c)[2_usize])
                                            + ((z) * (((c)[3_usize]) + ((z) * ((c)[4_usize]))))));
                            }
                        } else {
                            let c: &[f64; 6] = &[
                                0.6931471805599454_f64,
                                0.24022650695910067_f64,
                                0.05550410866322344_f64,
                                0.009618129107951784_f64,
                                0.0013333656890870747_f64,
                                0.0001540353035411431_f64,
                            ];
                            r = (((c)[0_usize]) + ((z) * ((c)[1_usize])))
                                + ((z2)
                                    * ((((c)[2_usize]) + ((z) * ((c)[3_usize])))
                                        + ((z2) * (((c)[4_usize]) + ((z) * ((c)[5_usize]))))));
                        }
                    } else {
                        let c: &[f64; 7] = &[
                            0.6931471805599453_f64,
                            0.24022650695910544_f64,
                            0.05550410866481867_f64,
                            0.009618129095800282_f64,
                            0.0013333558164648996_f64,
                            0.0001540427006814203_f64,
                            1.5252733783448092e-5_f64,
                        ];
                        r = (((c)[0_usize]) + ((z) * ((c)[1_usize])))
                            + ((z2)
                                * ((((c)[2_usize]) + ((z) * ((c)[3_usize])))
                                    + ((z2)
                                        * (((c)[4_usize])
                                            + ((z) * (((c)[5_usize]) + ((z) * ((c)[6_usize]))))))));
                    }
                } else {
                    let c: &[f64; 8] = &[
                        0.6931471805599453_f64,
                        0.24022650695910078_f64,
                        0.05550410866490448_f64,
                        0.009618129107593989_f64,
                        0.0013333557866797964_f64,
                        0.0001540353074233086_f64,
                        1.5255751829253785e-5_f64,
                        1.3215486693701843e-6_f64,
                    ];
                    r = ((((c)[0_usize]) + ((z) * ((c)[1_usize])))
                        + ((z2) * (((c)[2_usize]) + ((z) * ((c)[3_usize])))))
                        + (((z2) * (z2))
                            * ((((c)[4_usize]) + ((z) * ((c)[5_usize])))
                                + ((z2) * (((c)[6_usize]) + ((z) * ((c)[7_usize]))))));
                }
                r *= z;
                return (r) as f32;
            } else {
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
                let mut a: f64 = 0.0_f64;
                a = (16.0_f64) * (z);
                let mut ia: f64 = 0.0_f64;
                ia = f64::floor(a);
                let mut h: f64 = 0.0_f64;
                h = (a) - (ia);
                let mut h2: f64 = 0.0_f64;
                h2 = (h) * (h);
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
            let y1 = super::cr_exp2m1f(x);
            let y2 = core_math::exp2m1f(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "exp2m1f({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
