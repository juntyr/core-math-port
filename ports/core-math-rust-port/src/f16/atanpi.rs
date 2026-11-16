// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary16/atanpi/atanpif16.c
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
    0.99810356_f32,
    0.017510962_f32,
    -0.4130729_f32,
    0.18841027_f32,
];
const P2: &[f32; 5] = &[
    -0.006188768_f32,
    1.0456154_f32,
    -0.11873139_f32,
    -0.23781338_f32,
    0.10300782_f32,
];
const P3: &[f32; 5] = &[
    -0.030722415_f32,
    1.1767137_f32,
    -0.38294777_f32,
    0.00022199101_f32,
    0.02213344_f32,
];
pub fn cr_atanpif16(x: f16) -> f16 {
    let mut v: f32 = 0.0_f32;
    v = f32::from(x);
    let mut u: u32 = 0_u32;
    u = f32::to_bits(v);
    let mut au: u32 = 0_u32;
    au = (u) & (2147483647_u32);
    if (au) >= (2139095040_u32) {
        if (au) == (2139095040_u32) {
            return (if (u) == (2139095040_u32) {
                0.5_f32
            } else {
                -0.5_f32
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
        if (au) == (1070743552_u32) {
            return ((s) * (0.3259277_f32)) as f16;
        }
        if (au) == (1119502336_u32) {
            return ((s) * (0.49658206_f32)) as f16;
        }
        if (au) == (1093443584_u32) {
            return ((s) * (0.47058102_f32)) as f16;
        }
        if (au) == (1106984960_u32) {
            return ((s) * (0.4898682_f32)) as f16;
        }
        t = (1.0_f32) / (t);
        v = t;
        au = f32::to_bits(v);
    }
    let p: &[f32];
    let mut y: f32 = 0.0_f32;
    let mut c1: f32 = 0.0_f32;
    let mut c2: f32 = 0.0_f32;
    let mut c3: f32 = 0.0_f32;
    let mut c5: f32 = 0.0_f32;
    let mut tt: f32 = 0.0_f32;
    tt = (t) * (t);
    if (au) < (1048576000_u32) {
        if ((reduce) == (0_i32)) && ((au) < (981467136_u32)) {
            if (au) == (973414400_u32) {
                return ((s) * (0.00016164756_f32)) as f16;
            }
            if (au) == (976322560_u32) {
                return ((s) * (0.00021553038_f32)) as f16;
            }
            return (((s) * (t)) * (f32::mul_add(-0.00010950473_f32, t, 0.31830993_f32))) as f16;
        }
        if (au) == (989118464_u32) {
            return ((s) * (0.0005943776_f32)) as f16;
        }
        if (au) == (1005027328_u32) {
            return ((s) * (0.0022487645_f32)) as f16;
        }
        if (au) == (999464960_u32) {
            return ((s) * (0.0014243127_f32)) as f16;
        }
        if (au) == (1042194432_u32) {
            return ((s) * (0.04891968_f32)) as f16;
        }
        if (au) == (1045110784_u32) {
            return ((s) * (0.062332157_f32)) as f16;
        }
        p = P0;
        c5 = f32::mul_add((p)[3_usize], tt, (p)[2_usize]);
        c1 = f32::mul_add((p)[1_usize], tt, (p)[0_usize]);
        c1 = f32::mul_add(c5, (tt) * (tt), c1);
        y = (t) * (c1);
    } else {
        if (au) <= (1056964608_u32) {
            p = P1;
        } else {
            if (au) <= (1061158912_u32) {
                p = P2;
            } else {
                p = P3;
                if (au) == (1065353216_u32) {
                    return ((s) * (0.25_f32)) as f16;
                }
                if (au) == (1064378368_u32) {
                    return ((s) * (0.24047835_f32)) as f16;
                }
            }
        }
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
    return ((y) * (0.31830987_f32)) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_atanpif16(x);
            let y2 = core_math::atanpif16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "atanpif16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
