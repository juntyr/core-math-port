// Correctly-rounded arctangent function of two binary32 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/f83ac5e3483a8fcb82a051f0efdf7f1f408dd617/src/binary32/atan2/atan2f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn fasttwosum(x: f64, y: f64, e: &mut f64) -> f64 {
    let mut s: f64 = 0.0_f64;
    s = (x) + (y);
    let mut z: f64 = 0.0_f64;
    z = (s) - (x);
    *e = (y) - (z);
    return s;
}
fn fastsum(xh: f64, xl: f64, yh: f64, yl: f64, e: &mut f64) -> f64 {
    let mut sl: f64 = 0.0_f64;
    let mut sh: f64 = 0.0_f64;
    sh = fasttwosum(xh, yh, &mut sl);
    *e = ((xl) + (yl)) + (sl);
    return sh;
}
fn muldd(xh: f64, xl: f64, ch: f64, cl: f64, l: &mut f64) -> f64 {
    let mut ahhh: f64 = 0.0_f64;
    ahhh = (ch) * (xh);
    *l = (((ch) * (xl)) + ((cl) * (xh))) + (f64::mul_add(ch, xh, -(ahhh)));
    return ahhh;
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
        ch = fastsum(
            (&(c)[(i) as usize])[0_usize],
            (&(c)[(i) as usize])[1_usize],
            ch,
            cl,
            &mut cl,
        );
    }
    *l = cl;
    return ch;
}
fn cr_atan2f_tiny(y: f32, x: f32) -> f32 {
    let mut dy: f64 = 0.0_f64;
    dy = f64::from(y);
    let mut dx: f64 = 0.0_f64;
    dx = f64::from(x);
    let mut z: f64 = 0.0_f64;
    z = (dy) / (dx);
    let mut e: f64 = 0.0_f64;
    e = f64::mul_add(-(z), f64::from(x), f64::from(y));
    let mut c: f64 = 0.0_f64;
    c = -0.3333333333333333_f64;
    let mut zz: f64 = 0.0_f64;
    zz = (z) * (z);
    let mut cz: f64 = 0.0_f64;
    cz = (c) * (z);
    e = ((e) / (dx)) + ((cz) * (zz));
    let mut t: f64 = 0.0_f64;
    t = z;
    if ((f64::to_bits(t)) & (268435455_u64)) == (0_u64) {
        if ((z) * (e)) > (0.0_f64) {
            t = f64::from_bits(u64::wrapping_add(f64::to_bits(t), 1_u64));
        } else {
            t = f64::from_bits(u64::wrapping_sub(f64::to_bits(t), 1_u64));
        }
    }
    let mut res: f32 = 0.0_f32;
    res = (t) as f32;
    return res;
}
/// Correctly-rounded arctangent function of two binary32 values.
#[must_use]
pub fn cr_atan2f(y: f32, x: f32) -> f32 {
    let cn: &[f64; 7] = &[
        1.0_f64,
        2.506848521335565_f64,
        2.2855336234350774_f64,
        0.9227540611112051_f64,
        0.15965700667756133_f64,
        0.0093982071883745_f64,
        8.116266383809054e-5_f64,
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
        0.0_f64,
        1.5707963267948966_f64,
        3.141592653589793_f64,
        1.5707963267948966_f64,
        -0.0_f64,
        -1.5707963267948966_f64,
        -3.141592653589793_f64,
        -1.5707963267948966_f64,
    ];
    let offl: &[f64; 8] = &[
        0.0_f64,
        6.123233995736766e-17_f64,
        1.2246467991473532e-16_f64,
        6.123233995736766e-17_f64,
        -0.0_f64,
        -6.123233995736766e-17_f64,
        -1.2246467991473532e-16_f64,
        -6.123233995736766e-17_f64,
    ];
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
                return ((2.356194490192345_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f32;
            } else {
                return ((0.7853981633974483_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f32;
            }
        }
        if (xinf) != (0_u32) {
            if ((ux) >> (31_u32)) != (0_u32) {
                return ((3.141592653589793_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f32;
            } else {
                return ((0.0_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f32;
            }
        }
        if (yinf) != (0_u32) {
            return ((1.5707963267948966_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f32;
        }
    }
    if crate::utils::unlikely((ay) == (0_u32)) {
        if crate::utils::unlikely((ax) == (0_u32)) {
            let mut i: u32 = 0_u32;
            i = u32::wrapping_add(
                u32::wrapping_mul((uy) >> (31_u32), 4_u32),
                u32::wrapping_mul((ux) >> (31_u32), 2_u32),
            );
            if ((ux) >> (31_u32)) != (0_u32) {
                return (((off)[(i) as usize]) + ((offl)[(i) as usize])) as f32;
            } else {
                return ((off)[(i) as usize]) as f32;
            }
        }
        if ((ux) >> (31_u32)) == (0_u32) {
            return ((0.0_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f32;
        }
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
    let mut d: i32 = 0_i32;
    d = (u32::cast_signed(ax)) - (u32::cast_signed(ay));
    if crate::utils::likely(((d) < (226492416_i32)) && ((d) > (-226492416_i32))) {
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        let mut z8: f64 = 0.0_f64;
        z8 = (z4) * (z4);
        let mut cn0: f64 = 0.0_f64;
        cn0 = ((cn)[0_usize]) + ((z2) * ((cn)[1_usize]));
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
    } else {
        r = 1.0_f64;
    }
    z *= (sgn)[(gt) as usize];
    r = ((z) * (r)) + ((off)[(i) as usize]);
    let mut res: f64 = 0.0_f64;
    res = r;
    if crate::utils::unlikely(
        ((u64::wrapping_add(f64::to_bits(res), 8_u64)) & (268435455_u64)) <= (16_u64),
    ) {
        if ((ay) < (ax)) && (((u32::wrapping_sub(ax, ay)) >> (23_u32)) >= (25_u32)) {
            return cr_atan2f_tiny(y, x);
        }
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
        let c: &[[f64; 2]; 40] = &[
            [1.0_f64, -6.034105113719654e-33_f64],
            [-0.3333333333333333_f64, -1.8503717077066238e-17_f64],
            [0.2_f64, -1.1102230256966699e-17_f64],
            [-0.14285714285714285_f64, -7.930162134830633e-18_f64],
            [0.1111111111111111_f64, 6.1676357935771626e-18_f64],
            [-0.09090909090909091_f64, 2.5426360925238994e-18_f64],
            [0.07692307692307693_f64, -5.216116260152732e-18_f64],
            [-0.06666666666666664_f64, 4.56205480513682e-18_f64],
            [0.058823529411763824_f64, 2.90158017430828e-18_f64],
            [-0.05263157894735034_f64, -2.515669733109093e-18_f64],
            [0.04761904761875132_f64, -3.2786459871661074e-18_f64],
            [-0.0434782608656151_f64, -3.3951136899150602e-18_f64],
            [0.039999999956475886_f64, -1.262645125488602e-19_f64],
            [-0.03703703663538395_f64, 1.5469136887193305e-18_f64],
            [0.034482755481925906_f64, 2.812183241422658e-18_f64],
            [-0.03225804355224317_f64, -9.98166885927735e-19_f64],
            [0.030302909690048875_f64, -1.322111133135553e-19_f64],
            [-0.028570826805415214_f64, -1.6374575570609296e-18_f64],
            [0.02702440845884492_f64, 1.2528338898997392e-18_f64],
            [-0.02563103813441657_f64, 1.3347580130427276e-18_f64],
            [0.02435670966750016_f64, 8.028578337621395e-19_f64],
            [-0.02315631359312585_f64, -6.774007900908042e-19_f64],
            [0.021960417734285635_f64, 4.369420730175486e-19_f64],
            [-0.02066372948753367_f64, -1.599688981356234e-18_f64],
            [0.01912761634951928_f64, 1.3408108738621395e-18_f64],
            [-0.017211481720974232_f64, -7.658066883545631e-19_f64],
            [0.014835857423477596_f64, 6.115549692174211e-20_f64],
            [-0.012052934394111673_f64, 1.0126931117519799e-19_f64],
            [0.009076576244808383_f64, 5.89946975978571e-19_f64],
            [-0.006232756105050901_f64, 2.6629260927335934e-19_f64],
            [0.0038407035643938823_f64, -9.065570834328326e-20_f64],
            [-0.002089999922772731_f64, 4.969114300998653e-20_f64],
            [0.0009875331386838958_f64, -1.927907395045121e-21_f64],
            [-0.00039754961813911674_f64, 4.1635057550085634e-22_f64],
            [0.0001332722208907158_f64, -1.2579347687804957e-20_f64],
            [-3.6117280107055734e-5_f64, 4.651957202860685e-22_f64],
            [7.588987332169887e-6_f64, -2.613447837563105e-22_f64],
            [-1.1584880164363746e-6_f64, 5.1661868830718057e-23_f64],
            [1.1418043936102905e-7_f64, -2.4811320361098673e-24_f64],
            [-5.449391793783651e-9_f64, 6.492957501809486e-26_f64],
        ];
        let mut pl: f64 = 0.0_f64;
        let mut ph: f64 = 0.0_f64;
        ph = polydd(z2h, z2l, 40_i32, c, &mut pl);
        zh *= (sgn)[(gt) as usize];
        zl *= (sgn)[(gt) as usize];
        ph = muldd(zh, zl, ph, pl, &mut pl);
        let mut sh: f64 = 0.0_f64;
        sh = (ph) + ((off)[(i) as usize]);
        let mut sl: f64 = 0.0_f64;
        sl = (((((off)[(i) as usize]) - (sh)) + (ph)) + (pl)) + ((offl)[(i) as usize]);
        sh = fasttwosum(sh, sl, &mut sl);
        let mut th: f64 = 0.0_f64;
        th = sh;
        if ((sh) + ((sh) * (8.673617379884035e-19_f64)))
            == ((sh) - ((sh) * (8.673617379884035e-19_f64)))
        {
            if ((sh) * (sl)) < (0.0_f64) {
                th = f64::from_bits(u64::wrapping_sub(
                    f64::to_bits(th),
                    u64::from(((f64::to_bits(th)) & (268435455_u64)) == (0_u64)),
                ));
            }
            if ((sh) * (sl)) > (0.0_f64) {
                th = f64::from_bits((f64::to_bits(th)) | (1_u64));
            }
        }
        r = th;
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
            super::cr_atan2f,
            core_math::atan2f,
            "atan2",
        );
    }

    #[test]
    fn worst_cases() {
        crate::utils::check_binary_f32(
            crate::utils::parse_worst_cases_binary_f32(include_str!(concat!(
                env!("CORE_MATH_SRC"),
                "/src/binary32/atan2/atan2f.wc"
            ))),
            super::cr_atan2f,
            core_math::atan2f,
            "atan2",
        );
    }
}
