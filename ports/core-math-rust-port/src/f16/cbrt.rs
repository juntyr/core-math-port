// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/77792c2c3933e950ae6b058e65018376402f0692/src/binary16/cbrt/cbrtf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_cbrtf16(x: f16) -> f16 {
    let tm: &[u16; 16] = &[
        0_u16, 255_u16, 255_u16, 255_u16, 51_u16, 28_u16, 50_u16, 255_u16, 255_u16, 255_u16,
        255_u16, 0_u16, 255_u16, 255_u16, 255_u16, 16_u16,
    ];
    let te: &[i32; 16] = &[
        0_i32, 0_i32, 0_i32, 0_i32, 1_i32, 2_i32, 0_i32, 0_i32, 0_i32, 0_i32, 0_i32, 1_i32, 0_i32,
        0_i32, 0_i32, 0_i32,
    ];
    let tf: &[u16; 16] = &[
        15360_u16, 0_u16, 0_u16, 0_u16, 15744_u16, 16128_u16, 15488_u16, 0_u16, 0_u16, 0_u16,
        0_u16, 15872_u16, 0_u16, 0_u16, 0_u16, 15616_u16,
    ];
    let mut t: f16 = 0_f16;
    t = x;
    let mut xf: f32 = 0_f32;
    xf = f32::from(x);
    if (u32::from((tm)[(((f32::to_bits(xf)) >> (19_u32)) % (16_u32)) as usize]))
        == (((f32::to_bits(xf)) >> (13_u32)) % (64_u32))
    {
        let mut expo: i32 = 0_i32;
        expo = u32::cast_signed(((f32::to_bits(xf)) & (2147483647_u32)) >> (23_u32));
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
    if ((i32::from(f16::to_bits(t))) & (1023_i32)) == (337_i32) {
        let mut expo: i32 = 0_i32;
        expo = ((i32::from(f16::to_bits(t))) & (32767_i32)) >> (10_i32);
        if (((expo) % (3_i32)) == (1_i32)) && ((expo) < (31_i32)) {
            t = f16::from_bits(
                (((((((expo) - (16_i32)) / (3_i32)) + (15_i32)) << (10_i32)) + (395_i32))
                    + (((i32::from(f16::to_bits(t))) >> (15_i32)) << (15_i32)))
                    as u16,
            );
            return ((f32::from(t))
                + ((0.000015258789_f32)
                    * ((((i32::from(f16::to_bits(t))) >> (15_i32)) as f32) - (0.5_f32))))
                as f16;
        }
    }
    (f32::cbrt(f32::from(x))) as f16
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
