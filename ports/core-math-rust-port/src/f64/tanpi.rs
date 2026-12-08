// Correctly-rounded tangent function for binary64 half-revolution arguments
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanpi/tanpi.c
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
fn fasttwosub(x: f64, y: f64, e: &mut f64) -> f64 {
    let mut s: f64 = 0.0_f64;
    s = (x) - (y);
    let mut z: f64 = 0.0_f64;
    z = (x) - (s);
    *e = (z) - (y);
    return s;
}
fn muldd_acc(xh: f64, xl: f64, ch: f64, cl: f64, l: &mut f64) -> f64 {
    let mut ahlh: f64 = 0.0_f64;
    ahlh = (ch) * (xl);
    let mut alhh: f64 = 0.0_f64;
    alhh = (cl) * (xh);
    let mut ahhh: f64 = 0.0_f64;
    ahhh = (ch) * (xh);
    let mut ahhl: f64 = 0.0_f64;
    ahhl = f64::mul_add(ch, xh, -(ahhh));
    ahhl += (alhh) + (ahlh);
    return fasttwosum(ahhh, ahhl, l);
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
fn fastsumddd(xh: f64, xl: f64, ch: f64, l: &mut f64) -> f64 {
    let mut tl: f64 = 0.0_f64;
    let mut th: f64 = 0.0_f64;
    th = fasttwosum(xh, ch, &mut tl);
    *l = (xl) + (tl);
    return th;
}
fn polydd(xh: f64, xl: f64, n: i32, c: &[[f64; 2]], l: &mut f64) -> f64 {
    let mut i: i32 = 0_i32;
    i = (n) - (1_i32);
    let mut ch: f64 = 0.0_f64;
    ch = ((&(c)[(i) as usize])[0_usize]) + (*l);
    let mut cl: f64 = 0.0_f64;
    cl = ((((&(c)[(i) as usize])[0_usize]) - (ch)) + (*l)) + ((&(c)[(i) as usize])[1_usize]);
    while ({
        i -= 1;
        i
    }) >= (0_i32)
    {
        ch = muldd_acc(xh, xl, ch, cl, &mut cl);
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
fn as_tanpi_database(x: f64, mut f: f64) -> f64 {
    let db: &[[f64; 3]; 49] = &[
        [
            4.7300152614670414e-17_f64,
            1.4859781196792462e-16_f64,
            6.162975822039155e-33_f64,
        ],
        [
            7.053019709321352e-17_f64,
            2.215771490442798e-16_f64,
            -6.162975822039155e-33_f64,
        ],
        [
            9.292017791417242e-17_f64,
            2.9191734830542063e-16_f64,
            1.232595164407831e-32_f64,
        ],
        [
            9.460030522934083e-17_f64,
            2.9719562393584925e-16_f64,
            1.232595164407831e-32_f64,
        ],
        [
            3.044756190499533e-16_f64,
            9.565383680045377e-16_f64,
            4.930380657631324e-32_f64,
        ],
        [
            5.154596998034989e-15_f64,
            1.6193644061242723e-14_f64,
            -7.888609052210118e-31_f64,
        ],
        [
            6.324804587121192e-15_f64,
            1.9869959626290963e-14_f64,
            7.888609052210118e-31_f64,
        ],
        [
            5.3227224240105025e-14_f64,
            1.672182566436905e-13_f64,
            6.310887241768095e-30_f64,
        ],
        [
            6.598483836318183e-14_f64,
            2.07297483450082e-13_f64,
            -6.310887241768095e-30_f64,
        ],
        [
            7.230876666481243e-14_f64,
            2.2716469014431327e-13_f64,
            6.310887241768095e-30_f64,
        ],
        [
            2.152311206172029e-13_f64,
            6.761685073549034e-13_f64,
            -2.524354896707238e-29_f64,
        ],
        [
            3.683189778661054e-13_f64,
            1.1571081950418585e-12_f64,
            5.048709793414476e-29_f64,
        ],
        [
            5.063144104335874e-13_f64,
            1.5906336322248056e-12_f64,
            -5.048709793414476e-29_f64,
        ],
        [
            3.720782895071451e-12_f64,
            1.1689184208759033e-11_f64,
            4.0389678347315804e-28_f64,
        ],
        [
            2.6600735696506734e-11_f64,
            8.356867584422933e-11_f64,
            3.2311742677852644e-27_f64,
        ],
        [
            9.416418299130756e-11_f64,
            2.9582550551677683e-10_f64,
            1.2924697071141057e-26_f64,
        ],
        [
            2.8415272826066846e-10_f64,
            8.926921236012129e-10_f64,
            2.5849394142282115e-26_f64,
        ],
        [
            1.2298183289334222e-9_f64,
            3.863588227427315e-9_f64,
            -2.0679515313825692e-25_f64,
        ],
        [
            1.9638891552115813e-7_f64,
            6.169739742478152e-7_f64,
            2.6469779601696886e-23_f64,
        ],
        [
            2.2980997412817642e-7_f64,
            7.219693264428649e-7_f64,
            2.6469779601696886e-23_f64,
        ],
        [
            3.2361236028460906e-7_f64,
            1.0166582136813314e-6_f64,
            5.293955920339377e-23_f64,
        ],
        [
            7.924172683468177e-7_f64,
            2.489452268821197e-6_f64,
            1.0587911840678754e-22_f64,
        ],
        [
            5.652446997294825e-6_f64,
            1.775768596337365e-5_f64,
            8.470329472543003e-22_f64,
        ],
        [
            2.4971583686115285e-5_f64,
            7.845054401774347e-5_f64,
            3.3881317890172014e-21_f64,
        ],
        [
            5.889727046057379e-5_f64,
            0.00018503123430704056_f64,
            -6.776263578034403e-21_f64,
        ],
        [
            5.891887614015306e-5_f64,
            0.0001850991105536073_f64,
            6.776263578034403e-21_f64,
        ],
        [
            0.00013550697375431335_f64,
            0.00042570773897332296_f64,
            1.3552527156068805e-20_f64,
        ],
        [
            0.00017833292991614478_f64,
            0.0005602494811346317_f64,
            -2.710505431213761e-20_f64,
        ],
        [
            0.00040192521437566866_f64,
            0.0012626859718398071_f64,
            -5.421010862427522e-20_f64,
        ],
        [
            0.0008034084128252969_f64,
            0.002523987327240911_f64,
            1.0842021724855044e-19_f64,
        ],
        [
            0.0009068602941416568_f64,
            0.0028489933460715097_f64,
            1.0842021724855044e-19_f64,
        ],
        [
            0.0013333836111766196_f64,
            0.0041889726590195195_f64,
            -2.168404344971009e-19_f64,
        ],
        [
            0.010396726272931965_f64,
            0.03267389881171746_f64,
            -1.734723475976807e-18_f64,
        ],
        [
            0.0118869508517391_f64,
            0.03736132676057837_f64,
            1.734723475976807e-18_f64,
        ],
        [
            0.01690579768975447_f64,
            0.05316112472139383_f64,
            1.734723475976807e-18_f64,
        ],
        [
            0.03718418268553021_f64,
            0.11735184921280624_f64,
            3.469446951953614e-18_f64,
        ],
        [
            0.05412630294955446_f64,
            0.17170087922733931_f64,
            6.938893903907228e-18_f64,
        ],
        [
            0.06987851294171177_f64,
            0.2231257847757009_f64,
            -6.938893903907228e-18_f64,
        ],
        [
            0.09966711869753327_f64,
            0.3237639054241983_f64,
            1.3877787807814457e-17_f64,
        ],
        [
            0.10234483371468589_f64,
            0.3330836001897263_f64,
            1.3877787807814457e-17_f64,
        ],
        [
            0.1023476186079835_f64,
            0.3330933198734586_f64,
            1.3877787807814457e-17_f64,
        ],
        [
            0.10973245167988503_f64,
            0.35907296645266135_f64,
            1.3877787807814457e-17_f64,
        ],
        [
            0.22378711739814902_f64,
            0.8475121486047265_f64,
            2.7755575615628914e-17_f64,
        ],
        [
            0.23400189847406203_f64,
            0.9042144342912691_f64,
            -2.7755575615628914e-17_f64,
        ],
        [
            0.24478471169419852_f64,
            0.9677567749487057_f64,
            2.7755575615628914e-17_f64,
        ],
        [
            0.3863368970269599_f64,
            2.680416060023711_f64,
            1.1102230246251565e-16_f64,
        ],
        [
            0.4280124558427595_f64,
            4.34609210855004_f64,
            -2.220446049250313e-16_f64,
        ],
        [
            0.4664196791119597_f64,
            9.443868939328663_f64,
            4.440892098500626e-16_f64,
        ],
        [
            0.48292704243799284_f64,
            18.62621535668404_f64,
            8.881784197001252e-16_f64,
        ],
    ];
    let mut ix: f64 = 0.0_f64;
    ix = x;
    let mut aix: u64 = 0_u64;
    aix = (f64::to_bits(ix)) & (9223372036854775807_u64);
    let mut p: u64 = 0_u64;
    p = 0_u64;
    let mut ax: f64 = 0.0_f64;
    ax = f64::abs(x);
    let mut e: i32 = 0_i32;
    e = (u64::wrapping_sub((aix) >> (52_u64), 1022_u64)) as i32;
    if (e) >= (0_i32) {
        let mut t: f64 = 0.0_f64;
        t = f64::from_bits((aix) & (!((18446744073709551615_u64) >> (((12_i32) + (e)) as u64))));
        ax -= t;
        p = (((aix) | (4503599627370496_u64)) >> (((52_i32) - (e)) as u64)) & (1_u64);
        if (p) != (0_u64) {
            ax = (0.5_f64) - (ax);
        }
    }
    let mut sgn: f64 = 0.0_f64;
    sgn = 1.0_f64;
    if ((p) ^ ((f64::to_bits(ix)) >> (63_u64))) != (0_u64) {
        sgn = -1.0_f64;
    }
    let mut a: i32 = 0_i32;
    a = 0_i32;
    let mut b: i32 = 0_i32;
    b = 48_i32;
    let mut m: i32 = 0_i32;
    m = ((a) + (b)) / (2_i32);
    while (a) <= (b) {
        if ((&(db)[(m) as usize])[0_usize]) < (ax) {
            a = (m) + (1_i32);
        } else {
            if ((&(db)[(m) as usize])[0_usize]) == (ax) {
                f = ((sgn) * ((&(db)[(m) as usize])[1_usize]))
                    + ((sgn) * ((&(db)[(m) as usize])[2_usize]));
                break;
            } else {
                b = (m) - (1_i32);
            }
        }
        m = ((a) + (b)) / (2_i32);
    }
    return f;
}
fn divdd(nh: f64, nl: f64, mh: f64, ml: f64, tl: &mut f64) -> f64 {
    let mut imh: f64 = 0.0_f64;
    imh = (1.0_f64) / (mh);
    let mut th: f64 = 0.0_f64;
    th = (nh) * (imh);
    *tl = (f64::mul_add(nh, imh, -(th)))
        + (((nl) + ((nh) * ((f64::mul_add(-(mh), imh, 1.0_f64)) - ((ml) * (imh))))) * (imh));
    return th;
}
/// Correctly-rounded tangent function for binary64 half-revolution arguments
#[must_use]
pub fn cr_tanpi(x: f64) -> f64 {
    let T: &[[f64; 2]; 32] = &[
        [0.0_f64, 0.0_f64],
        [9.097765655528944e-20_f64, 0.049126849769467254_f64],
        [5.3100671162822435e-18_f64, 0.09849140335716425_f64],
        [4.079064681800001e-18_f64, 0.14833598753834742_f64],
        [8.391794477636538e-19_f64, 0.198912367379658_f64],
        [9.389934381474096e-18_f64, 0.25048696019130545_f64],
        [-1.2766990847826405e-17_f64, 0.3033466836073424_f64],
        [1.0216199149473033e-17_f64, 0.3578057213145241_f64],
        [1.4349369327986523e-17_f64, 0.41421356237309503_f64],
        [1.741884799204787e-17_f64, 0.4729647758913199_f64],
        [-5.2626469389262167e-17_f64, 0.5345111359507917_f64],
        [-2.9566641441253576e-17_f64, 0.5993769336819238_f64],
        [4.1042270233610004e-17_f64, 0.6681786379192989_f64],
        [-4.623665809492506e-17_f64, 0.7416505462720354_f64],
        [-2.2923147594675738e-17_f64, 0.8206787908286604_f64],
        [2.1564367263640407e-17_f64, 0.9063471690191471_f64],
        [0.0_f64, 1.0_f64],
        [8.769565272746272e-17_f64, 1.1033299757334756_f64],
        [-2.1244788699148428e-17_f64, 1.2185035255879764_f64],
        [3.9251662671937787e-17_f64, 1.3483439134867201_f64],
        [6.974100888958305e-17_f64, 1.496605762665489_f64],
        [-2.3797277757262252e-17_f64, 1.668399205583507_f64],
        [2.945807107795785e-17_f64, 1.8708684117893895_f64],
        [8.259485526521204e-17_f64, 2.1143223575486405_f64],
        [1.2537167179050217e-16_f64, 2.414213562373095_f64],
        [2.3237772982434003e-17_f64, 2.7948127724904768_f64],
        [-9.53295779936916e-17_f64, 3.2965582089383205_f64],
        [-4.271622592512587e-17_f64, 3.9922237837700845_f64],
        [2.95379181037367e-17_f64, 5.027339492125848_f64],
        [-1.8658009130558321e-16_f64, 6.7414524054149885_f64],
        [5.362306887894472e-16_f64, 10.15317038760886_f64],
        [-2.3792881581892444e-17_f64, 20.355467624987188_f64],
    ];
    let c: &[f64; 4] = &[
        6.281006949579927e-63_f64,
        1.779055995675284e-104_f64,
        5.099053215602634e-146_f64,
        1.4640479742404237e-187_f64,
    ];
    let mut ph: f64 = 0.0_f64;
    ph = 2.6610324844426207e-21_f64;
    let mut pl: f64 = 0.0_f64;
    pl = 1.0373161876273278e-37_f64;
    let mut th: f64 = 0.0_f64;
    let mut tl: f64 = 0.0_f64;
    let mut res: f64 = 0.0_f64;
    let mut ix: f64 = 0.0_f64;
    ix = x;
    let mut ax: u64 = 0_u64;
    ax = (f64::to_bits(ix)) & (9223372036854775807_u64);
    if crate::utils::likely((ax) >= (4553139223271571456_u64)) {
        if crate::utils::unlikely((ax) >= (4814348001659060224_u64)) {
            if crate::utils::unlikely((ax) >= (9218868437227405312_u64)) {
                if crate::utils::unlikely((ax) > (9218868437227405312_u64)) {
                    return (x) + (x);
                }
                return f64::NAN;
            }
            let mut e: i32 = 0_i32;
            e = ((ax) >> (52_u64)) as i32;
            let mut s: i32 = 0_i32;
            s = (e) - (1069_i32);
            if (s) > (6_i32) {
                return f64::copysign(0.0_f64, x);
            }
            let mut m: i64 = 0_i64;
            m = u64::cast_signed(ax);
            let mut sgn: i64 = 0_i64;
            sgn = (u64::cast_signed(f64::to_bits(ix))) >> (63_i64);
            let mut iq: u64 = 0_u64;
            iq = ((i64::cast_unsigned(((m) ^ (sgn)) - (sgn))) << ((s) as u64)) & (127_u64);
            if ((iq) & (31_u64)) == (0_u64) {
                let mut jq: i64 = 0_i64;
                jq = u64::cast_signed((iq) >> (5_u64));
                if ((jq) & (1_i64)) != (0_i64) {
                    if ((jq) & (2_i64)) != (0_i64) {
                        return f64::NEG_INFINITY;
                    } else {
                        return f64::INFINITY;
                    }
                } else {
                    if (((jq) ^ (sgn)) & (2_i64)) != (0_i64) {
                        return -0.0_f64;
                    } else {
                        return 0.0_f64;
                    }
                }
            } else {
                let mut nl: f64 = 0.0_f64;
                let mut nh: f64 = 0.0_f64;
                if ((iq) & (32_u64)) != (0_u64) {
                    nl = -((&(T)[(u64::wrapping_sub(32_u64, (iq) & (31_u64))) as usize])[0_usize]);
                    nh = -((&(T)[(u64::wrapping_sub(32_u64, (iq) & (31_u64))) as usize])[1_usize]);
                } else {
                    nl = (&(T)[((iq) & (31_u64)) as usize])[0_usize];
                    nh = (&(T)[((iq) & (31_u64)) as usize])[1_usize];
                }
                return (nh) + (nl);
            }
        }
        let mut e: i32 = 0_i32;
        e = ((ax) >> (52_u64)) as i32;
        let mut s: i32 = 0_i32;
        s = (1068_i32) - (e);
        let mut s1: i32 = 0_i32;
        s1 = (e) - (1011_i32);
        let mut m: i64 = 0_i64;
        m = u64::cast_signed(((ax) & (4503599627370495_u64)) | (4503599627370496_u64));
        let mut ms: i64 = 0_i64;
        ms = (u64::cast_signed((i64::cast_unsigned(m)) << ((s1) as u64))) >> (63_i64);
        let mut sgn: i64 = 0_i64;
        sgn = (u64::cast_signed(f64::to_bits(ix))) >> (63_i64);
        let mut iq: u64 = 0_u64;
        iq = i64::cast_unsigned((((m) ^ (ms)) >> (i64::from(s))) & (63_i64));
        iq = (u64::wrapping_add(iq, 1_u64)) >> (1_u64);
        ms ^= sgn;
        let mut sm: i64 = 0_i64;
        sm = ((m) ^ (sgn)) - (sgn);
        let mut k: i64 = 0_i64;
        k = u64::cast_signed((i64::cast_unsigned(sm)) << (((e) - (1005_i32)) as u64));
        let mut z: f64 = 0.0_f64;
        z = (k) as f64;
        if crate::utils::unlikely(((i64::cast_unsigned(k)) << (1_u64)) == (0_u64)) {
            if crate::utils::unlikely((k) == (0_i64)) {
                if ((iq) & (31_u64)) == (0_u64) {
                    let mut jq: i64 = 0_i64;
                    jq = (sm) >> (i64::from((s) + (6_i32)));
                    if ((jq) & (1_i64)) != (0_i64) {
                        if ((jq) & (2_i64)) != (0_i64) {
                            return f64::NEG_INFINITY;
                        } else {
                            return f64::INFINITY;
                        }
                    } else {
                        if (((jq) ^ (sgn)) & (2_i64)) != (0_i64) {
                            return -0.0_f64;
                        } else {
                            return 0.0_f64;
                        }
                    }
                }
                let mut kq: u64 = 0_u64;
                kq = ((i64::cast_unsigned(m)) << ((s1) as u64)) >> (58_u64);
                if (kq) == (16_u64) {
                    return f64::copysign(1.0_f64, x);
                }
                if (kq) == (48_u64) {
                    return -(f64::copysign(1.0_f64, x));
                }
            }
            z *= f64::copysign(1.0_f64, x);
        }
        let mut z2: f64 = 0.0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0.0_f64;
        z4 = (z2) * (z2);
        let mut z3: f64 = 0.0_f64;
        z3 = (z) * (z2);
        let mut f: f64 = 0.0_f64;
        f = (z3)
            * ((((c)[0_usize]) + ((z2) * ((c)[1_usize])))
                + ((z4) * (((c)[2_usize]) + ((z2) * ((c)[3_usize])))));
        let mut eps: f64 = 0.0_f64;
        eps = ((z3) * (8.636168555094445e-78_f64)) + (f64::copysign(4.930380657631324e-32_f64, z));
        th = mulddd(ph, pl, z, &mut tl);
        th = fastsumddd(th, tl, f, &mut tl);
        if crate::utils::unlikely((iq) == (32_u64)) {
            let mut ith: f64 = 0.0_f64;
            ith = (-1.0_f64) / (th);
            tl = ((f64::mul_add(ith, th, 1.0_f64)) + ((tl) * (ith))) * (ith);
            th = ith;
        } else {
            let mut nl: f64 = 0.0_f64;
            nl = (&(T)[(iq) as usize])[0_usize];
            let mut nh: f64 = 0.0_f64;
            nh = (&(T)[(iq) as usize])[1_usize];
            let s2: &[f64; 2] = &[-1.0_f64, 1.0_f64];
            nh *= (s2)[((ms) + (1_i64)) as usize];
            nl *= (s2)[((ms) + (1_i64)) as usize];
            let mut ml: f64 = 0.0_f64;
            let mut mh: f64 = 0.0_f64;
            mh = muldd_acc(th, tl, nh, nl, &mut ml);
            let mut dm: f64 = 0.0_f64;
            let mut dn: f64 = 0.0_f64;
            mh = fasttwosub(1.0_f64, mh, &mut dm);
            ml = (dm) - (ml);
            nh = fasttwosum(nh, th, &mut dn);
            nl += (dn) + (tl);
            let mut imh: f64 = 0.0_f64;
            imh = (1.0_f64) / (mh);
            th = (nh) * (imh);
            tl = (f64::mul_add(nh, imh, -(th)))
                + (((nl) + ((nh) * ((f64::mul_add(-(mh), imh, 1.0_f64)) - ((ml) * (imh)))))
                    * (imh));
        }
        eps = (eps) + ((eps) * ((th) * (th)));
        let mut lb: f64 = 0.0_f64;
        lb = (th) + ((tl) - (eps));
        let mut ub: f64 = 0.0_f64;
        ub = (th) + ((tl) + (eps));
        if (lb) == (ub) {
            return lb;
        }
        z *= 1.0842021724855044e-19_f64;
        let ch: &[[f64; 2]; 5] = &[
            [0.02454369260617026_f64, 9.567553118338697e-19_f64],
            [4.928314952897997e-6_f64, -2.1615622354208456e-22_f64],
            [1.1875126696551896e-9_f64, -3.6931646863639206e-26_f64],
            [2.8954607951315737e-13_f64, 5.3513261844359426e-30_f64],
            [7.068019738778885e-17_f64, 1.2048483746230456e-33_f64],
        ];
        let cl: &[f64; 3] = &[
            1.7255646049060546e-20_f64,
            4.212795514202248e-24_f64,
            1.0295197365311714e-27_f64,
        ];
        z2 = (z) * (z);
        let mut dz2: f64 = 0.0_f64;
        dz2 = f64::mul_add(z, z, -(z2));
        tl = (z2) * (((cl)[0_usize]) + ((z2) * (((cl)[1_usize]) + ((z2) * ((cl)[2_usize])))));
        th = polydd(z2, dz2, 5_i32, ch, &mut tl);
        th = mulddd(th, tl, z, &mut tl);
        if crate::utils::unlikely((iq) == (32_u64)) {
            let mut ith: f64 = 0.0_f64;
            ith = (-1.0_f64) / (th);
            tl = ((f64::mul_add(ith, th, 1.0_f64)) + ((tl) * (ith))) * (ith);
            th = ith;
        } else {
            let mut nl: f64 = 0.0_f64;
            nl = (&(T)[(iq) as usize])[0_usize];
            let mut nh: f64 = 0.0_f64;
            nh = (&(T)[(iq) as usize])[1_usize];
            let s2: &[f64; 2] = &[-1.0_f64, 1.0_f64];
            nh *= (s2)[((ms) + (1_i64)) as usize];
            nl *= (s2)[((ms) + (1_i64)) as usize];
            let mut ml: f64 = 0.0_f64;
            let mut mh: f64 = 0.0_f64;
            mh = muldd_acc(th, tl, nh, nl, &mut ml);
            let mut dm: f64 = 0.0_f64;
            let mut dn: f64 = 0.0_f64;
            mh = fasttwosub(1.0_f64, mh, &mut dm);
            ml = (dm) - (ml);
            nh = fasttwosum(nh, th, &mut dn);
            nl += (dn) + (tl);
            th = divdd(nh, nl, mh, ml, &mut tl);
        }
        th = fasttwosum(th, tl, &mut tl);
        res = th;
    } else {
        if crate::utils::unlikely((ax) == (0_u64)) {
            return x;
        }
        let mut pi0: f64 = 0.0_f64;
        pi0 = 3.141592653589793_f64;
        let mut pi1: f64 = 0.0_f64;
        pi1 = 1.2246467991473532e-16_f64;
        if crate::utils::unlikely((ax) < (4368491638549381120_u64)) {
            if crate::utils::unlikely((ax) < (481885160128643072_u64)) {
                let mut e: i32 = 0_i32;
                e = ((ax) >> (52_u64)) as i32;
                let mut sc: f64 = 0.0_f64;
                sc = f64::from_bits((i64::cast_unsigned((2045_i64) - (i64::from(e)))) << (52_u64));
                let mut isc: f64 = 0.0_f64;
                isc = f64::from_bits((i64::cast_unsigned((1_i64) + (i64::from(e)))) << (52_u64));
                let mut z: f64 = 0.0_f64;
                z = (x) * (sc);
                th = mulddd(pi0, pi1, z, &mut tl);
                res = (th) * (isc);
                if (f64::abs(res)) < (2.2250738585072014e-308_f64) {
                    let mut dummy: f64 = 0.0_f64;
                    dummy = (x) * (x);
                    let mut o: f64 = 0.0_f64;
                    o = f64::copysign(2.2250738585072014e-308_f64, x);
                    let mut v0b: f64 = 0.0_f64;
                    v0b = ((o) + (res)) * (sc);
                    let mut v0h: f64 = 0.0_f64;
                    v0h = (res) * (sc);
                    tl += (th) - (v0h);
                    v0b += tl;
                    return ((v0b) * (isc)) - (o);
                }
            } else {
                th = mulddd(pi0, pi1, x, &mut tl);
                res = th;
            }
        } else {
            let c2: &[f64; 3] = &[
                10.33542556009994_f64,
                40.80262463803622_f64,
                163.0000102605464_f64,
            ];
            let mut x2: f64 = 0.0_f64;
            x2 = (x) * (x);
            let mut x3: f64 = 0.0_f64;
            x3 = (x) * (x2);
            let mut f: f64 = 0.0_f64;
            f = (x3) * (((c2)[0_usize]) + ((x2) * (((c2)[1_usize]) + ((x2) * ((c2)[2_usize])))));
            let mut px1: f64 = 0.0_f64;
            let mut px0: f64 = 0.0_f64;
            px0 = mulddd(pi0, pi1, x, &mut px1);
            th = fastsumddd(px0, px1, f, &mut tl);
            let mut eps: f64 = 0.0_f64;
            eps = (x) * (((x2) * (7.549516567451064e-15_f64)) + (3.944304526105059e-31_f64));
            let mut lb: f64 = 0.0_f64;
            lb = (th) + ((tl) - (eps));
            let mut ub: f64 = 0.0_f64;
            ub = (th) + ((tl) + (eps));
            if (lb) == (ub) {
                return lb;
            }
            let ch: &[[f64; 2]; 3] = &[
                [10.33542556009994_f64, -4.533124565157889e-16_f64],
                [40.80262463803753_f64, -1.2689610152651054e-15_f64],
                [162.99995197525544_f64, 2.9213955720341702e-15_f64],
            ];
            let cl: &[f64; 2] = &[651.9097561458326_f64, 2607.6010593946085_f64];
            let mut dx2: f64 = 0.0_f64;
            dx2 = f64::mul_add(x, x, -(x2));
            let mut dx3: f64 = 0.0_f64;
            dx3 = (f64::mul_add(x2, x, -(x3))) + ((dx2) * (x));
            let mut dv: f64 = 0.0_f64;
            tl = (x2) * (((cl)[0_usize]) + ((x2) * ((cl)[1_usize])));
            th = polydd(x2, dx2, 3_i32, ch, &mut tl);
            th = muldd_acc(x3, dx3, th, tl, &mut tl);
            th = fasttwosum(px0, th, &mut dv);
            tl = ((tl) + (px1)) + (dv);
            th = fasttwosum(th, tl, &mut tl);
            res = th;
        }
    }
    let mut ul: f64 = 0.0_f64;
    ul = tl;
    let mut uh: f64 = 0.0_f64;
    uh = th;
    let mut er: u64 = 0_u64;
    er = (u64::wrapping_add(f64::to_bits(ul), 6_u64)) & (4503599627370495_u64);
    let mut de: u64 = 0_u64;
    de = ((u64::wrapping_sub(f64::to_bits(uh), f64::to_bits(ul))) >> (52_u64)) & (2047_u64);
    if crate::utils::unlikely(((er) <= (12_u64)) || ((de) > (102_u64))) {
        return as_tanpi_database(x, res);
    }
    return res;
}
#[cfg(test)]
mod tests {
    #[test]
    fn sample() {
        crate::utils::check_unary_f64(
            crate::utils::samples_f64(),
            super::cr_tanpi,
            core_math::tanpi,
            "tanpi",
        );
    }

    #[test]
    fn worst_cases() {
        crate::utils::check_unary_f64(
            crate::utils::parse_worst_cases_unary_f64(include_str!(concat!(
                env!("CORE_MATH_SRC"),
                "/src/binary64/tanpi/tanpi.wc"
            ))),
            super::cr_tanpi,
            core_math::tanpi,
            "tanpi",
        );
    }
}
