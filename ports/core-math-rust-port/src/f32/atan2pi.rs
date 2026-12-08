// Correctly-rounded half revolution arctangent function of two binary32 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atan2pi/atan2pif.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn muldd(xh: f64, xl: f64, mut ch: f64, cl: f64, l: &mut f64) -> f64 {
    let mut ahlh: f64 = 0.0_f64;
    ahlh = (ch) * (xl);
    let mut alhh: f64 = 0.0_f64;
    alhh = (cl) * (xh);
    let mut ahhh: f64 = 0.0_f64;
    ahhh = (ch) * (xh);
    let mut ahhl: f64 = 0.0_f64;
    ahhl = f64::mul_add(ch, xh, -(ahhh));
    ahhl += (alhh) + (ahlh);
    ch = (ahhh) + (ahhl);
    *l = ((ahhh) - (ch)) + (ahhl);
    return ch;
}
fn polydd(xh: f64, xl: f64, n: i32, c: &[[f64; 2]], l: &mut f64) -> f64 {
    let mut i: i32 = 0_i32;
    i = (n) - (1_i32);
    let mut ch: f64 = 0.0_f64;
    ch = (&(c)[(i) as usize])[0_usize];
    let mut cl: f64 = 0.0_f64;
    cl = (&(c)[(i) as usize])[1_usize];
    while ({
        i -= 1;
        i
    }) >= (0_i32)
    {
        ch = muldd(xh, xl, ch, cl, &mut cl);
        let mut th: f64 = 0.0_f64;
        th = (ch) + ((&(c)[(i) as usize])[0_usize]);
        let mut tl: f64 = 0.0_f64;
        tl = (((&(c)[(i) as usize])[0_usize]) - (th)) + (ch);
        ch = th;
        cl += (tl) + ((&(c)[(i) as usize])[1_usize]);
    }
    *l = cl;
    return ch;
}
/// Correctly-rounded half revolution arctangent function of two binary32 values.
#[must_use]
pub fn cr_atan2pif(y: f32, x: f32) -> f32 {
    let cn: &[f64; 7] = &[
        0.3183098861837907_f64,
        0.7979546675063276_f64,
        0.7275079475448462_f64,
        0.29372174016793834_f64,
        0.05082040362397926_f64,
        0.0029915422604631704_f64,
        2.583487828867586e-5_f64,
    ];
    let cd: &[f64; 7] = &[
        1.0_f64,
        2.840181854668896_f64,
        3.03226090832491_f64,
        1.5083284691366383_f64,
        0.35061013533424623_f64,
        0.03311601651598859_f64,
        0.0008307046818566012_f64,
    ];
    let m: &[f64; 2] = &[0.0_f64, 1.0_f64];
    let off: &[f64; 8] = &[
        0.0_f64, 0.5_f64, 1.0_f64, 0.5_f64, -0.0_f64, -0.5_f64, -1.0_f64, -0.5_f64,
    ];
    let sgnf: &[f32; 2] = &[1.0_f32, -1.0_f32];
    let sgn: &[f64; 2] = &[1.0_f64, -1.0_f64];
    let mut tx: f32 = 0.0_f32;
    tx = x;
    let mut ty: f32 = 0.0_f32;
    ty = y;
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(tx);
    let mut uy: u32 = 0_u32;
    uy = f32::to_bits(ty);
    let mut ax: u32 = 0_u32;
    ax = (ux) & (2147483647_u32);
    let mut ay: u32 = 0_u32;
    ay = (uy) & (2147483647_u32);
    if crate::utils::unlikely(((ay) >= (2139095040_u32)) || ((ax) >= (2139095040_u32))) {
        if (ay) > (2139095040_u32) {
            return (x) + (y);
        }
        if (ax) > (2139095040_u32) {
            return (x) + (y);
        }
        let mut yinf: u32 = 0_u32;
        yinf = u32::from((ay) == (2139095040_u32));
        let mut xinf: u32 = 0_u32;
        xinf = u32::from((ax) == (2139095040_u32));
        if ((yinf) & (xinf)) != (0_u32) {
            if ((ux) >> (31_u32)) != (0_u32) {
                return (0.75_f32) * ((sgnf)[((uy) >> (31_u32)) as usize]);
            } else {
                return (0.25_f32) * ((sgnf)[((uy) >> (31_u32)) as usize]);
            }
        }
        if (xinf) != (0_u32) {
            if ((ux) >> (31_u32)) != (0_u32) {
                return (sgnf)[((uy) >> (31_u32)) as usize];
            } else {
                return (0.0_f32) * ((sgnf)[((uy) >> (31_u32)) as usize]);
            }
        }
        if (yinf) != (0_u32) {
            return (0.5_f32) * ((sgnf)[((uy) >> (31_u32)) as usize]);
        }
    }
    if crate::utils::unlikely((ay) == (0_u32)) {
        if crate::utils::unlikely(((ay) | (ax)) == (0_u32)) {
            let mut i: u32 = 0_u32;
            i = u32::wrapping_add(
                u32::wrapping_mul((uy) >> (31_u32), 4_u32),
                u32::wrapping_mul((ux) >> (31_u32), 2_u32),
            );
            return ((off)[(i) as usize]) as f32;
        }
        if ((ux) >> (31_u32)) == (0_u32) {
            return (0.0_f32) * ((sgnf)[((uy) >> (31_u32)) as usize]);
        }
    }
    if crate::utils::unlikely((ax) == (ay)) {
        let s: &[f32; 4] = &[0.25_f32, 0.75_f32, -0.25_f32, -0.75_f32];
        let mut i: u32 = 0_u32;
        i = u32::wrapping_add(u32::wrapping_mul((uy) >> (31_u32), 2_u32), (ux) >> (31_u32));
        return (s)[(i) as usize];
    }
    let mut gt: u32 = 0_u32;
    gt = u32::from((ay) > (ax));
    let mut i: u32 = 0_u32;
    i = u32::wrapping_add(
        u32::wrapping_add(
            u32::wrapping_mul((uy) >> (31_u32), 4_u32),
            u32::wrapping_mul((ux) >> (31_u32), 2_u32),
        ),
        gt,
    );
    let mut zx: f64 = 0.0_f64;
    zx = f64::from(x);
    let mut zy: f64 = 0.0_f64;
    zy = f64::from(y);
    let mut z: f64 = 0.0_f64;
    z = ((((m)[(gt) as usize]) * (zx)) + (((m)[(u32::wrapping_sub(1_u32, gt)) as usize]) * (zy)))
        / ((((m)[(gt) as usize]) * (zy)) + (((m)[(u32::wrapping_sub(1_u32, gt)) as usize]) * (zx)));
    let mut r: f64 = 0.0_f64;
    r = (cn)[0_usize];
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    z *= (sgn)[(gt) as usize];
    if crate::utils::likely((z2) > (5.551115123125783e-17_f64)) {
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        let mut z8: f64 = 0.0_f64;
        z8 = (z4) * (z4);
        let mut cn0: f64 = 0.0_f64;
        cn0 = (r) + ((z2) * ((cn)[1_usize]));
        let mut cn2: f64 = 0.0_f64;
        cn2 = ((cn)[2_usize]) + ((z2) * ((cn)[3_usize]));
        let mut cn4: f64 = 0.0_f64;
        cn4 = ((cn)[4_usize]) + ((z2) * ((cn)[5_usize]));
        let mut cn6: f64 = 0.0_f64;
        cn6 = (cn)[6_usize];
        cn0 += (z4) * (cn2);
        cn4 += (z4) * (cn6);
        cn0 += (z8) * (cn4);
        let mut cd0: f64 = 0.0_f64;
        cd0 = ((cd)[0_usize]) + ((z2) * ((cd)[1_usize]));
        let mut cd2: f64 = 0.0_f64;
        cd2 = ((cd)[2_usize]) + ((z2) * ((cd)[3_usize]));
        let mut cd4: f64 = 0.0_f64;
        cd4 = ((cd)[4_usize]) + ((z2) * ((cd)[5_usize]));
        let mut cd6: f64 = 0.0_f64;
        cd6 = (cd)[6_usize];
        cd0 += (z4) * (cd2);
        cd4 += (z4) * (cd6);
        cd0 += (z8) * (cd4);
        r = (cn0) / (cd0);
    }
    r = ((z) * (r)) + ((off)[(i) as usize]);
    let mut res: f64 = 0.0_f64;
    res = r;
    if crate::utils::unlikely(
        (((f64::to_bits(res)) << (1_u64)) > (7872292148643627008_u64))
            && (((u64::wrapping_add(f64::to_bits(res), 8_u64)) & (268435455_u64)) <= (16_u64)),
    ) {
        if (ax) == (ay) {
            let off2: &[f64; 4] = &[0.25_f64, 0.75_f64, -0.25_f64, -0.75_f64];
            r = (off2)[(u32::wrapping_add(
                u32::wrapping_mul((uy) >> (31_u32), 2_u32),
                (ux) >> (31_u32),
            )) as usize];
        } else {
            let mut zh: f64 = 0.0_f64;
            let mut zl: f64 = 0.0_f64;
            if (gt) == (0_u32) {
                zh = (zy) / (zx);
                zl = (f64::mul_add(zh, -(zx), zy)) / (zx);
            } else {
                zh = (zx) / (zy);
                zl = (f64::mul_add(zh, -(zy), zx)) / (zy);
            }
            let mut z2l: f64 = 0.0_f64;
            let mut z2h: f64 = 0.0_f64;
            z2h = muldd(zh, zl, zh, zl, &mut z2l);
            let c: &[[f64; 2]; 32] = &[
                [0.3183098861837907_f64, -1.9678676678365386e-17_f64],
                [-0.1061032953945969_f64, 6.559565574705387e-18_f64],
                [0.06366197723675814_f64, -1.1625142324443452e-18_f64],
                [-0.04547284088339867_f64, 1.6330933027767818e-19_f64],
                [0.035367765131532274_f64, -9.869723873189076e-19_f64],
                [-0.02893726238034349_f64, -9.662744851500827e-20_f64],
                [0.024485375860256887_f64, -1.149537084009613e-18_f64],
                [-0.02122065907814378_f64, 1.7059737274086658e-18_f64],
                [0.018724110938995286_f64, 8.81510938898954e-19_f64],
                [-0.016753151736008654_f64, -1.3202448604516062e-18_f64],
                [0.015157611897126696_f64, 6.75954372683546e-19_f64],
                [-0.01383954589266639_f64, 8.078526646412535e-19_f64],
                [0.012732297425997631_f64, 1.7919213416430043e-19_f64],
                [-0.011788699545460008_f64, 6.66037210651152e-19_f64],
                [0.010973559311688615_f64, 4.52760332181136e-19_f64],
                [-0.01025740427988246_f64, 5.715852605373118e-19_f64],
                [0.00960910459824051_f64, -3.6666946471079842e-19_f64],
                [-0.008986355259023526_f64, -3.20433976550847e-19_f64],
                [0.008327115997597955_f64, 8.618694896373386e-19_f64],
                [-0.007551468176501432_f64, -8.492307901900414e-20_f64],
                [0.006585343763712261_f64, 2.224514552737167e-19_f64],
                [-0.005405453291432151_f64, -3.141319316546961e-19_f64],
                [0.00407993240560434_f64, 1.6362318030205914e-19_f64],
                [-0.0027652579189205322_f64, 1.658177124739989e-19_f64],
                [0.0016436307978093597_f64, -5.343077563297589e-21_f64],
                [-0.0008361742639658701_f64, -1.949710672957039e-20_f64],
                [0.00035446593346812673_f64, -5.638324403413975e-21_f64],
                [-0.00012121521420485887_f64, 5.168177557928168e-21_f64],
                [3.201152607657205e-5_f64, -1.1919997370531597e-21_f64],
                [-6.110125403746142e-6_f64, 1.333824885359168e-22_f64],
                [7.485604805690301e-7_f64, -9.591512195984102e-24_f64],
                [-4.4129183432426896e-8_f64, 1.786021469414917e-24_f64],
            ];
            let mut pl: f64 = 0.0_f64;
            let mut ph: f64 = 0.0_f64;
            ph = polydd(z2h, z2l, 32_i32, c, &mut pl);
            zh *= (sgn)[(gt) as usize];
            zl *= (sgn)[(gt) as usize];
            ph = muldd(zh, zl, ph, pl, &mut pl);
            let mut sh: f64 = 0.0_f64;
            sh = (ph) + ((off)[(i) as usize]);
            let mut sl: f64 = 0.0_f64;
            sl = ((((off)[(i) as usize]) - (sh)) + (ph)) + (pl);
            let mut rf: f32 = 0.0_f32;
            rf = (sh) as f32;
            let mut th: f64 = 0.0_f64;
            th = f64::from(rf);
            let mut dh: f64 = 0.0_f64;
            dh = (sh) - (th);
            let mut tm: f64 = 0.0_f64;
            tm = (dh) + (sl);
            r = (th) + (tm);
            let mut d: f64 = 0.0_f64;
            d = (r) - (th);
            if ((f64::to_bits(d)) << (12_u64)) == (0_u64) {
                let mut ad: f64 = 0.0_f64;
                ad = f64::abs(d);
                let mut am: f64 = 0.0_f64;
                am = f64::abs(tm);
                if (ad) > (am) {
                    r -= (d) * (0.0009765625_f64);
                }
                if (ad) < (am) {
                    r += (d) * (0.0009765625_f64);
                }
            }
        }
    }
    let mut rf: f32 = 0.0_f32;
    rf = (r) as f32;
    return rf;
}
#[cfg(test)]
mod tests {
    #[test]
    fn sample() {
        let xs = crate::utils::samples_f32();
        crate::utils::check_binary_f32(
            itertools::Itertools::cartesian_product(xs.iter().copied(), xs.iter().copied()),
            super::cr_atan2pif,
            core_math::atan2pif,
            "atan2pi",
        );
    }

    #[test]
    fn worst_cases() {
        crate::utils::check_binary_f32(
            crate::utils::parse_worst_cases_binary_f32(include_str!(concat!(
                env!("CORE_MATH_SRC"),
                "/src/binary32/atan2pi/atan2pif.wc"
            ))),
            super::cr_atan2pif,
            core_math::atan2pif,
            "atan2pi",
        );
    }
}
