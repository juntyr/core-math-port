// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan/atanf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const P0: &[f32; 4] = &[
    0.9999999_f32,
    -0.33332986_f32,
    0.19961715_f32,
    -0.13109651_f32,
];
const P1: &[f32; 5] = &[
    7.655292e-5_f32,
    0.9981035_f32,
    0.017510962_f32,
    -0.4130729_f32,
    0.18841027_f32,
];
const P2: &[f32; 5] = &[
    -0.006188768_f32,
    1.0456156_f32,
    -0.11873139_f32,
    -0.23781338_f32,
    0.10300782_f32,
];
const P3: &[f32; 5] = &[
    -0.0307224_f32,
    1.176713_f32,
    -0.38294777_f32,
    0.00022199114_f32,
    0.022133447_f32,
];
pub fn cr_atanf16(x: f16) -> f16 {
    let mut v: f32 = 0.0_f32;
    v = f32::from(x);
    let mut u: u32 = 0_u32;
    u = f32::to_bits(v);
    let mut au: u32 = 0_u32;
    au = (u) & (2147483647_u32);
    if (au) >= (2139095040_u32) {
        if (au) == (2139095040_u32) {
            return (if (u) == (2139095040_u32) {
                1.5707964_f32
            } else {
                -1.5707964_f32
            }) as f16;
        }
        return (x) + (x);
    }
    let mut t: f32 = 0.0_f32;
    t = v;
    let mut neg: i32 = 0_i32;
    neg = u32::cast_signed((u) >> (31_u32));
    let Neg: &[f32; 2] = &[1.0_f32, -1.0_f32];
    let mut s: f32 = 0.0_f32;
    s = (Neg)[(neg) as usize];
    t *= s;
    let mut reduce: i32 = 0_i32;
    reduce = i32::from((au) > (1065353216_u32));
    if (reduce) != (0_i32) {
        t = (1.0_f32) / (t);
    }
    let p: &[f32];
    let mut y: f32 = 0.0_f32;
    let mut c1: f32 = 0.0_f32;
    let mut c2: f32 = 0.0_f32;
    let mut c3: f32 = 0.0_f32;
    let mut c5: f32 = 0.0_f32;
    let mut tt: f32 = 0.0_f32;
    tt = (t) * (t);
    if (t) <= (0.25_f32) {
        if ((reduce) == (0_i32)) && ((t) <= (0.028396606_f32)) {
            if (au) == (0_u32) {
                return x;
            }
            t *= s;
            return (f32::mul_add(t, -1.1920929e-7_f32, t)) as f16;
        }
        if (au) == (1045864448_u32) {
            return (if (au) == (u) {
                0.20660402_f32
            } else {
                -0.20660402_f32
            }) as f16;
        }
        if (au) == (1091944448_u32) {
            return (if (au) == (u) {
                1.4643553_f32
            } else {
                -1.4643553_f32
            }) as f16;
        }
        if (au) == (1120083968_u32) {
            return (if (au) == (u) {
                1.5605468_f32
            } else {
                -1.5605468_f32
            }) as f16;
        }
        p = P0;
        c5 = f32::mul_add((p)[3_usize], tt, (p)[2_usize]);
        c1 = f32::mul_add((p)[1_usize], tt, (p)[0_usize]);
        c1 = f32::mul_add(c5, (tt) * (tt), c1);
        y = (t) * (c1);
    } else {
        p = if (t) <= (0.5_f32) {
            P1
        } else {
            if (t) <= (0.75_f32) { P2 } else { P3 }
        };
        c3 = f32::mul_add((p)[4_usize], t, (p)[3_usize]);
        c2 = f32::mul_add(c3, t, (p)[2_usize]);
        y = f32::mul_add((p)[1_usize], t, (p)[0_usize]);
        y = f32::mul_add(c2, tt, y);
    }
    if (reduce) != (0_i32) {
        y = (1.5707964_f32) - (y);
    }
    if (neg) != (0_i32) {
        y = -(y);
    }
    return (y) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_atanf16(x);
            let y2 = core_math::atanf16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "atanf16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
