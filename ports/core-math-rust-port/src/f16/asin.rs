// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary16/asin/asinf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const P0: &[f32; 3] = &[1.0_f32, 0.1665927_f32, 0.07895797_f32];
const P1: &[f32; 4] = &[1.0_f32, 0.1668241_f32, 0.07166894_f32, 0.0646708_f32];
pub fn cr_asinf16(x: f16) -> f16 {
    let mut v: f32 = 0.0_f32;
    v = f32::from(x);
    let mut u: u32 = 0_u32;
    u = f32::to_bits(v);
    let mut au: u32 = 0_u32;
    au = (u) & (2147483647_u32);
    if (au) >= (1065353216_u32) {
        if (au) == (1065353216_u32) {
            return (if (u) == (1065353216_u32) {
                1.5707964_f32
            } else {
                -1.5707964_f32
            }) as f16;
        }
        if (((au) >> (23_u32)) == (1023_u32)) && (((au) & (8388607_u32)) != (0_u32)) {
            return (x) + (x);
        }
        return ((0.0_f32) / ::core::hint::black_box(0.0_f32)) as f16;
    }
    let mut t: f32 = 0.0_f32;
    t = v;
    let mut tt: f32 = 0.0_f32;
    let mut c1: f32 = 0.0_f32;
    let mut c5: f32 = 0.0_f32;
    let mut y: f32 = 0.0_f32;
    let mut reduce: i32 = 0_i32;
    reduce = i32::from((au) >= (1056964608_u32));
    if (reduce) != (0_i32) {
        if ((u) >> (31_u32)) != (0_u32) {
            t = -(t);
        }
        t = f32::sqrt(((1.0_f32) - (t)) * (0.5_f32));
        let mut w: f32 = 0.0_f32;
        w = t;
        au = (f32::to_bits(w)) & (2147483647_u32);
    }
    tt = (t) * (t);
    if (au) < (1048576000_u32) {
        if ((au) <= (1027112960_u32)) && ((reduce) == (0_i32)) {
            if (au) == (0_u32) {
                return x;
            }
            return (if (au) == (u) {
                (v) + (1.4901161e-8_f32)
            } else {
                (v) - (1.4901161e-8_f32)
            }) as f16;
        }
        if (au) == (1037238272_u32) {
            return (if (au) == (u) {
                0.10321049_f32
            } else {
                -0.10321049_f32
            }) as f16;
        }
        if (au) == (1030258688_u32) {
            return (if (au) == (u) {
                0.05679322_f32
            } else {
                -0.05679322_f32
            }) as f16;
        }
        if (au) == (1039794176_u32) {
            return (if (au) == (u) {
                0.122375526_f32
            } else {
                -0.122375526_f32
            }) as f16;
        }
        c1 = f32::mul_add((P0)[2_usize], tt, (P0)[1_usize]);
        y = f32::mul_add(c1, (tt) * (t), t);
    } else {
        if (au) == (1051869184_u32) {
            return (if (au) == (u) {
                0.3555911_f32
            } else {
                -0.3555911_f32
            }) as f16;
        }
        if (au) == (1054433280_u32) {
            return (if (au) == (u) {
                0.43847647_f32
            } else {
                -0.43847647_f32
            }) as f16;
        }
        if (au) == (1055956992_u32) {
            return (if (au) == (u) {
                0.48925757_f32
            } else {
                -0.48925757_f32
            }) as f16;
        }
        c5 = f32::mul_add((P1)[3_usize], tt, (P1)[2_usize]);
        c1 = f32::mul_add((P1)[1_usize], tt, (P1)[0_usize]);
        y = f32::mul_add(c5, (tt) * (tt), c1);
        y *= t;
    }
    if (reduce) != (0_i32) {
        y = (1.5707964_f32) - ((2.0_f32) * (y));
        if ((u) >> (31_u32)) != (0_u32) {
            y = -(y);
        }
    }
    return (y) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_asinf16(x);
            let y2 = core_math::asinf16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "asinf16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
