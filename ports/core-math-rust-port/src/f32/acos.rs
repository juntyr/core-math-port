// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/a44b8b08c3e3feae8b51a9684b50464f9f24fb15/src/binary32/acos/acosf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn as_special(x: f32) -> f32 {
    let mut pih: f32 = 0.0_f32;
    pih = 3.1415927_f32;
    let mut pil: f32 = 0.0_f32;
    pil = -5.9604645e-8_f32;
    let mut t: f32 = 0.0_f32;
    t = x;
    if (f32::to_bits(t)) == (1065353216_u32) {
        return 0.0_f32;
    }
    if (f32::to_bits(t)) == (3212836864_u32) {
        return (pih) + (pil);
    }
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if (ax) > (4278190080_u32) {
        return (x) + (x);
    }
    return (0.0_f32) / ::core::hint::black_box(0.0_f32);
}
fn poly12(z: f64, c: &[f64]) -> f64 {
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0.0_f64;
    z4 = (z2) * (z2);
    let mut c0: f64 = 0.0_f64;
    c0 = ((c)[0_usize]) + ((z) * ((c)[1_usize]));
    let mut c2: f64 = 0.0_f64;
    c2 = ((c)[2_usize]) + ((z) * ((c)[3_usize]));
    let mut c4: f64 = 0.0_f64;
    c4 = ((c)[4_usize]) + ((z) * ((c)[5_usize]));
    let mut c6: f64 = 0.0_f64;
    c6 = ((c)[6_usize]) + ((z) * ((c)[7_usize]));
    let mut c8: f64 = 0.0_f64;
    c8 = ((c)[8_usize]) + ((z) * ((c)[9_usize]));
    let mut c10: f64 = 0.0_f64;
    c10 = ((c)[10_usize]) + ((z) * ((c)[11_usize]));
    c0 += (c2) * (z2);
    c4 += (c6) * (z2);
    c8 += (z2) * (c10);
    c0 += (z4) * ((c4) + ((z4) * (c8)));
    return c0;
}
pub fn cr_acosf(x: f32) -> f32 {
    let mut pi2: f64 = 0.0_f64;
    pi2 = 1.5707963267948966_f64;
    let o: &[f64; 2] = &[0.0_f64, 3.141592653589793_f64];
    let mut xs: f64 = 0.0_f64;
    xs = f64::from(x);
    let mut r: f64 = 0.0_f64;
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if ::core::hint::unlikely((ax) >= (2130706432_u32)) {
        return as_special(x);
    }
    if ::core::hint::likely((ax) < (2126684636_u32)) {
        let b: &[f64; 16] = &[
            0.9999999997220561_f64,
            0.1666675305523315_f64,
            0.07491953938381704_f64,
            0.047534405138862854_f64,
            -0.024905344107261872_f64,
            0.6698889818036169_f64,
            -5.003757071019054_f64,
            27.02642690834356_f64,
            -103.66551324982036_f64,
            288.04495822181497_f64,
            -580.9121849063603_f64,
            842.6925540871983_f64,
            -857.2868238883075_f64,
            581.0567760763246_f64,
            -235.92908248702702_f64,
            43.51567221246845_f64,
        ];
        if ::core::hint::unlikely((ax) < (1073741824_u32)) {
            let mut pi2h: f32 = 0.0_f32;
            pi2h = 1.5707964_f32;
            let mut pi2l: f32 = 0.0_f32;
            pi2l = -4.371139e-8_f32;
            return (pi2h) + (pi2l);
        }
        let mut z: f64 = 0.0_f64;
        z = xs;
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        let mut z8: f64 = 0.0_f64;
        z8 = (z4) * (z4);
        let mut z16: f64 = 0.0_f64;
        z16 = (z8) * (z8);
        r = (z)
            * ((((((b)[0_usize]) + ((z2) * ((b)[1_usize])))
                + ((z4) * (((b)[2_usize]) + ((z2) * ((b)[3_usize])))))
                + ((z8)
                    * ((((b)[4_usize]) + ((z2) * ((b)[5_usize])))
                        + ((z4) * (((b)[6_usize]) + ((z2) * ((b)[7_usize])))))))
                + ((z16)
                    * (((((b)[8_usize]) + ((z2) * ((b)[9_usize])))
                        + ((z4) * (((b)[10_usize]) + ((z2) * ((b)[11_usize])))))
                        + ((z8)
                            * ((((b)[12_usize]) + ((z2) * ((b)[13_usize])))
                                + ((z4) * (((b)[14_usize]) + ((z2) * ((b)[15_usize])))))))));
        let mut ub: f32 = 0.0_f32;
        ub = ((1.5707963270725467_f64) - (r)) as f32;
        let mut lb: f32 = 0.0_f32;
        lb = ((1.5707963265172467_f64) - (r)) as f32;
        if (ub) == (lb) {
            return ub;
        }
    }
    if (ax) < (2113929216_u32) {
        let c: &[f64; 12] = &[
            0.1666666666666473_f64,
            0.07500000000425495_f64,
            0.044642856775806136_f64,
            0.030381960865898193_f64,
            0.022371723076598973_f64,
            0.01736016508415668_f64,
            0.01388117521087077_f64,
            0.012193412697105537_f64,
            0.0064317722535114155_f64,
            0.019772599269663224_f64,
            -0.016582844751635805_f64,
            0.03214361520381252_f64,
        ];
        if (f32::to_bits(t)) == (847807907_u32) {
            return 1.5707964_f32;
        }
        if (f32::to_bits(t)) == (964846114_u32) {
            return 1.5705477_f32;
        }
        let mut x2: f64 = 0.0_f64;
        x2 = (xs) * (xs);
        r = ((pi2) - (xs)) - (((xs) * (x2)) * (poly12(x2, c)));
    } else {
        let c: &[f64; 12] = &[
            1.4142135623730947_f64,
            0.11785113019794026_f64,
            0.026516504277464867_f64,
            0.007891817376506467_f64,
            0.0026853981502991025_f64,
            0.000988848836905083_f64,
            0.00038253952347123667_f64,
            0.00015842231966484147_f64,
            5.141249514992934e-5_f64,
            5.100236375743145e-5_f64,
            -1.66352623873716e-5_f64,
            2.1931983490736225e-5_f64,
        ];
        let mut bx: f64 = 0.0_f64;
        bx = f64::abs(xs);
        let mut z: f64 = 0.0_f64;
        z = (1.0_f64) - (bx);
        let mut s: f64 = 0.0_f64;
        s = f64::copysign(f64::sqrt(z), xs);
        r = ((o)[((f32::to_bits(t)) >> (31_u32)) as usize]) + ((s) * (poly12(z, c)));
    }
    return (r) as f32;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_acosf(x);
            let y2 = core_math::acosf(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "acosf({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
