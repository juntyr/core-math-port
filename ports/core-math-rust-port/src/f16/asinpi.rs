// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinpi/asinpif16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const P0: &[f32; 4] = &[1.0_f32, 0.16666782_f32, 0.074875385_f32, 0.04830135_f32];
const P1: &[f32; 4] = &[1.0000001_f32, 0.1668241_f32, 0.07166894_f32, 0.0646708_f32];
pub fn cr_asinpif16(x: f16) -> f16 {
    let mut v: f32 = 0.0_f32;
    v = f32::from(x);
    let mut u: u32 = 0_u32;
    u = f32::to_bits(v);
    let mut au: u32 = 0_u32;
    au = (u) & (2147483647_u32);
    if (au) >= (1065353216_u32) {
        if (au) == (1065353216_u32) {
            return (if (u) == (1065353216_u32) {
                0.5_f32
            } else {
                -0.5_f32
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
    let mut c3: f32 = 0.0_f32;
    let mut c5: f32 = 0.0_f32;
    let mut y: f32 = 0.0_f32;
    let mut reduce: i32 = 0_i32;
    reduce = i32::from((au) >= (1056964608_u32));
    if (reduce) != (0_i32) {
        if (au) == (1058054144_u32) {
            return (if (au) == (u) {
                0.19110124_f32
            } else {
                -0.19110124_f32
            }) as f16;
        }
        if (au) == (1059094528_u32) {
            return (if (au) == (u) {
                0.21569826_f32
            } else {
                -0.21569826_f32
            }) as f16;
        }
        if (au) == (1060937728_u32) {
            return (if (au) == (u) {
                0.2636718_f32
            } else {
                -0.2636718_f32
            }) as f16;
        }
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
        if (au) <= (961085440_u32) {
            return (f32::mul_add(t, 0.31830987_f32, (2.9802322e-8_f32) * (t))) as f16;
        }
        if (au) == (1040195584_u32) {
            return (if (au) == (u) {
                0.039932255_f32
            } else {
                -0.039932255_f32
            }) as f16;
        }
        c5 = f32::mul_add((P0)[3_usize], tt, (P0)[2_usize]);
        c3 = f32::mul_add(c5, tt, (P0)[1_usize]);
        y = f32::mul_add(c3, (tt) * (t), t);
    } else {
        if (au) == (1052221440_u32) {
            return (if (au) == (u) {
                0.116760306_f32
            } else {
                -0.116760306_f32
            }) as f16;
        }
        if (au) == (1053081600_u32) {
            return (if (au) == (u) {
                0.12554936_f32
            } else {
                -0.12554936_f32
            }) as f16;
        }
        c5 = f32::mul_add((P1)[3_usize], tt, (P1)[2_usize]);
        c1 = f32::mul_add((P1)[1_usize], tt, (P1)[0_usize]);
        y = f32::mul_add(c5, (tt) * (tt), c1);
        y *= t;
    }
    if (reduce) != (0_i32) {
        y = (1.5707963_f32) - ((2.0_f32) * (y));
        if ((u) >> (31_u32)) != (0_u32) {
            y = -(y);
        }
    }
    return ((y) * (0.31830987_f32)) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_asinpif16(x);
            let y2 = core_math::asinpif16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "asinpif16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
