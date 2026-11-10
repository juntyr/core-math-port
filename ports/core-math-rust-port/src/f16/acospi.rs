// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/6329007335102e37aba29b5b2ccfbe7b28f7379c/src/binary16/acospi/acospif16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const P0: &[f32; 5] = &[
    1.5707963_f32,
    -0.9999639_f32,
    -0.0011211443_f32,
    -0.15466514_f32,
    -0.051801268_f32,
];
const P1: &[f32; 5] = &[
    1.56919_f32,
    -0.97868186_f32,
    -0.10864661_f32,
    0.09330497_f32,
    -0.27444467_f32,
];
const P2: &[f32; 5] = &[
    1.5702226_f32,
    -0.21013711_f32,
    0.0745583_f32,
    -0.024903178_f32,
    0.004472453_f32,
];
pub fn cr_acospif16(x: f16) -> f16 {
    let mut v: f32 = 0.0_f32;
    v = f32::from(x);
    let mut u: u32 = 0_u32;
    u = f32::to_bits(v);
    let mut au: u32 = 0_u32;
    au = (u) & (2147483647_u32);
    if (au) >= (1065353216_u32) {
        if (au) == (1065353216_u32) {
            return (if (u) == (1065353216_u32) {
                0.0_f32
            } else {
                1.0_f32
            }) as f16;
        }
        if (((au) >> (23_u32)) == (1023_u32)) && (((au) & (8388607_u32)) != (0_u32)) {
            return x;
        }
        return ((0.0_f32) / ::core::hint::black_box(0.0_f32)) as f16;
    }
    let mut t: f32 = 0.0_f32;
    t = v;
    let mut tt: f32 = 0.0_f32;
    tt = (t) * (t);
    let mut c1: f32 = 0.0_f32;
    let mut c3: f32 = 0.0_f32;
    let mut y: f32 = 0.0_f32;
    if ((u) >> (31_u32)) != (0_u32) {
        t = -(t);
    }
    if (au) < (1048576000_u32) {
        if (au) == (0_u32) {
            return 0.5_f16;
        }
        if (au) == (1012244480_u32) {
            return (if (au) == (u) {
                0.49584955_f32
            } else {
                0.50415045_f32
            }) as f16;
        }
        if (au) == (1032462336_u32) {
            return (if (au) == (u) {
                0.47851565_f32
            } else {
                0.5214843_f32
            }) as f16;
        }
        if (u) == (1025622016_u32) {
            return 0.4873_f16;
        }
        if (u) == (1035182080_u32) {
            return 0.4722_f16;
        }
        c1 = f32::mul_add((P0)[2_usize], t, (P0)[1_usize]);
        c3 = f32::mul_add((P0)[4_usize], t, (P0)[3_usize]);
        y = f32::mul_add(c3, tt, c1);
        y = f32::mul_add(y, t, (P0)[0_usize]);
        y *= 0.31830987_f32;
        if ((u) >> (31_u32)) != (0_u32) {
            y = (1.0_f32) - (y);
        }
    } else {
        if (au) < (1056964608_u32) {
            c1 = f32::mul_add((P1)[2_usize], t, (P1)[1_usize]);
            c3 = f32::mul_add((P1)[4_usize], t, (P1)[3_usize]);
            y = f32::mul_add(c3, tt, c1);
            y = f32::mul_add(y, t, (P1)[0_usize]);
            y *= 0.31830987_f32;
            if ((u) >> (31_u32)) != (0_u32) {
                y = (1.0_f32) - (y);
            }
        } else {
            if (au) == (1060937728_u32) {
                return (if (au) == (u) {
                    0.2363282_f32
                } else {
                    0.7636718_f32
                }) as f16;
            }
            c1 = f32::mul_add((P2)[2_usize], t, (P2)[1_usize]);
            c3 = f32::mul_add((P2)[4_usize], t, (P2)[3_usize]);
            y = f32::mul_add(c3, tt, c1);
            y = f32::mul_add(y, t, (P2)[0_usize]);
            y *= f32::sqrt((1.0_f32) - (t));
            y *= 0.31830987_f32;
            if ((u) >> (31_u32)) != (0_u32) {
                y = (1.0_f32) - (y);
            }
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
            let y1 = super::cr_acospif16(x);
            let y2 = core_math::acospif16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "acospif16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
