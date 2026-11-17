// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/23d519cf41317e3a733d38f7c642fb961bd00da6/src/binary16/cbrt/cbrtf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const T1: &[f32; 64] = &[
    1.0_f32,
    1.0051814_f32,
    1.01031_f32,
    1.015387_f32,
    1.0204138_f32,
    1.0253915_f32,
    1.0303214_f32,
    1.0352044_f32,
    1.0400419_f32,
    1.0448349_f32,
    1.0495842_f32,
    1.0542909_f32,
    1.0589559_f32,
    1.0635803_f32,
    1.0681647_f32,
    1.0727102_f32,
    1.0772173_f32,
    1.0816872_f32,
    1.0861204_f32,
    1.0905176_f32,
    1.0948797_f32,
    1.0992074_f32,
    1.1035012_f32,
    1.1077619_f32,
    1.1119901_f32,
    1.1161863_f32,
    1.1203512_f32,
    1.1244854_f32,
    1.1285894_f32,
    1.1326637_f32,
    1.136709_f32,
    1.1407256_f32,
    1.1447142_f32,
    1.1486752_f32,
    1.1526091_f32,
    1.1565162_f32,
    1.1603972_f32,
    1.1642524_f32,
    1.1680822_f32,
    1.171887_f32,
    1.1756673_f32,
    1.1794235_f32,
    1.1831559_f32,
    1.1868649_f32,
    1.1905508_f32,
    1.194214_f32,
    1.197855_f32,
    1.2014738_f32,
    1.2050711_f32,
    1.208647_f32,
    1.212202_f32,
    1.215736_f32,
    1.2192497_f32,
    1.2227433_f32,
    1.226217_f32,
    1.2296712_f32,
    1.233106_f32,
    1.2365218_f32,
    1.239919_f32,
    1.2432975_f32,
    1.2466577_f32,
    1.25_f32,
    1.2533245_f32,
    1.2566314_f32,
];
pub fn cr_cbrtf16(x: f16) -> f16 {
    let mut t: f16 = 0.0_f16;
    t = x;
    let mut xf: f32 = 0.0_f32;
    xf = f32::from(x);
    let mut e: i32 = 0_i32;
    e = u32::cast_signed((f32::to_bits(xf)) >> (23_u32));
    if ((e) == (255_i32)) || ((e) == (511_i32)) {
        return (x) + (x);
    }
    if (xf) == (0.0_f32) {
        return x;
    }
    let tm: &[u16; 16] = &[
        0_u16, 255_u16, 255_u16, 255_u16, 51_u16, 28_u16, 50_u16, 255_u16, 255_u16, 255_u16,
        255_u16, 0_u16, 255_u16, 255_u16, 255_u16, 16_u16,
    ];
    if (u32::from((tm)[(((f32::to_bits(xf)) >> (19_u32)) % (16_u32)) as usize]))
        == (((f32::to_bits(xf)) >> (13_u32)) % (64_u32))
    {
        let mut expo: i32 = 0_i32;
        expo = u32::cast_signed(((f32::to_bits(xf)) & (2147483647_u32)) >> (23_u32));
        let te: &[i32; 16] = &[
            0_i32, 0_i32, 0_i32, 0_i32, 1_i32, 2_i32, 0_i32, 0_i32, 0_i32, 0_i32, 0_i32, 1_i32,
            0_i32, 0_i32, 0_i32, 0_i32,
        ];
        let tf: &[u16; 16] = &[
            15360_u16, 0_u16, 0_u16, 0_u16, 15744_u16, 16128_u16, 15488_u16, 0_u16, 0_u16, 0_u16,
            0_u16, 15872_u16, 0_u16, 0_u16, 0_u16, 15616_u16,
        ];
        if ((te)[(((f32::to_bits(xf)) >> (19_u32)) % (16_u32)) as usize])
            == (((expo) + (2_i32)) % (3_i32))
        {
            t = f16::from_bits(
                (u32::wrapping_add(
                    u32::wrapping_add(
                        i32::cast_unsigned((i32::from(f16::to_bits(t))) & (32768_i32)),
                        (i32::cast_unsigned(
                            (((expo) - (127_i32))
                                - ((te)[(((f32::to_bits(xf)) >> (i32::cast_unsigned(19_i32)))
                                    % (i32::cast_unsigned(16_i32)))
                                    as usize]))
                                / (3_i32),
                        )) << (i32::cast_unsigned(10_i32)),
                    ),
                    u32::from(
                        (tf)[(((f32::to_bits(xf)) >> (i32::cast_unsigned(19_i32)))
                            % (i32::cast_unsigned(16_i32))) as usize],
                    ),
                )) as u16,
            );
            return t;
        }
    }
    let S: &[f32; 2] = &[1.0_f32, -1.0_f32];
    let mut sgn: f32 = 0.0_f32;
    sgn = (S)[((f32::to_bits(xf)) >> (31_u32)) as usize];
    xf = f32::from_bits((f32::to_bits(xf)) & (2147483647_u32));
    e = ((e) & (255_i32)) + (2_i32);
    let T0: &[f64; 3] = &[1.0_f64, 1.2599210739135742_f64, 1.5874011516571045_f64];
    let mut k: u32 = 0_u32;
    k = i32::cast_unsigned(((e) / (3_i32)) - (43_i32));
    sgn = f32::from_bits(u32::wrapping_add(
        f32::to_bits(sgn),
        (k) << (i32::cast_unsigned(23_i32)),
    ));
    let mut i: i32 = 0_i32;
    i = (e) % (3_i32);
    let mut j: i32 = 0_i32;
    j = u32::cast_signed(((f32::to_bits(xf)) >> (17_u32)) & (63_u32));
    let mut x1: f32 = 0.0_f32;
    x1 = f32::from_bits((1065353216_u32) | ((f32::to_bits(xf)) & (16646144_u32)));
    xf = f32::from_bits((1065353216_u32) | ((f32::to_bits(xf)) & (131071_u32)));
    let mut x2: f32 = 0.0_f32;
    x2 = (xf) - (1.0_f32);
    let mut r: f64 = 0.0_f64;
    r = f64::from((x2) / (x1));
    r = (1.0_f64) + ((r) * ((0.3333268463611603_f64) - ((0.1097768023610115_f64) * (r))));
    return ((((f64::from(sgn)) * ((T0)[(i) as usize])) * (f64::from((T1)[(j) as usize]))) * (r))
        as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u16::MAX {
            let x = f16::from_bits(b);
            let y1 = super::cr_cbrtf16(x);
            let y2 = core_math::cbrtf16(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "cbrtf16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
