// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan2/atan2f16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn muldd(xh: f64, xl: f64, mut ch: f64, cl: f64, l: &mut f64) -> f64 {
    let mut ahlh: f64 = 0_f64;
    ahlh = (ch) * (xl);
    let mut alhh: f64 = 0_f64;
    alhh = (cl) * (xh);
    let mut ahhh: f64 = 0_f64;
    ahhh = (ch) * (xh);
    let mut ahhl: f64 = 0_f64;
    ahhl = f64::mul_add(ch, xh, -(ahhh));
    ahhl += (alhh) + (ahlh);
    ch = (ahhh) + (ahhl);
    *l = ((ahhh) - (ch)) + (ahhl);
    ch
}
fn polydd(xh: f64, xl: f64, n: i32, c: &[[f64; 2]], l: &mut f64) -> f64 {
    let mut i: i32 = 0_i32;
    i = (n) - (1_i32);
    let mut ch: f64 = 0_f64;
    ch = (&(c)[(i) as usize])[0_usize];
    let mut cl: f64 = 0_f64;
    cl = (&(c)[(i) as usize])[1_usize];
    while ({
        i -= 1;
        i
    }) >= (0_i32)
    {
        ch = muldd(xh, xl, ch, cl, &mut cl);
        let mut th: f64 = 0_f64;
        th = (ch) + ((&(c)[(i) as usize])[0_usize]);
        let mut tl: f64 = 0_f64;
        tl = (((&(c)[(i) as usize])[0_usize]) - (th)) + (ch);
        ch = th;
        cl += (tl) + ((&(c)[(i) as usize])[1_usize]);
    }
    *l = cl;
    ch
}
pub fn cr_atan2f_tiny(y: f32, x: f32) -> f16 {
    let mut dy: f64 = 0_f64;
    dy = f64::from(y);
    let mut dx: f64 = 0_f64;
    dx = f64::from(x);
    let mut z: f64 = 0_f64;
    z = (dy) / (dx);
    let mut e: f64 = 0_f64;
    e = f64::mul_add(-(z), f64::from(x), f64::from(y));
    let mut c: f64 = 0_f64;
    c = -0.3333333333333333_f64;
    let mut zz: f64 = 0_f64;
    zz = (z) * (z);
    let mut cz: f64 = 0_f64;
    cz = (c) * (z);
    e = ((e) / (f64::from(x))) + ((cz) * (zz));
    let mut t: f64 = 0_f64;
    t = z;
    if ((f64::to_bits(t)) & (268435455_u64)) == (0_u64) {
        if ((z) * (e)) > (0_f64) {
            t = f64::from_bits(u64::wrapping_add(f64::to_bits(t), (1_i32) as u64));
        } else {
            t = f64::from_bits(u64::wrapping_sub(f64::to_bits(t), (1_i32) as u64));
        }
    }
    let mut res: f16 = 0_f16;
    res = (t) as f16;
    res
}
pub fn cr_atan2f16(yf16: f16, xf16: f16) -> f16 {
    let mut y: f32 = 0_f32;
    y = f32::from(yf16);
    let mut x: f32 = 0_f32;
    x = f32::from(xf16);
    let cn: &[f64; 7] = &[
        1_f64,
        2.506848521335565_f64,
        2.2855336234350774_f64,
        0.9227540611112051_f64,
        0.15965700667756133_f64,
        0.0093982071883745_f64,
        0.00008116266383809054_f64,
    ];
    let cd: &[f64; 7] = &[
        1_f64,
        2.840181854668896_f64,
        3.03226090832491_f64,
        1.5083284691366383_f64,
        0.35061013533424623_f64,
        0.03311601651598859_f64,
        0.0008307046818566012_f64,
    ];
    let m: &[f64; 2] = &[0_f64, 1_f64];
    let off: &[f64; 8] = &[
        0_f64,
        1.5707963267948966_f64,
        3.141592653589793_f64,
        1.5707963267948966_f64,
        -0_f64,
        -1.5707963267948966_f64,
        -3.141592653589793_f64,
        -1.5707963267948966_f64,
    ];
    let offl: &[f64; 8] = &[
        0_f64,
        0.00000000000000006123233995736766_f64,
        0.00000000000000012246467991473532_f64,
        0.00000000000000006123233995736766_f64,
        -0_f64,
        -0.00000000000000006123233995736766_f64,
        -0.00000000000000012246467991473532_f64,
        -0.00000000000000006123233995736766_f64,
    ];
    let sgn: &[f64; 2] = &[1_f64, -1_f64];
    let mut tx: f32 = 0_f32;
    tx = x;
    let mut ty: f32 = 0_f32;
    ty = y;
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(tx);
    let mut uy: u32 = 0_u32;
    uy = f32::to_bits(ty);
    let mut ax: u32 = 0_u32;
    ax = (ux) & (2147483647_u32);
    let mut ay: u32 = 0_u32;
    ay = (uy) & (2147483647_u32);
    if ::core::hint::unlikely(((ay) >= (2139095040_u32)) || ((ax) >= (2139095040_u32))) {
        if (ay) > (2139095040_u32) {
            return ((x) + (y)) as f16;
        }
        if (ax) > (2139095040_u32) {
            return ((x) + (y)) as f16;
        }
        let mut yinf: u32 = 0_u32;
        yinf = u32::from((ay) == (2139095040_u32));
        let mut xinf: u32 = 0_u32;
        xinf = u32::from((ax) == (2139095040_u32));
        if ((yinf) & (xinf)) != (0_u32) {
            if ((ux) >> (31_u32)) != (0_u32) {
                return ((2.356194490192345_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f16;
            } else {
                return ((0.7853981633974483_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f16;
            }
        }
        if (xinf) != (0_u32) {
            if ((ux) >> (31_u32)) != (0_u32) {
                return ((3.141592653589793_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f16;
            } else {
                return ((0_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f16;
            }
        }
        if (yinf) != (0_u32) {
            return ((1.5707963267948966_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f16;
        }
    }
    if ::core::hint::unlikely((ay) == (0_u32)) {
        if ::core::hint::unlikely((ax) == (0_u32)) {
            let mut i: u32 = 0_u32;
            i = u32::wrapping_add(((uy) >> (31_u32)) * (4_u32), ((ux) >> (31_u32)) * (2_u32));
            if ((ux) >> (31_u32)) != (0_u32) {
                return (((off)[(i) as usize]) + ((offl)[(i) as usize])) as f16;
            } else {
                return ((off)[(i) as usize]) as f16;
            }
        }
        if ((ux) >> (31_u32)) == (0_u32) {
            return ((0_f64) * ((sgn)[((uy) >> (31_u32)) as usize])) as f16;
        }
    }
    let mut gt: u32 = 0_u32;
    gt = u32::from((ay) > (ax));
    let mut i: u32 = 0_u32;
    i = u32::wrapping_add(
        u32::wrapping_add(((uy) >> (31_u32)) * (4_u32), ((ux) >> (31_u32)) * (2_u32)),
        gt,
    );
    let mut zx: f64 = 0_f64;
    zx = f64::from(x);
    let mut zy: f64 = 0_f64;
    zy = f64::from(y);
    let mut z: f64 = 0_f64;
    z = ((((m)[(gt) as usize]) * (zx)) + (((m)[(u32::wrapping_sub(1_u32, gt)) as usize]) * (zy)))
        / ((((m)[(gt) as usize]) * (zy)) + (((m)[(u32::wrapping_sub(1_u32, gt)) as usize]) * (zx)));
    let mut r: f64 = 0_f64;
    let mut d: i32 = 0_i32;
    d = (u32::cast_signed(ax)) - (u32::cast_signed(ay));
    if ::core::hint::likely(((d) < (226492416_i32)) && ((d) > (-226492416_i32))) {
        let mut z2: f64 = 0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0_f64;
        z4 = (z2) * (z2);
        let mut z8: f64 = 0_f64;
        z8 = (z4) * (z4);
        let mut cn0: f64 = 0_f64;
        cn0 = ((cn)[0_usize]) + ((z2) * ((cn)[1_usize]));
        let mut cn2: f64 = 0_f64;
        cn2 = ((cn)[2_usize]) + ((z2) * ((cn)[3_usize]));
        let mut cn4: f64 = 0_f64;
        cn4 = ((cn)[4_usize]) + ((z2) * ((cn)[5_usize]));
        let mut cn6: f64 = 0_f64;
        cn6 = (cn)[6_usize];
        cn0 += (z4) * (cn2);
        cn4 += (z4) * (cn6);
        cn0 += (z8) * (cn4);
        let mut cd0: f64 = 0_f64;
        cd0 = ((cd)[0_usize]) + ((z2) * ((cd)[1_usize]));
        let mut cd2: f64 = 0_f64;
        cd2 = ((cd)[2_usize]) + ((z2) * ((cd)[3_usize]));
        let mut cd4: f64 = 0_f64;
        cd4 = ((cd)[4_usize]) + ((z2) * ((cd)[5_usize]));
        let mut cd6: f64 = 0_f64;
        cd6 = (cd)[6_usize];
        cd0 += (z4) * (cd2);
        cd4 += (z4) * (cd6);
        cd0 += (z8) * (cd4);
        r = (cn0) / (cd0);
    } else {
        r = 1_f64;
    }
    z *= (sgn)[(gt) as usize];
    r = ((z) * (r)) + ((off)[(i) as usize]);
    let mut res: f64 = 0_f64;
    res = r;
    if ::core::hint::unlikely(
        ((u64::wrapping_add(f64::to_bits(res), 8_u64)) & (268435455_u64)) <= (16_u64),
    ) {
        if ((ay) < (ax)) && (((u32::wrapping_sub(ax, ay)) >> (23_u32)) >= (25_u32)) {
            return cr_atan2f_tiny(y, x);
        }
        let mut zh: f64 = 0_f64;
        let mut zl: f64 = 0_f64;
        if (gt) == (0_u32) {
            zh = (zy) / (zx);
            zl = (f64::mul_add(zh, -(zx), zy)) / (zx);
        } else {
            zh = (zx) / (zy);
            zl = (f64::mul_add(zh, -(zy), zx)) / (zy);
        }
        let mut z2l: f64 = 0_f64;
        let mut z2h: f64 = 0_f64;
        z2h = muldd(zh, zl, zh, zl, &mut z2l);
        let c: &[[f64; 2]; 32] = &[
            [1_f64, -0.000000000000000000000000009999371390980276_f64],
            [
                -0.3333333333333333_f64,
                -0.000000000000000018503696081891694_f64,
            ],
            [0.2_f64, -0.000000000000000011109570448589454_f64],
            [
                -0.14285714285714285_f64,
                -0.000000000000000006906377603268134_f64,
            ],
            [
                0.11111111111111104_f64,
                -0.000000000000000000604986207547041_f64,
            ],
            [
                -0.0909090909090874_f64,
                -0.000000000000000004813186107306423_f64,
            ],
            [
                0.07692307692296789_f64,
                0.0000000000000000060635784048294865_f64,
            ],
            [
                -0.06666666666423005_f64,
                0.0000000000000000005357368392422845_f64,
            ],
            [
                0.05882352937094788_f64,
                -0.0000000000000000030234229312063074_f64,
            ],
            [
                -0.052631578418319884_f64,
                0.0000000000000000007121906314230013_f64,
            ],
            [
                0.047619042181978474_f64,
                0.0000000000000000032606056478649954_f64,
            ],
            [
                -0.04347821570541953_f64,
                0.0000000000000000021474249882470664_f64,
            ],
            [
                0.039999692056834395_f64,
                -0.0000000000000000014496021955960109_f64,
            ],
            [
                -0.037035291887394496_f64,
                0.0000000000000000008394614713005368_f64,
            ],
            [
                0.03447445331733282_f64,
                0.000000000000000000357321674047701_f64,
            ],
            [
                -0.03222458593057924_f64,
                -0.000000000000000000605919930630252_f64,
            ],
            [
                0.030187892413408284_f64,
                0.0000000000000000008550359777848272_f64,
            ],
            [
                -0.028231467664296316_f64,
                0.0000000000000000008645756239029875_f64,
            ],
            [
                0.026160406443643782_f64,
                -0.0000000000000000011013132206776929_f64,
            ],
            [
                -0.02372363694711401_f64,
                0.000000000000000000582053126354201_f64,
            ],
            [
                0.0206884675894418_f64,
                0.000000000000000000878953163493978_f64,
            ],
            [
                -0.016981732349686016_f64,
                0.000000000000000000951948710384928_f64,
            ],
            [
                0.012817485672589527_f64,
                -0.0000000000000000007742239346647683_f64,
            ],
            [
                -0.008687313963361743_f64,
                -0.000000000000000000563071564570556_f64,
            ],
            [
                0.005163618439611815_f64,
                0.00000000000000000032806307955849715_f64,
            ],
            [
                -0.00262691892479603_f64,
                -0.0000000000000000001373777510443008_f64,
            ],
            [
                0.0011135875725313154_f64,
                -0.00000000000000000006618746076431752_f64,
            ],
            [
                -0.0003808088264492978_f64,
                0.000000000000000000015620808802045265_f64,
            ],
            [
                0.00010056717515235685_f64,
                -0.000000000000000000005194627331100907_f64,
            ],
            [
                -0.00001919552508092125_f64,
                0.0000000000000000000008202890655529531_f64,
            ],
            [
                0.00000235167210652331_f64,
                -0.00000000000000000000013883775330103416_f64,
            ],
            [
                -0.00000013863591848022874_f64,
                -0.000000000000000000000010947593470915086_f64,
            ],
        ];
        let mut pl: f64 = 0_f64;
        let mut ph: f64 = 0_f64;
        ph = polydd(z2h, z2l, 32_i32, c, &mut pl);
        zh *= (sgn)[(gt) as usize];
        zl *= (sgn)[(gt) as usize];
        ph = muldd(zh, zl, ph, pl, &mut pl);
        let mut sh: f64 = 0_f64;
        sh = (ph) + ((off)[(i) as usize]);
        let mut sl: f64 = 0_f64;
        sl = (((((off)[(i) as usize]) - (sh)) + (ph)) + (pl)) + ((offl)[(i) as usize]);
        let mut rf: f32 = 0_f32;
        rf = (sh) as f32;
        let mut th: f64 = 0_f64;
        th = f64::from(rf);
        let mut dh: f64 = 0_f64;
        dh = (sh) - (th);
        let mut tm: f64 = 0_f64;
        tm = (dh) + (sl);
        let mut tth: f64 = 0_f64;
        tth = th;
        if ((th) + ((th) * (0.0000000000000000008673617379884035_f64)))
            == ((th) - ((th) * (0.0000000000000000008673617379884035_f64)))
        {
            tth = f64::from_bits((f64::to_bits(tth)) & (((2047_i32) as u64) << ((52_i32) as u64)));
            tth = f64::from_bits(u64::wrapping_sub(
                f64::to_bits(tth),
                ((24_i32) as u64) << ((52_i32) as u64),
            ));
            if (f64::abs(tm)) > (tth) {
                tm *= 1.25_f64;
            } else {
                tm *= 0.75_f64;
            }
        }
        r = (th) + (tm);
    }
    let mut rf: f16 = 0_f16;
    rf = (r) as f16;
    rf
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b1 in 0..=u16::MAX {
            for b2 in 0..=u16::MAX {
                let x1 = f16::from_bits(b1);
                let x2 = f16::from_bits(b2);
                let y1 = super::cr_atan2f16(x1, x2);
                let y2 = core_math::atan2f16(x1, x2);
                assert!(
                    (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                    "atan2f16({x1} @ {b1:#04x}, {x2} @ {b2:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                    y1b = y1.to_bits(),
                    y2b = y2.to_bits()
                );
            }
        }
    }
}
