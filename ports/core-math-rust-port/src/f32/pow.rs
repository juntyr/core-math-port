// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/97f312067eacd1df352f2db7ca1d6944c2ebf44a/src/binary32/pow/powf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn is_signalingf(x: f32) -> i32 {
    let mut u: f32 = 0.0_f32;
    u = x;
    u = f32::from_bits((f32::to_bits(u)) ^ (i32::cast_unsigned(4194304_i32)));
    return i32::from(((f32::to_bits(u)) & (2147483647_u32)) > (2143289344_u32));
}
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
fn mulddd(xh: f64, xl: f64, mut ch: f64, l: &mut f64) -> f64 {
    let mut ahlh: f64 = 0.0_f64;
    ahlh = (ch) * (xl);
    let mut ahhh: f64 = 0.0_f64;
    ahhh = (ch) * (xh);
    let mut ahhl: f64 = 0.0_f64;
    ahhl = f64::mul_add(ch, xh, -(ahhh));
    ahhl += ahlh;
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
fn as_powf_accurate2(x0: f32, y0: f32, is_exact_0: i32, flag: ()) -> f32 {
    let o: &[f64; 2] = &[1.0_f64, 2.0_f64];
    let ch: &[[f64; 2]; 13] = &[
        [2.8853900817779268_f64, 4.071054748191002e-17_f64],
        [0.9617966939259756_f64, 5.057761609823965e-17_f64],
        [0.5770780163555853_f64, 5.2552074957089844e-17_f64],
        [0.4121985831111324_f64, 1.2966716928545934e-17_f64],
        [0.3205988979753255_f64, 2.2721007160373763e-17_f64],
        [0.26230818925246924_f64, -1.3180082845309455e-17_f64],
        [0.22195308322397042_f64, -7.03730411210251e-18_f64],
        [0.19235933776779732_f64, 1.3451966316321192e-17_f64],
        [0.16972889712828465_f64, -4.892356301506132e-18_f64],
        [0.15185945002402543_f64, 1.1034764462533595e-18_f64],
        [0.13749878152691522_f64, -1.0236531880234422e-17_f64],
        [0.12347055433477307_f64, -2.2899638320795317e-18_f64],
        [0.13806280141791244_f64, 8.12205453916993e-18_f64],
    ];
    let ce: &[[f64; 2]; 18] = &[
        [1.0_f64, 6.210306603644812e-30_f64],
        [0.6931471805599453_f64, 2.3190468138467075e-17_f64],
        [0.24022650695910072_f64, -9.493931257207092e-18_f64],
        [0.05550410866482158_f64, -3.1658222912778202e-18_f64],
        [0.009618129107628477_f64, 2.8324649708472296e-19_f64],
        [0.0013333558146428443_f64, 1.392811665254468e-20_f64],
        [0.0001540353039338161_f64, 1.1765991431639673e-20_f64],
        [1.5252733804059841e-5_f64, -8.0442948550066915e-22_f64],
        [1.3215486790144314e-6_f64, -6.293372509344185e-23_f64],
        [1.0178086009239703e-7_f64, -1.3006186993534895e-24_f64],
        [7.054911620796934e-9_f64, -1.659037271615654e-25_f64],
        [4.4455382718682324e-10_f64, -5.296718261089315e-28_f64],
        [2.5678436021925767e-11_f64, 6.132224146744111e-28_f64],
        [1.3691488868804127e-12_f64, -2.8921457069199386e-29_f64],
        [6.778715106350512e-14_f64, -6.174675424236808e-30_f64],
        [3.132431569193972e-15_f64, 1.9136583918642863e-31_f64],
        [1.3594238037092167e-16_f64, -8.23812497323582e-33_f64],
        [5.542771640076379e-18_f64, -4.787321441390354e-35_f64],
    ];
    let mut x: f64 = 0.0_f64;
    x = f64::from(x0);
    let mut y: f64 = 0.0_f64;
    y = f64::from(y0);
    let mut t: f64 = 0.0_f64;
    t = x;
    let mut e: i32 = 0_i32;
    e = (u64::wrapping_sub(((f64::to_bits(t)) >> (52_u64)) & (2047_u64), 1023_u64)) as i32;
    let mut xsgn: i32 = 0_i32;
    xsgn = ((f64::to_bits(t)) >> (63_u64)) as i32;
    t = f64::from_bits((f64::to_bits(t)) & ((!((0_i32) as u64)) >> ((12_i32) as u64)));
    let mut k: i32 = 0_i32;
    k = i32::from((f64::to_bits(t)) > (1865452045155277_u64));
    e += k;
    t = f64::from_bits(
        (f64::to_bits(t)) | (i64::cast_unsigned((i64::from(1023_i32)) << (i64::from(52_i32)))),
    );
    x = t;
    let mut xm: f64 = 0.0_f64;
    xm = (x) - ((o)[(k) as usize]);
    let mut xp: f64 = 0.0_f64;
    xp = (x) + ((o)[(k) as usize]);
    let mut zh: f64 = 0.0_f64;
    zh = (xm) / (xp);
    let mut zl: f64 = 0.0_f64;
    zl = (f64::mul_add(zh, -(xp), xm)) / (xp);
    let mut z2l: f64 = 0.0_f64;
    let mut z2h: f64 = 0.0_f64;
    z2h = muldd(zh, zl, zh, zl, &mut z2l);
    z2h = polydd(z2h, z2l, 13_i32, ch, &mut z2l);
    zh = muldd(zh, zl, z2h, z2l, &mut zl);
    zh = mulddd(zh, zl, y, &mut zl);
    let mut ey: f64 = 0.0_f64;
    ey = (f64::from(e)) * (y);
    let mut eh: f64 = 0.0_f64;
    eh = (ey) + (zh);
    let mut el: f64 = 0.0_f64;
    el = (((ey) - (eh)) + (zh)) + (zl);
    let mut ee: f64 = 0.0_f64;
    ee = f64::round_ties_even(eh);
    eh -= ee;
    eh = polydd(eh, el, 18_i32, ce, &mut el);
    let mut r: f64 = 0.0_f64;
    r = f64::from_bits((u64::wrapping_add(1023_u64, i64::cast_unsigned((ee) as i64))) << (52_u64));
    let mut ll: f64 = 0.0_f64;
    ll = el;
    let mut lh: f64 = 0.0_f64;
    lh = eh;
    if ((((is_exact_0) == (0_i32)) && (((f64::to_bits(lh)) & (268435455_u64)) == (0_u64)))
        || (((is_exact_0) != (0_i32))
            && (((u64::wrapping_add(f64::to_bits(lh), 1_u64)) & (268435455_u64)) <= (2_u64))))
        && (f64::abs(ll)) > (4.0389678347315804e-28_f64)
    {
        if (el) < (0.0_f64) {
            lh = f64::from_bits(u64::wrapping_sub(f64::to_bits(lh), 1_u64));
            eh = lh;
        } else {
            lh = f64::from_bits(u64::wrapping_add(f64::to_bits(lh), 1_u64));
            eh = lh;
        }
    }
    eh *= r;
    if ((xsgn) != (0_i32)) && ((isodd(y0)) != (0_i32)) {
        eh = -(eh);
    }
    let mut res: f32 = 0.0_f32;
    res = (eh) as f32;
    if (is_exact_0) != (0_i32) {
        let _: () = set_flag(flag);
    }
    return res;
}
fn isint(y0: f32) -> i32 {
    let mut wy: f32 = 0.0_f32;
    wy = y0;
    let mut ey: i32 = 0_i32;
    ey = u32::cast_signed(u32::wrapping_sub(
        ((f32::to_bits(wy)) >> (23_u32)) & (255_u32),
        127_u32,
    ));
    let mut s: i32 = 0_i32;
    s = (ey) + (9_i32);
    if (ey) >= (0_i32) {
        if (s) >= (32_i32) {
            return 1_i32;
        }
        return i32::from(((f32::to_bits(wy)) << (i32::cast_unsigned(s))) == (0_u32));
    }
    if ((f32::to_bits(wy)) << (1_u32)) == (0_u32) {
        return 1_i32;
    }
    return 0_i32;
}
fn isodd(y0: f32) -> i32 {
    let mut wy: f32 = 0.0_f32;
    wy = y0;
    let mut ey: i32 = 0_i32;
    ey = u32::cast_signed(u32::wrapping_sub(
        ((f32::to_bits(wy)) >> (23_u32)) & (255_u32),
        127_u32,
    ));
    let mut s: i32 = 0_i32;
    s = (ey) + (9_i32);
    let mut odd: i32 = 0_i32;
    odd = 0_i32;
    if (ey) >= (0_i32) {
        if ((s) < (32_i32)) && (((f32::to_bits(wy)) << (i32::cast_unsigned(s))) == (0_u32)) {
            odd = u32::cast_signed(
                ((f32::to_bits(wy)) >> (i32::cast_unsigned((32_i32) - (s)))) & (1_u32),
            );
        }
        if (s) == (32_i32) {
            odd = u32::cast_signed((f32::to_bits(wy)) & (1_u32));
        }
    }
    return odd;
}
fn get_flag() {
    let flag: () = ();
    return flag;
}
fn set_flag(flag: ()) {}
fn is_exact(x: f32, y: f32) -> i32 {
    let mut v: f32 = 0.0_f32;
    v = x;
    let mut w: f32 = 0.0_f32;
    w = y;
    if ::core::hint::likely(
        (((f32::to_bits(v)) << (1_u32)) != (2130706432_u32))
            && (((f32::to_bits(w)) << (16_u32)) != (0_u32)),
    ) {
        return 0_i32;
    }
    if ::core::hint::unlikely(((f32::to_bits(v)) << (1_u32)) == (2130706432_u32)) {
        return 1_i32;
    }
    let xmax: &[u32; 16] = &[
        0_u32,
        16777215_u32,
        4095_u32,
        255_u32,
        63_u32,
        27_u32,
        15_u32,
        9_u32,
        7_u32,
        5_u32,
        5_u32,
        3_u32,
        3_u32,
        3_u32,
        3_u32,
        3_u32,
    ];
    if ((y) >= (0.0_f32)) && ((isint(y)) != (0_i32)) {
        let mut m: u32 = 0_u32;
        m = (f32::to_bits(v)) & (8388607_u32);
        let mut e: i32 = 0_i32;
        e = u32::cast_signed(u32::wrapping_sub(
            ((f32::to_bits(v)) << (1_u32)) >> (24_u32),
            150_u32,
        ));
        if (e) >= (-149_i32) {
            m |= 8388608_u32;
        } else {
            e += 1_i32;
        }
        let mut t: i32 = 0_i32;
        t = u32::cast_signed(u32::trailing_zeros(m));
        m >>= i32::cast_unsigned(t);
        e += t;
        if ((y) == (0.0_f32)) || ((y) == (1.0_f32)) {
            return 1_i32;
        }
        if (m) == (1_u32) {
            return i32::from(
                ((-149.0_f32) <= ((y) * ((e) as f32))) && (((y) * ((e) as f32)) < (128.0_f32)),
            );
        }
        if ((y) < (0.0_f32)) || ((15.0_f32) < (y)) {
            return 0_i32;
        }
        let mut y_int: i32 = 0_i32;
        y_int = (y) as i32;
        if (m) > ((xmax)[(y_int) as usize]) {
            return 0_i32;
        }
        let mut my: u64 = 0_u64;
        my = u64::from(u32::wrapping_mul(m, m));
        {
            let mut i: i32 = 0_i32;
            i = 2_i32;
            while (i) < (y_int) {
                my = u64::wrapping_mul(my, u64::from(m));
                i += 1_i32;
            }
        }
        t = (32_i32) - (u32::cast_signed(u32::leading_zeros(m)));
        let mut ez: i32 = 0_i32;
        ez = ((e) * (y_int)) + (t);
        if ((ez) <= (-149_i32)) || ((128_i32) < (ez)) {
            return 0_i32;
        }
        return i32::from(((e) * (y_int)) >= (-149_i32));
    }
    let mut n: u32 = 0_u32;
    n = (f32::to_bits(w)) & (8388607_u32);
    let mut f: i32 = 0_i32;
    f = u32::cast_signed(u32::wrapping_sub(
        ((f32::to_bits(w)) << (1_u32)) >> (24_u32),
        150_u32,
    ));
    if (f) >= (-149_i32) {
        n |= 8388608_u32;
    } else {
        f += 1_i32;
    }
    let mut t: i32 = 0_i32;
    t = u32::cast_signed(u32::trailing_zeros(n));
    n >>= i32::cast_unsigned(t);
    f += t;
    let mut m: u32 = 0_u32;
    m = (f32::to_bits(v)) & (8388607_u32);
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(u32::wrapping_sub(
        ((f32::to_bits(v)) << (1_u32)) >> (24_u32),
        150_u32,
    ));
    if (e) >= (-149_i32) {
        m |= 8388608_u32;
    } else {
        e += 1_i32;
    }
    t = u32::cast_signed(u32::trailing_zeros(m));
    m >>= i32::cast_unsigned(t);
    e += t;
    if (y) < (0.0_f32) {
        let mut ez: i32 = 0_i32;
        if (m) != (1_u32) {
            return 0_i32;
        }
        if (f) >= (0_i32) {
            ez = u32::cast_signed(u32::wrapping_mul(
                i32::cast_unsigned(if (e) >= (0_i32) {
                    -((e) << (f))
                } else {
                    (-(e)) << (f)
                }),
                n,
            ));
        } else {
            t = u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(e)));
            if (-(f)) > (t) {
                return 0_i32;
            }
            ez = u32::cast_signed(u32::wrapping_mul(i32::cast_unsigned((-(e)) >> (-(f))), n));
        }
        return i32::from(((-149_i32)..128_i32).contains(&(ez)));
    }
    while ({
        f += 1;
        f - 1
    }) != (0_i32)
    {
        if ((e) & (1_i32)) != (0_i32) {
            return 0_i32;
        }
        e /= 2_i32;
        let mut dm: f32 = 0.0_f32;
        dm = (m) as f32;
        let mut s: f32 = 0.0_f32;
        s = f32::round(f32::sqrt(dm));
        if ((s) * (s)) != (dm) {
            return 0_i32;
        }
        m = (s) as u32;
    }
    if (m) > (1_u32) {
        if (15_u32) < (n) {
            return 0_i32;
        }
        if (m) > ((xmax)[(n) as usize]) {
            return 0_i32;
        }
    }
    let mut my: u32 = 0_u32;
    my = m;
    let mut n0: u32 = 0_u32;
    n0 = n;
    while ({
        n0 -= 1;
        n0 + 1
    }) > (1_u32)
    {
        my = u32::wrapping_mul(my, m);
    }
    t = (32_i32) - (u32::cast_signed(u32::leading_zeros(my)));
    return i32::from(
        ((-149_i32) <= ((e) * (u32::cast_signed(n))))
            && ((((e) * (u32::cast_signed(n))) + (t)) <= (128_i32)),
    );
}
pub fn cr_powf(mut x0: f32, y0: f32) -> f32 {
    let mut flag: () = ();
    flag = get_flag();
    let ix: &[f64; 33] = &[
        1.0_f64,
        0.9696969696960878_f64,
        0.9411764705873793_f64,
        0.9142857142869616_f64,
        0.8888888888905058_f64,
        0.8648648648668313_f64,
        0.8421052631601924_f64,
        0.8205128205154324_f64,
        0.8000000000029104_f64,
        0.7804878048773389_f64,
        0.7619047619082266_f64,
        0.7441860465114587_f64,
        0.7272727272720658_f64,
        0.711111111108039_f64,
        0.6956521739120944_f64,
        0.6808510638293228_f64,
        0.6666666666642413_f64,
        0.6530612244896474_f64,
        0.6399999999994179_f64,
        0.6274509803915862_f64,
        0.6153846153829363_f64,
        0.6037735849022283_f64,
        0.5925925925912452_f64,
        0.5818181818176527_f64,
        0.571428571427532_f64,
        0.5614035087710363_f64,
        0.551724137927522_f64,
        0.5423728813548223_f64,
        0.5333333333328483_f64,
        0.5245901639354997_f64,
        0.5161290322575951_f64,
        0.5079365079363924_f64,
        0.5_f64,
    ];
    let lix: &[[f64; 2]; 33] = &[
        [0.0_f64, 0.0_f64],
        [-0.04443359375_f64, 3.9474390234438854e-5_f64],
        [-0.08740234375_f64, -6.049750165153175e-5_f64],
        [-0.12890625_f64, -0.0003767669429982701_f64],
        [-0.169921875_f64, -3.1264396881159154e-6_f64],
        [-0.208984375_f64, -0.0004689906256694731_f64],
        [-0.248046875_f64, 0.0001193615603508767_f64],
        [-0.28515625_f64, -0.0002459688576559096_f64],
        [-0.322265625_f64, 0.0003375301178861461_f64],
        [-0.357421875_f64, -0.00013012961939581666_f64],
        [-0.392578125_f64, 0.0002607022278003286_f64],
        [-0.42578125_f64, -0.00048350470242596976_f64],
        [-0.458984375_f64, -0.0004472436386093797_f64],
        [-0.4921875_f64, 0.00033440366409270264_f64],
        [0.4765625_f64, -0.00012445605898105753_f64],
        [0.4453125_f64, 9.86483213785352e-5_f64],
        [0.4140625_f64, 0.0009749992735953246_f64],
        [0.384765625_f64, 0.0005245308844637542_f64],
        [0.35546875_f64, 0.0006750602239631808_f64],
        [0.328125_f64, -0.0005503419728077132_f64],
        [0.298828125_f64, 0.0007321568549714691_f64],
        [0.271484375_f64, 0.0005951704286000489_f64],
        [0.2451171875_f64, -4.689666748853101e-6_f64],
        [0.21875_f64, -0.00010971352597172757_f64],
        [0.1923828125_f64, 0.00026226543977164556_f64],
        [0.1669921875_f64, 0.00011779833296210864_f64],
        [0.1416015625_f64, 0.0004174423632430148_f64],
        [0.1171875_f64, 0.00016945063520646333_f64],
        [0.09326171875_f64, -0.00015231435983065282_f64],
        [0.0693359375_f64, -7.32750599339986e-5_f64],
        [0.0458984375_f64, -9.47478881873323e-5_f64],
        [0.022705078125_f64, 1.4998374755498776e-5_f64],
        [0.0_f64, 0.0_f64],
    ];
    let mut x: f64 = 0.0_f64;
    x = f64::from(x0);
    let mut y: f64 = 0.0_f64;
    y = f64::from(y0);
    let mut tx: f64 = 0.0_f64;
    tx = x;
    let mut ty: f64 = 0.0_f64;
    ty = y;
    let mut xsgn: i32 = 0_i32;
    xsgn = 0_i32;
    if ::core::hint::unlikely(((f64::to_bits(tx)) << (1_u64)) == (9214364837600034816_u64)) {
        if ((f64::to_bits(tx)) >> (63_u64)) != (0_u64) {
            if ((f64::to_bits(ty)) << (1_u64)) > (18437736874454810624_u64) {
                return (y0) + (y0);
            }
            if (isint(y0)) != (0_i32) {
                return if (isodd(y0)) != (0_i32) { x0 } else { -(x0) };
            }
            return (((x) - (x)) / ((x) - (x))) as f32;
        }
        return if (is_signalingf(y0)) != (0_i32) {
            (x0) + (y0)
        } else {
            x0
        };
    }
    if ::core::hint::unlikely(((f64::to_bits(ty)) << (1_u64)) == (0_u64)) {
        return if (is_signalingf(x0)) != (0_i32) {
            (x0) + (y0)
        } else {
            1.0_f32
        };
    }
    if ::core::hint::unlikely((f64::to_bits(ty)) == (4607182418800017408_u64)) {
        return if (is_signalingf(x0)) != (0_i32) {
            (x0) + (y0)
        } else {
            x0
        };
    }
    if ::core::hint::unlikely(((f64::to_bits(ty)) << (1_u64)) >= (18437736874454810624_u64)) {
        if ((f64::to_bits(tx)) << (1_u64)) > (18437736874454810624_u64) {
            return (x0) + (y0);
        }
        if ((f64::to_bits(ty)) << (1_u64)) == (18437736874454810624_u64) {
            if ((u64::from(((f64::to_bits(tx)) << (1_u64)) < (9214364837600034816_u64)))
                ^ ((f64::to_bits(ty)) >> (63_u64)))
                != (0_u64)
            {
                return 0.0_f32;
            } else {
                return f32::INFINITY;
            }
        }
        return (x0) + (y0);
    }
    if ::core::hint::unlikely((f64::to_bits(tx)) >= (9218868437227405312_u64)) {
        if ((f64::to_bits(tx)) << (1_u64)) == (18437736874454810624_u64) {
            if (isodd(y0)) == (0_i32) {
                x0 = f32::abs(x0);
            }
            if ((f64::to_bits(ty)) >> (63_u64)) != (0_u64) {
                return (1.0_f32) / (x0);
            } else {
                return x0;
            }
        }
        if ((f64::to_bits(tx)) << (1_u64)) > (18437736874454810624_u64) {
            return (x0) + (x0);
        }
        if ::core::hint::unlikely((f64::to_bits(tx)) > (9218868437227405312_u64)) {
            xsgn = 1_i32;
            if ((isint(y0)) == (0_i32)) && ((x) != (0.0_f64)) {
                return (((x) - (x)) / ((x) - (x))) as f32;
            }
        }
    }
    if ::core::hint::unlikely(((f64::to_bits(tx)) << (1_u64)) == (0_u64)) {
        if ((f64::to_bits(ty)) >> (63_u64)) != (0_u64) {
            if (isodd(y0)) != (0_i32) {
                return (1.0_f32) / (f32::copysign(0.0_f32, x0));
            } else {
                return (1.0_f32) / ::core::hint::black_box(0.0_f32);
            }
        } else {
            if (isodd(y0)) != (0_i32) {
                return (f32::copysign(1.0_f32, x0)) * (0.0_f32);
            } else {
                return 0.0_f32;
            }
        }
    }
    let mut m: u64 = 0_u64;
    m = (f64::to_bits(tx)) & (4503599627370495_u64);
    let mut e: i32 = 0_i32;
    e = (u64::wrapping_sub(((f64::to_bits(tx)) >> (52_u64)) & (2047_u64), 1023_u64)) as i32;
    let mut j: i32 = 0_i32;
    j = ((u64::wrapping_add(m, 70368744177664_u64)) >> (47_u64)) as i32;
    let mut k: i32 = 0_i32;
    k = i32::from((j) > (13_i32));
    e += k;
    let mut xd: f64 = 0.0_f64;
    xd = f64::from_bits((m) | (4607182418800017408_u64));
    let mut z: f64 = 0.0_f64;
    z = f64::mul_add(xd, (ix)[(j) as usize], -1.0_f64);
    let c: &[f64; 8] = &[
        1.4426950408889634_f64,
        -0.7213475204444817_f64,
        0.4808983469635712_f64,
        -0.36067376022317404_f64,
        0.28853899623008594_f64,
        -0.24044915938489397_f64,
        0.20617758474822143_f64,
        -0.1804151705675918_f64,
    ];
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0.0_f64;
    z4 = (z2) * (z2);
    let mut c6: f64 = 0.0_f64;
    c6 = ((c)[6_usize]) + ((z) * ((c)[7_usize]));
    let mut c4: f64 = 0.0_f64;
    c4 = ((c)[4_usize]) + ((z) * ((c)[5_usize]));
    let mut c2: f64 = 0.0_f64;
    c2 = ((c)[2_usize]) + ((z) * ((c)[3_usize]));
    let mut c0: f64 = 0.0_f64;
    c0 = ((c)[0_usize]) + ((z) * ((c)[1_usize]));
    c0 += (z2) * (c2);
    c4 += (z2) * (c6);
    c0 += (z4) * (c4);
    let mut l: f64 = 0.0_f64;
    l = ((z) * (c0)) - ((&(lix)[(j) as usize])[1_usize]);
    y *= 16.0_f64;
    let mut zt: f64 = 0.0_f64;
    zt = ((f64::from(e)) - ((&(lix)[(j) as usize])[0_usize])) * (y);
    z = ((l) * (y)) + (zt);
    if ::core::hint::unlikely((z) > (2048.0_f64)) {
        if (isodd(y0)) != (0_i32) {
            return (f32::copysign(1.7014118e38_f32, x0)) * (1.7014118e38_f32);
        } else {
            return f32::INFINITY;
        }
    }
    if ::core::hint::unlikely((z) < (-2400.0_f64)) {
        if (isodd(y0)) != (0_i32) {
            return (f32::copysign(1.1754944e-38_f32, x0)) * (1.1754944e-38_f32);
        } else {
            return 0.0_f32;
        }
    }
    if (f64::abs(z)) < (1.4901161193847656e-8_f64) {
        return ((1.0_f64) + (z)) as f32;
    }
    let mut ia: f64 = 0.0_f64;
    ia = f64::floor(z);
    let mut h: f64 = 0.0_f64;
    h = f64::mul_add(l, y, (zt) - (ia));
    let ce: &[f64; 6] = &[
        0.043321698784995886_f64,
        0.0009383847928200837_f64,
        1.3550807712983854e-5_f64,
        1.4676119301623784e-7_f64,
        1.271309415715539e-9_f64,
        9.382438953978075e-12_f64,
    ];
    let tb: &[f64; 16] = &[
        1.0_f64,
        1.0442737824274138_f64,
        1.0905077326652577_f64,
        1.1387886347566916_f64,
        1.189207115002721_f64,
        1.241857812073484_f64,
        1.2968395546510096_f64,
        1.3542555469368927_f64,
        1.4142135623730951_f64,
        1.4768261459394993_f64,
        1.5422108254079407_f64,
        1.6104903319492543_f64,
        1.681792830507429_f64,
        1.7562521603732995_f64,
        1.8340080864093424_f64,
        1.9152065613971474_f64,
    ];
    let mut il: i64 = 0_i64;
    il = (ia) as i64;
    let mut jl: i64 = 0_i64;
    jl = (il) & (15_i64);
    let mut el: i64 = 0_i64;
    el = (il) - (jl);
    el >>= 4_i64;
    let mut s: f64 = 0.0_f64;
    s = (tb)[(jl) as usize];
    let mut su: f64 = 0.0_f64;
    su = f64::from_bits(i64::cast_unsigned(((el) + (1023_i64)) << (52_i64)));
    s *= su;
    let mut h2: f64 = 0.0_f64;
    h2 = (h) * (h);
    c0 = ((ce)[0_usize]) + ((h) * ((ce)[1_usize]));
    c2 = ((ce)[2_usize]) + ((h) * ((ce)[3_usize]));
    c4 = ((ce)[4_usize]) + ((h) * ((ce)[5_usize]));
    c0 += (h2) * ((c2) + ((h2) * (c4)));
    let mut w: f64 = 0.0_f64;
    w = (s) * (h);
    let mut rr: f64 = 0.0_f64;
    rr = (s) + ((w) * (c0));
    let mut off: u64 = 0_u64;
    off = 468_u64;
    if ((u64::wrapping_add(f64::to_bits(rr), off)) & (268435455_u64))
        <= (u64::wrapping_mul(2_u64, off))
    {
        return as_powf_accurate2(x0, y0, is_exact(x0, y0), flag);
    }
    if ::core::hint::unlikely(((xsgn) != (0_i32)) && ((isodd(y0)) != (0_i32))) {
        rr = -(rr);
    }
    let mut res: f32 = 0.0_f32;
    res = (rr) as f32;
    return res;
}
#[cfg(test)]
mod tests {
    #[test]
    fn sample() {
        let xs = crate::utils::samples_f32();
        for x1 in xs.iter().copied() {
            for x2 in xs.iter().copied() {
                let b1 = x1.to_bits();
                let b2 = x2.to_bits();
                let y1 = super::cr_powf(x1, x2);
                let y2 = core_math::powf(x1, x2);
                assert!(
                    (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                    "powf({x1} @ {b1:#08x}, {x2} @ {b2:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                    y1b = y1.to_bits(),
                    y2b = y2.to_bits()
                );
            }
        }
    }
}
