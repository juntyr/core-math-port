// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/b9ba9cb981822af418b95611d8e2d02d09edbb9c/src/binary32/compound/compoundf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const INV: &[f64; 46] = &[
    1.40625_f64,
    1.375_f64,
    1.34375_f64,
    1.3125_f64,
    1.296875_f64,
    1.265625_f64,
    1.25_f64,
    1.21875_f64,
    1.203125_f64,
    1.171875_f64,
    1.15625_f64,
    1.125_f64,
    1.109375_f64,
    1.09375_f64,
    1.078125_f64,
    1.0625_f64,
    1.046875_f64,
    1.03125_f64,
    1.0_f64,
    1.0_f64,
    0.9765625_f64,
    0.9609375_f64,
    0.9453125_f64,
    0.9375_f64,
    0.921875_f64,
    0.90625_f64,
    0.89453125_f64,
    0.8828125_f64,
    0.87109375_f64,
    0.859375_f64,
    0.84765625_f64,
    0.8359375_f64,
    0.828125_f64,
    0.81640625_f64,
    0.8046875_f64,
    0.796875_f64,
    0.78515625_f64,
    0.7734375_f64,
    0.765625_f64,
    0.7578125_f64,
    0.75_f64,
    0.7421875_f64,
    0.73046875_f64,
    0.72265625_f64,
    0.71484375_f64,
    0.70703125_f64,
];
const LOG2INV: &[[f64; 2]; 46] = &[
    [-0.4918530963296747_f64, 1.0820682119194486e-17_f64],
    [-0.45943161863729726_f64, 3.8053583859449705e-19_f64],
    [-0.42626475470209796_f64, 1.9932012137193316e-17_f64],
    [-0.3923174227787603_f64, 1.6328502208352762e-17_f64],
    [-0.37503943134692475_f64, -1.099000777384843e-17_f64],
    [-0.33985000288462475_f64, 2.0897960245560436e-17_f64],
    [-0.32192809488736235_f64, 3.717019964142682e-19_f64],
    [-0.28540221886224837_f64, 2.726283638197372e-17_f64],
    [-0.2667865406949014_f64, 1.148454798555715e-17_f64],
    [-0.22881869049588088_f64, 5.967894054218645e-18_f64],
    [-0.20945336562894978_f64, 1.747801539116594e-18_f64],
    [-0.16992500144231237_f64, 1.0448980122780218e-17_f64],
    [-0.14974711950468206_f64, -3.3957331682262494e-18_f64],
    [-0.12928301694496647_f64, 1.147571414337692e-17_f64],
    [-0.10852445677816905_f64, -5.4046572138033075e-18_f64],
    [-0.0874628412503394_f64, -6.765321226991275e-18_f64],
    [-0.06608919045777244_f64, 4.130247852756734e-18_f64],
    [-0.044394119358453436_f64, -1.3338680039226223e-18_f64],
    [0.0_f64, 0.0_f64],
    [0.0_f64, 0.0_f64],
    [0.034215715337912955_f64, 1.1151059892428047e-18_f64],
    [0.057485494660760125_f64, 1.1745696149950948e-19_f64],
    [0.08113676272540549_f64, 7.610716771889941e-19_f64],
    [0.09310940439148147_f64, 5.596192057804377e-18_f64],
    [0.11735695063815874_f64, 5.45905252946375e-18_f64],
    [0.14201900487242788_f64, -4.898294009682521e-18_f64],
    [0.16079621190305607_f64, -7.518564749957147e-18_f64],
    [0.1798210375848123_f64, -7.144809625324702e-18_f64],
    [0.19910010007969528_f64, -1.3263604826229526e-17_f64],
    [0.2186402864753404_f64, 7.522378350087652e-19_f64],
    [0.2384487675555207_f64, -7.16757233710703e-18_f64],
    [0.25853301359885306_f64, -4.3007535189465375e-18_f64],
    [0.2720795454368008_f64, 2.476475356878588e-17_f64],
    [0.29264086791911725_f64, -3.485682515565736e-18_f64],
    [0.31349947281678164_f64, -2.4630201066282264e-17_f64],
    [0.3275746580285044_f64, 2.6214744450027748e-17_f64],
    [0.34894830882107136_f64, 2.32325257219613e-17_f64],
    [0.37064337992039037_f64, 1.0829515961374715e-17_f64],
    [0.38529015588479176_f64, 2.2208024293925304e-17_f64],
    [0.4000871578128723_f64, 2.4103897311490816e-17_f64],
    [0.4150374992788438_f64, 5.224490061390109e-18_f64],
    [0.43014439166905216_f64, -3.494516357745965e-18_f64],
    [0.4531055401123633_f64, 2.1370790227232135e-17_f64],
    [0.46861853948368787_f64, 2.119503535530862e-18_f64],
    [0.4843001617159575_f64, 1.9794762178834054e-17_f64],
    [0.5001541129167947_f64, -4.028869598543938e-17_f64],
];
const EXP2_T: &[f64; 33] = &[
    -0.5_f64,
    -0.46875_f64,
    -0.4375_f64,
    -0.40625_f64,
    -0.375_f64,
    -0.34375_f64,
    -0.3125_f64,
    -0.28125_f64,
    -0.25_f64,
    -0.21875_f64,
    -0.1875_f64,
    -0.15625_f64,
    -0.125_f64,
    -0.09375_f64,
    -0.0625_f64,
    -0.03125_f64,
    0.0_f64,
    0.03125_f64,
    0.0625_f64,
    0.09375_f64,
    0.125_f64,
    0.15625_f64,
    0.1875_f64,
    0.21875_f64,
    0.25_f64,
    0.28125_f64,
    0.3125_f64,
    0.34375_f64,
    0.375_f64,
    0.40625_f64,
    0.4375_f64,
    0.46875_f64,
    0.5_f64,
];
const EXP2_U: &[[f64; 2]; 33] = &[
    [0.7071067811865476_f64, -4.833646656726457e-17_f64],
    [0.7225904034885233_f64, -1.5118790674969937e-17_f64],
    [0.7384130729697497_f64, -1.741997278446398e-17_f64],
    [0.7545822137967114_f64, -5.082276638771475e-17_f64],
    [0.7711054127039704_f64, 3.9749174048488104e-17_f64],
    [0.7879904225539432_f64, -5.068458235639152e-18_f64],
    [0.8052451659746271_f64, 1.2353596284898944e-17_f64],
    [0.8228777390769825_f64, -5.062839956837386e-17_f64],
    [0.8408964152537145_f64, 4.099505010290748e-17_f64],
    [0.859309649061239_f64, -9.256902091315555e-18_f64],
    [0.8781260801866497_f64, 1.4800703477244367e-17_f64],
    [0.8973545375015536_f64, 9.113729213956043e-18_f64],
    [0.9170040432046712_f64, 1.6415536121228136e-17_f64],
    [0.93708381705515_f64, -3.061381706502071e-17_f64],
    [0.9576032806985737_f64, -5.3099730280979813e-17_f64],
    [0.9785720620877001_f64, 4.480383895518334e-17_f64],
    [1.0_f64, 0.0_f64],
    [1.0218971486541166_f64, 5.109225028973444e-17_f64],
    [1.0442737824274138_f64, 8.551889705537965e-17_f64],
    [1.0671404006768237_f64, -7.899853966841582e-17_f64],
    [1.0905077326652577_f64, -3.046782079812471e-17_f64],
    [1.1143867425958924_f64, 1.0410278456845571e-16_f64],
    [1.1387886347566916_f64, 8.912812676025408e-17_f64],
    [1.1637248587775775_f64, 3.8292048369240935e-17_f64],
    [1.189207115002721_f64, 3.982015231465646e-17_f64],
    [1.215247359980469_f64, -7.712630692681488e-17_f64],
    [1.241857812073484_f64, 4.658027591836937e-17_f64],
    [1.2690509571917332_f64, 2.667932131342186e-18_f64],
    [1.2968395546510096_f64, 2.5382502794888315e-17_f64],
    [1.3252366431597413_f64, -2.8587312100388614e-17_f64],
    [1.3542555469368927_f64, 7.70094837980299e-17_f64],
    [1.383909881963832_f64, -6.770511658794786e-17_f64],
    [1.4142135623730951_f64, -9.667293313452913e-17_f64],
];
fn get_flag() {
    let flag: () = ();
    return flag;
}
fn set_flag(flag: ()) {}
fn is_signalingf(x: f32) -> i32 {
    let mut u: f32 = 0.0_f32;
    u = x;
    u = f32::from_bits((f32::to_bits(u)) ^ (i32::cast_unsigned(4194304_i32)));
    return i32::from(((f32::to_bits(u)) & (2147483647_u32)) > (2143289344_u32));
}
fn isint(y: f32) -> i32 {
    let mut wy: f32 = 0.0_f32;
    wy = y;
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
fn fast_two_sum(a: f64, b: f64, s: &mut f64, t: &mut f64) {
    *s = (a) + (b);
    let mut e: f64 = 0.0_f64;
    e = (*s) - (a);
    *t = (b) - (e);
}
fn a_mul(a: f64, b: f64, hi: &mut f64, lo: &mut f64) {
    *hi = (a) * (b);
    *lo = f64::mul_add(a, b, -(*hi));
}
fn s_mul(a: f64, bh: f64, bl: f64, hi: &mut f64, lo: &mut f64) {
    let _: () = a_mul(a, bh, hi, lo);
    *lo = f64::mul_add(a, bl, *lo);
}
fn d_mul(ah: f64, al: f64, bh: f64, bl: f64, hi: &mut f64, lo: &mut f64) {
    let mut s: f64 = 0.0_f64;
    let mut t: f64 = 0.0_f64;
    let _: () = a_mul(ah, bh, hi, &mut s);
    t = f64::mul_add(al, bh, s);
    *lo = f64::mul_add(ah, bl, t);
}
fn p1(z: f64) -> f64 {
    let P: &[f64; 8] = &[
        0.0_f64,
        1.4426950408889634_f64,
        -0.721347520444768_f64,
        0.4808983469640691_f64,
        -0.36067375082452474_f64,
        0.28853899226737745_f64,
        -0.24052620964966426_f64,
        0.2061866781489112_f64,
    ];
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let mut c5: f64 = 0.0_f64;
    c5 = f64::mul_add((P)[6_usize], z, (P)[5_usize]);
    let mut c3: f64 = 0.0_f64;
    c3 = f64::mul_add((P)[4_usize], z, (P)[3_usize]);
    let mut c1: f64 = 0.0_f64;
    c1 = f64::mul_add((P)[2_usize], z, (P)[1_usize]);
    let mut z4: f64 = 0.0_f64;
    z4 = (z2) * (z2);
    c5 = f64::mul_add((P)[7_usize], z2, c5);
    c1 = f64::mul_add(c3, z2, c1);
    c1 = f64::mul_add(c5, z4, c1);
    return (z) * (c1);
}
fn p2(zh: f64, zl: f64, h: &mut f64, l: &mut f64) {
    let P2: &[f64; 18] = &[
        1.4426950408889634_f64,
        2.0355273740931317e-17_f64,
        -0.7213475204444817_f64,
        -1.0177636800051583e-17_f64,
        0.4808983469629878_f64,
        2.5288808125554186e-17_f64,
        -0.36067376022224085_f64,
        -5.096856780843964e-18_f64,
        0.28853900817779266_f64,
        2.6289836446187457e-17_f64,
        -0.24044917348149364_f64,
        0.20609929155556583_f64,
        -0.180336880114796_f64,
        0.16029944899207862_f64,
        -0.14426947904986057_f64,
        0.13115406763151405_f64,
        -0.12030649210107214_f64,
        0.11105797113583867_f64,
    ];
    let mut t: f64 = 0.0_f64;
    *h = (P2)[17_usize];
    {
        let mut i: i32 = 0_i32;
        i = 12_i32;
        while (i) >= (7_i32) {
            *h = f64::mul_add(*h, zh, (P2)[((4_i32) + (i)) as usize]);
            i -= 1_i32;
        }
    }
    let _: () = s_mul(*h, zh, zl, h, l);
    let _: () = fast_two_sum((P2)[(10_i32) as usize], *h, h, &mut t);
    *l += t;
    let _: () = d_mul(*h, *l, zh, zl, h, l);
    let _: () = fast_two_sum((P2)[(8_i32) as usize], *h, h, &mut t);
    *l += (t) + ((P2)[9_usize]);
    let _: () = d_mul(*h, *l, zh, zl, h, l);
    let _: () = fast_two_sum((P2)[(6_i32) as usize], *h, h, &mut t);
    *l += (t) + ((P2)[7_usize]);
    let _: () = d_mul(*h, *l, zh, zl, h, l);
    let _: () = fast_two_sum((P2)[(4_i32) as usize], *h, h, &mut t);
    *l += (t) + ((P2)[5_usize]);
    let _: () = d_mul(*h, *l, zh, zl, h, l);
    let _: () = fast_two_sum((P2)[(2_i32) as usize], *h, h, &mut t);
    *l += (t) + ((P2)[3_usize]);
    let _: () = d_mul(*h, *l, zh, zl, h, l);
    let _: () = fast_two_sum((P2)[(0_i32) as usize], *h, h, &mut t);
    *l += (t) + ((P2)[1_usize]);
    let _: () = d_mul(*h, *l, zh, zl, h, l);
}
fn q1(z: f64) -> f64 {
    let Q: &[f64; 5] = &[
        1.0_f64,
        0.6931471805351095_f64,
        0.24022650695393627_f64,
        0.055504515574106836_f64,
        0.009618187397453178_f64,
    ];
    let mut z2: f64 = 0.0_f64;
    z2 = (z) * (z);
    let mut c3: f64 = 0.0_f64;
    c3 = f64::mul_add((Q)[4_usize], z, (Q)[3_usize]);
    let mut c0: f64 = 0.0_f64;
    c0 = f64::mul_add((Q)[1_usize], z, (Q)[0_usize]);
    let mut c2: f64 = 0.0_f64;
    c2 = f64::mul_add(c3, z, (Q)[2_usize]);
    return f64::mul_add(c2, z2, c0);
}
fn q2(h: f64, l: f64, qh: &mut f64, ql: &mut f64) {
    let Q2: &[f64; 12] = &[
        1.0_f64,
        0.6931471805599453_f64,
        2.3190455425771328e-17_f64,
        0.24022650695910072_f64,
        -9.493917425934395e-18_f64,
        0.05550410866482158_f64,
        -2.4715450854778426e-18_f64,
        0.009618129107628477_f64,
        0.0013333558146326069_f64,
        0.00015403530393530196_f64,
        1.5252789714172188e-5_f64,
        1.321548082021043e-6_f64,
    ];
    let mut h2: f64 = 0.0_f64;
    h2 = (h) * (h);
    let mut c7: f64 = 0.0_f64;
    c7 = f64::mul_add((Q2)[11_usize], h, (Q2)[10_usize]);
    let mut c5: f64 = 0.0_f64;
    c5 = f64::mul_add((Q2)[9_usize], h, (Q2)[8_usize]);
    c5 = f64::mul_add(c7, h2, c5);
    *qh = (c5) * (h);
    let _: () = fast_two_sum((Q2)[(7_i32) as usize], *qh, qh, ql);
    let mut t: f64 = 0.0_f64;
    let _: () = d_mul(*qh, *ql, h, l, qh, ql);
    let _: () = fast_two_sum((Q2)[(5_i32) as usize], *qh, qh, &mut t);
    *ql += (t) + ((Q2)[6_usize]);
    let _: () = d_mul(*qh, *ql, h, l, qh, ql);
    let _: () = fast_two_sum((Q2)[(3_i32) as usize], *qh, qh, &mut t);
    *ql += (t) + ((Q2)[4_usize]);
    let _: () = d_mul(*qh, *ql, h, l, qh, ql);
    let _: () = fast_two_sum((Q2)[(1_i32) as usize], *qh, qh, &mut t);
    *ql += (t) + ((Q2)[2_usize]);
    let _: () = d_mul(*qh, *ql, h, l, qh, ql);
    let _: () = fast_two_sum((Q2)[(0_i32) as usize], *qh, qh, &mut t);
    *ql += t;
}
fn _log2p1(x: f64) -> f64 {
    let mut u: f64 = 0.0_f64;
    u = (1.0_f64) + (x);
    let mut v: f64 = 0.0_f64;
    v = u;
    let mut m: u64 = 0_u64;
    m = (f64::to_bits(v)) & (4503599627370495_u64);
    let mut e: i64 = 0_i64;
    e = u64::cast_signed(u64::wrapping_add(
        u64::wrapping_sub((f64::to_bits(v)) >> (52_u64), 1023_u64),
        u64::from((m) >= (1865452045155277_u64)),
    ));
    v = f64::from_bits(u64::wrapping_sub(
        f64::to_bits(v),
        i64::cast_unsigned((e) * (4503599627370496_i64)),
    ));
    let mut t: f64 = 0.0_f64;
    t = v;
    v += 2.0_f64;
    let mut i: i32 = 0_i32;
    i = (u64::wrapping_sub((f64::to_bits(v)) >> (45_u64), 131117_u64)) as i32;
    let mut r: f64 = 0.0_f64;
    r = (INV)[(i) as usize];
    let mut z: f64 = 0.0_f64;
    z = f64::mul_add(r, t, -1.0_f64);
    let mut p: f64 = 0.0_f64;
    p = p1(z);
    return ((e) as f64) + (((&(LOG2INV)[(i) as usize])[0_usize]) + (p));
}
fn exp2_1(t: f64) -> f32 {
    let mut k: f64 = 0.0_f64;
    k = f64::round_ties_even(t);
    let mut r: f64 = 0.0_f64;
    r = (t) - (k);
    let mut v: f64 = 0.0_f64;
    v = (3.015625_f64) + (r);
    let mut i: i32 = 0_i32;
    i = (u64::wrapping_sub((f64::to_bits(v)) >> (46_u64), 65552_u64)) as i32;
    r -= (EXP2_T)[(i) as usize];
    v = ((&(EXP2_U)[(i) as usize])[(0_i32) as usize]) * (q1(r));
    let mut err: f64 = 0.0_f64;
    err = 5.062616992290714e-13_f64;
    v = f64::from_bits(u64::wrapping_add(
        f64::to_bits(v),
        i64::cast_unsigned(((k) as i64) * (4503599627370496_i64)),
    ));
    if ::core::hint::unlikely((v) < (1.175494350822881e-38_f64)) {
        return -1.0_f32;
    }
    err = f64::from_bits(u64::wrapping_add(
        f64::to_bits(err),
        i64::cast_unsigned(((k) as i64) * (4503599627370496_i64)),
    ));
    let mut lb: f32 = 0.0_f32;
    lb = ((v) - (err)) as f32;
    let mut rb: f32 = 0.0_f32;
    rb = ((v) + (err)) as f32;
    if (lb) != (rb) {
        return -1.0_f32;
    }
    return lb;
}
fn is_exact_or_midpoint(x: f32, y: f32, midpoint: &mut i32) -> i32 {
    let mut v: f32 = 0.0_f32;
    v = x;
    let mut w: f32 = 0.0_f32;
    w = y;
    if ::core::hint::likely(
        (((f32::to_bits(v)) << (1_u32)) != (0_u32)) && (((f32::to_bits(w)) << (16_u32)) != (0_u32)),
    ) {
        return 0_i32;
    }
    if ::core::hint::unlikely(((f32::to_bits(v)) << (1_u32)) == (0_u32)) {
        return 1_i32;
    }
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(u32::wrapping_sub(
        ((f32::to_bits(v)) << (1_u32)) >> (24_u32),
        150_u32,
    ));
    if !((-76_i32)..=30_i32).contains(&(e)) {
        return 0_i32;
    }
    let mut vd: f64 = 0.0_f64;
    vd = (1.0_f64) + (f64::from(x));
    e = (u64::wrapping_sub(((f64::to_bits(vd)) << (1_u64)) >> (53_u64), 1075_u64)) as i32;
    let xmax: &[u64; 16] = &[
        0_u64,
        16777215_u64,
        5791_u64,
        321_u64,
        75_u64,
        31_u64,
        17_u64,
        11_u64,
        7_u64,
        5_u64,
        5_u64,
        3_u64,
        3_u64,
        3_u64,
        3_u64,
        3_u64,
    ];
    if ((y) >= (0.0_f32)) && ((isint(y)) != (0_i32)) {
        let mut m: u64 = 0_u64;
        m = (f64::to_bits(vd)) & (4503599627370495_u64);
        if (e) >= (-1074_i32) {
            m |= 4503599627370496_u64;
        } else {
            e += 1_i32;
        }
        let mut t: i32 = 0_i32;
        t = u32::cast_signed(u64::trailing_zeros(m));
        m >>= (t) as u64;
        e += t;
        if ((y) == (0.0_f32)) || ((y) == (1.0_f32)) {
            *midpoint = i32::from((m) > (16777216_u64));
            return 1_i32;
        }
        if (m) == (1_u64) {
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
        my = u64::wrapping_mul(m, m);
        {
            let mut i: i32 = 0_i32;
            i = 2_i32;
            while (i) < (y_int) {
                my = u64::wrapping_mul(my, m);
                i += 1_i32;
            }
        }
        t = (64_i32) - (u32::cast_signed(u64::leading_zeros(my)));
        let mut ez: i32 = 0_i32;
        ez = ((e) * (y_int)) + (t);
        if ((ez) <= (-149_i32)) || ((128_i32) < (ez)) {
            return 0_i32;
        }
        *midpoint = i32::from((my) > (16777216_u64));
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
    let mut m: u64 = 0_u64;
    m = (f64::to_bits(vd)) & (4503599627370495_u64);
    if (e) >= (-1074_i32) {
        m |= 4503599627370496_u64;
    } else {
        e += 1_i32;
    }
    t = u32::cast_signed(u64::trailing_zeros(m));
    m >>= (t) as u64;
    e += t;
    if (y) < (0.0_f32) {
        if (m) != (1_u64) {
            return 0_i32;
        }
        t = u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(e)));
        if (-(f)) > (t) {
            return 0_i32;
        }
        let mut ez: i32 = 0_i32;
        if (e) >= (0_i32) {
            ez = u32::cast_signed(u32::wrapping_mul(
                i32::cast_unsigned(if (f) >= (0_i32) {
                    -((e) << (f))
                } else {
                    -((e) >> (-(f)))
                }),
                n,
            ));
        } else {
            ez = u32::cast_signed(u32::wrapping_mul(
                i32::cast_unsigned(if (f) >= (0_i32) {
                    (-(e)) << (f)
                } else {
                    (-(e)) >> (-(f))
                }),
                n,
            ));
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
        let mut dm: f64 = 0.0_f64;
        dm = (m) as f64;
        let mut s: f64 = 0.0_f64;
        s = f64::round(f64::sqrt(dm));
        if ((s) * (s)) != (dm) {
            return 0_i32;
        }
        m = (s) as u64;
    }
    if (m) > (1_u64) {
        if (15_u32) < (n) {
            return 0_i32;
        }
        if (m) > ((xmax)[(n) as usize]) {
            return 0_i32;
        }
    }
    let mut my: u32 = 0_u32;
    my = (m) as u32;
    let mut n0: u32 = 0_u32;
    n0 = n;
    while ({
        n0 -= 1;
        n0 + 1
    }) > (1_u32)
    {
        my = (u64::wrapping_mul(u64::from(my), m)) as u32;
    }
    t = (32_i32) - (u32::cast_signed(u32::leading_zeros(my)));
    return i32::from(
        ((-149_i32) <= ((e) * (u32::cast_signed(n))))
            && ((((e) * (u32::cast_signed(n))) + (t)) <= (128_i32)),
    );
}
fn exp2_2(mut h: f64, mut l: f64, x: f32, y: f32, exact: i32, flag: ()) -> f32 {
    if (y) == (1.0_f32) {
        let _: () = set_flag(flag);
        let mut res: f32 = 0.0_f32;
        res = (1.0_f32) + (x);
        return res;
    }
    let mut k: f64 = 0.0_f64;
    k = f64::round_ties_even(h);
    if ((k) == (0.0_f64)) && ((f64::abs(h)) <= (4.299566335638736e-8_f64)) {
        return ((1.0_f64) + ((h) * (0.5_f64))) as f32;
    }
    let mut r: f64 = 0.0_f64;
    r = (h) - (k);
    let _: () = fast_two_sum(r, l, &mut h, &mut l);
    let mut v: f64 = 0.0_f64;
    v = (3.015625_f64) + (h);
    let mut i: i32 = 0_i32;
    i = (u64::wrapping_sub((f64::to_bits(v)) >> (46_u64), 65552_u64)) as i32;
    h -= (EXP2_T)[(i) as usize];
    let _: () = fast_two_sum(h, l, &mut h, &mut l);
    let mut qh: f64 = 0.0_f64;
    let mut ql: f64 = 0.0_f64;
    let _: () = q2(h, l, &mut qh, &mut ql);
    let _: () = d_mul(
        (&(EXP2_U)[(i) as usize])[(0_i32) as usize],
        (&(EXP2_U)[(i) as usize])[(1_i32) as usize],
        qh,
        ql,
        &mut qh,
        &mut ql,
    );
    let _: () = fast_two_sum(qh, ql, &mut qh, &mut ql);
    let mut w: f64 = 0.0_f64;
    w = qh;
    if ((u64::wrapping_add(f64::to_bits(w), 1_u64)) & (268435455_u64)) <= (2_u64) {
        let Err_: &[f64; 2] = &[8.744365362193872e-26_f64, 4.861355328424485e-29_f64];
        let mut small: i32 = 0_i32;
        small = i32::from(
            (((k) == (0.0_f64)) && ((i) == (16_i32))) && ((f64::abs(h)) <= (3.814697265625e-6_f64)),
        );
        let mut err: f64 = 0.0_f64;
        err = (Err_)[(small) as usize];
        v = (qh) + ((ql) - (err));
        v = f64::from_bits(u64::wrapping_add(
            f64::to_bits(v),
            i64::cast_unsigned(((k) as i64) * (4503599627370496_i64)),
        ));
        w = (qh) + ((ql) + (err));
        w = f64::from_bits(u64::wrapping_add(
            f64::to_bits(w),
            i64::cast_unsigned(((k) as i64) * (4503599627370496_i64)),
        ));
        let mut left: f32 = 0.0_f32;
        let mut right: f32 = 0.0_f32;
        if (exact) != (0_i32) {
            let mut vtz: i32 = 0_i32;
            vtz = u32::cast_signed(u64::trailing_zeros(f64::to_bits(v)));
            let mut wtz: i32 = 0_i32;
            wtz = u32::cast_signed(u64::trailing_zeros(f64::to_bits(w)));
            let _: () = set_flag(flag);
            return (if (vtz) >= (wtz) { v } else { w }) as f32;
        }
        left = (v) as f32;
        right = (w) as f32;
        if (left) != (right) {
            eprintln!(
                "Rounding test of accurate path failed for compound({},{})",
                f64::from(x),
                f64::from(y)
            );
            eprintln!("Please report the above to core-math@inria.fr");
            unreachable!();
        }
    }
    v = (qh) + (ql);
    if ((((f64::to_bits(w)) << (36_u64)) == (0_u64)) && ((v) == (qh))) && ((ql) != (0.0_f64)) {
        v = f64::from_bits(u64::wrapping_add(
            f64::to_bits(v),
            (if (ql) > (0.0_f64) { 1_i32 } else { -(1_i32) }) as u64,
        ));
    }
    v = f64::from_bits(u64::wrapping_add(
        f64::to_bits(v),
        i64::cast_unsigned(((k) as i64) * (4503599627370496_i64)),
    ));
    let mut res: f32 = 0.0_f32;
    res = (v) as f32;
    return res;
}
fn log2p1_accurate(x: f64, h: &mut f64, l: &mut f64) {
    if (1.0_f64) >= (x) {
        if ::core::hint::likely((f64::abs(x)) >= (1.1102230246251565e-16_f64)) {
            let _: () = fast_two_sum(1.0_f64, x, h, l);
        } else {
            *h = 1.0_f64;
            *l = x;
        }
    } else {
        let _: () = fast_two_sum(x, 1.0_f64, h, l);
    }
    let mut v: f64 = 0.0_f64;
    v = *h;
    let mut m: u64 = 0_u64;
    m = (f64::to_bits(v)) & (4503599627370495_u64);
    let mut e: i64 = 0_i64;
    e = u64::cast_signed(u64::wrapping_add(
        u64::wrapping_sub((f64::to_bits(v)) >> (52_u64), 1023_u64),
        u64::from((m) >= (1865452045155277_u64)),
    ));
    let scale: &[f64; 158] = &[
        536870912.0_f64,
        268435456.0_f64,
        134217728.0_f64,
        67108864.0_f64,
        33554432.0_f64,
        16777216.0_f64,
        8388608.0_f64,
        4194304.0_f64,
        2097152.0_f64,
        1048576.0_f64,
        524288.0_f64,
        262144.0_f64,
        131072.0_f64,
        65536.0_f64,
        32768.0_f64,
        16384.0_f64,
        8192.0_f64,
        4096.0_f64,
        2048.0_f64,
        1024.0_f64,
        512.0_f64,
        256.0_f64,
        128.0_f64,
        64.0_f64,
        32.0_f64,
        16.0_f64,
        8.0_f64,
        4.0_f64,
        2.0_f64,
        1.0_f64,
        0.5_f64,
        0.25_f64,
        0.125_f64,
        0.0625_f64,
        0.03125_f64,
        0.015625_f64,
        0.0078125_f64,
        0.00390625_f64,
        0.001953125_f64,
        0.0009765625_f64,
        0.00048828125_f64,
        0.000244140625_f64,
        0.0001220703125_f64,
        6.103515625e-5_f64,
        3.0517578125e-5_f64,
        1.52587890625e-5_f64,
        7.62939453125e-6_f64,
        3.814697265625e-6_f64,
        1.9073486328125e-6_f64,
        9.5367431640625e-7_f64,
        4.76837158203125e-7_f64,
        2.384185791015625e-7_f64,
        1.1920928955078125e-7_f64,
        5.960464477539063e-8_f64,
        2.9802322387695313e-8_f64,
        1.4901161193847656e-8_f64,
        7.450580596923828e-9_f64,
        3.725290298461914e-9_f64,
        1.862645149230957e-9_f64,
        9.313225746154785e-10_f64,
        4.656612873077393e-10_f64,
        2.3283064365386963e-10_f64,
        1.1641532182693481e-10_f64,
        5.820766091346741e-11_f64,
        2.9103830456733704e-11_f64,
        1.4551915228366852e-11_f64,
        7.275957614183426e-12_f64,
        3.637978807091713e-12_f64,
        1.8189894035458565e-12_f64,
        9.094947017729282e-13_f64,
        4.547473508864641e-13_f64,
        2.2737367544323206e-13_f64,
        1.1368683772161603e-13_f64,
        5.684341886080802e-14_f64,
        2.842170943040401e-14_f64,
        1.4210854715202004e-14_f64,
        7.105427357601002e-15_f64,
        3.552713678800501e-15_f64,
        1.7763568394002505e-15_f64,
        8.881784197001252e-16_f64,
        4.440892098500626e-16_f64,
        2.220446049250313e-16_f64,
        1.1102230246251565e-16_f64,
        5.551115123125783e-17_f64,
        2.7755575615628914e-17_f64,
        1.3877787807814457e-17_f64,
        6.938893903907228e-18_f64,
        3.469446951953614e-18_f64,
        1.734723475976807e-18_f64,
        8.673617379884035e-19_f64,
        4.336808689942018e-19_f64,
        2.168404344971009e-19_f64,
        1.0842021724855044e-19_f64,
        5.421010862427522e-20_f64,
        2.710505431213761e-20_f64,
        1.3552527156068805e-20_f64,
        6.776263578034403e-21_f64,
        3.3881317890172014e-21_f64,
        1.6940658945086007e-21_f64,
        8.470329472543003e-22_f64,
        4.235164736271502e-22_f64,
        2.117582368135751e-22_f64,
        1.0587911840678754e-22_f64,
        5.293955920339377e-23_f64,
        2.6469779601696886e-23_f64,
        1.3234889800848443e-23_f64,
        6.617444900424222e-24_f64,
        3.308722450212111e-24_f64,
        1.6543612251060553e-24_f64,
        8.271806125530277e-25_f64,
        4.1359030627651384e-25_f64,
        2.0679515313825692e-25_f64,
        1.0339757656912846e-25_f64,
        5.169878828456423e-26_f64,
        2.5849394142282115e-26_f64,
        1.2924697071141057e-26_f64,
        6.462348535570529e-27_f64,
        3.2311742677852644e-27_f64,
        1.6155871338926322e-27_f64,
        8.077935669463161e-28_f64,
        4.0389678347315804e-28_f64,
        2.0194839173657902e-28_f64,
        1.0097419586828951e-28_f64,
        5.048709793414476e-29_f64,
        2.524354896707238e-29_f64,
        1.262177448353619e-29_f64,
        6.310887241768095e-30_f64,
        3.1554436208840472e-30_f64,
        1.5777218104420236e-30_f64,
        7.888609052210118e-31_f64,
        3.944304526105059e-31_f64,
        1.9721522630525295e-31_f64,
        9.860761315262648e-32_f64,
        4.930380657631324e-32_f64,
        2.465190328815662e-32_f64,
        1.232595164407831e-32_f64,
        6.162975822039155e-33_f64,
        3.0814879110195774e-33_f64,
        1.5407439555097887e-33_f64,
        7.703719777548943e-34_f64,
        3.851859888774472e-34_f64,
        1.925929944387236e-34_f64,
        9.62964972193618e-35_f64,
        4.81482486096809e-35_f64,
        2.407412430484045e-35_f64,
        1.2037062152420224e-35_f64,
        6.018531076210112e-36_f64,
        3.009265538105056e-36_f64,
        1.504632769052528e-36_f64,
        7.52316384526264e-37_f64,
        3.76158192263132e-37_f64,
        1.88079096131566e-37_f64,
        9.4039548065783e-38_f64,
        4.70197740328915e-38_f64,
        2.350988701644575e-38_f64,
        1.1754943508222875e-38_f64,
        5.877471754111438e-39_f64,
        2.938735877055719e-39_f64,
    ];
    *h *= (scale)[((e) + (29_i64)) as usize];
    *l *= (scale)[((e) + (29_i64)) as usize];
    v = (2.0_f64) + (*h);
    let mut i: i32 = 0_i32;
    i = (u64::wrapping_sub((f64::to_bits(v)) >> (45_u64), 131117_u64)) as i32;
    let mut r: f64 = 0.0_f64;
    r = (INV)[(i) as usize];
    let mut zh: f64 = 0.0_f64;
    zh = f64::mul_add(r, *h, -1.0_f64);
    let mut zl: f64 = 0.0_f64;
    zl = (r) * (*l);
    let _: () = fast_two_sum(zh, zl, &mut zh, &mut zl);
    let mut ph: f64 = 0.0_f64;
    let mut pl: f64 = 0.0_f64;
    let _: () = p2(zh, zl, &mut ph, &mut pl);
    let _: () = fast_two_sum(
        (e) as f64,
        (&(LOG2INV)[(i) as usize])[(0_i32) as usize],
        h,
        l,
    );
    *l += (&(LOG2INV)[(i) as usize])[1_usize];
    let mut t: f64 = 0.0_f64;
    let _: () = fast_two_sum(*h, ph, h, &mut t);
    *l += (t) + (pl);
}
fn accurate_path(x: f32, y: f32, exact: i32, flag: ()) -> f64 {
    let mut h: f64 = 0.0_f64;
    let mut l: f64 = 0.0_f64;
    let _: () = log2p1_accurate(f64::from(x), &mut h, &mut l);
    let _: () = s_mul(f64::from(y), h, l, &mut h, &mut l);
    return f64::from(exp2_2(h, l, x, y, exact, flag));
}
fn as_compoundf_special(x: f32, y: f32) -> f32 {
    let mut nx: f32 = 0.0_f32;
    nx = x;
    let mut ny: f32 = 0.0_f32;
    ny = y;
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(nx)) << (1_u32);
    let mut ay: u32 = 0_u32;
    ay = (f32::to_bits(ny)) << (1_u32);
    if ::core::hint::unlikely(((ax) == (0_u32)) || ((ay) == (0_u32))) {
        if (ax) == (0_u32) {
            return if (is_signalingf(y)) != (0_i32) {
                (x) + (y)
            } else {
                1.0_f32
            };
        }
        if (ay) == (0_u32) {
            if (is_signalingf(x)) != (0_i32) {
                return (x) + (y);
            }
            if (x) < (-1.0_f32) {
                return (0.0_f32) / ::core::hint::black_box(0.0_f32);
            } else {
                return 1.0_f32;
            }
        }
    }
    let mut mone: f32 = 0.0_f32;
    mone = -1.0_f32;
    if ::core::hint::unlikely((ay) >= (4278190080_u32)) {
        if (ax) > (4278190080_u32) {
            return (x) + (y);
        }
        if (ay) == (4278190080_u32) {
            if (f32::to_bits(nx)) > (f32::to_bits(mone)) {
                return (0.0_f32) / ::core::hint::black_box(0.0_f32);
            }
            let mut sy: i32 = 0_i32;
            sy = u32::cast_signed((f32::to_bits(ny)) >> (31_u32));
            if (f32::to_bits(nx)) == (f32::to_bits(mone)) {
                if (sy) == (0_i32) {
                    return 0.0_f32;
                } else {
                    return -(y);
                }
            }
            if (x) < (0.0_f32) {
                if (sy) == (0_i32) {
                    return 0.0_f32;
                } else {
                    return -(y);
                }
            }
            if (x) > (0.0_f32) {
                if (sy) != (0_i32) {
                    return 0.0_f32;
                } else {
                    return y;
                }
            }
            return 1.0_f32;
        }
        return (x) + (y);
    }
    if ::core::hint::unlikely((f32::to_bits(nx)) >= (2139095040_u32)) {
        if (ax) == (4278190080_u32) {
            if ((f32::to_bits(nx)) >> (31_u32)) != (0_u32) {
                return (0.0_f32) / ::core::hint::black_box(0.0_f32);
            }
            return if ((f32::to_bits(ny)) >> (31_u32)) != (0_u32) {
                (1.0_f32) / (x)
            } else {
                x
            };
        }
        if (ax) > (4278190080_u32) {
            return (x) + (y);
        }
        if (f32::to_bits(nx)) > (f32::to_bits(mone)) {
            return (0.0_f32) / ::core::hint::black_box(0.0_f32);
        }
        if ((f32::to_bits(ny)) >> (31_u32)) != (0_u32) {
            return (1.0_f32) / ::core::hint::black_box(0.0_f32);
        } else {
            return 0.0_f32;
        }
    }
    return 0.0_f32;
}
pub fn cr_compoundf(x: f32, y: f32) -> f32 {
    let mut mone: f32 = 0.0_f32;
    mone = -1.0_f32;
    let mut nx: f32 = 0.0_f32;
    nx = x;
    let mut ny: f32 = 0.0_f32;
    ny = y;
    if ::core::hint::unlikely((f32::to_bits(nx)) >= (f32::to_bits(mone))) {
        return as_compoundf_special(x, y);
    }
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(nx)) << (1_u32);
    let mut ay: u32 = 0_u32;
    ay = (f32::to_bits(ny)) << (1_u32);
    if ::core::hint::unlikely(
        ((((ax) == (0_u32)) || ((ax) >= (4278190080_u32))) || ((ay) == (0_u32)))
            || ((ay) >= (4278190080_u32)),
    ) {
        return as_compoundf_special(x, y);
    }
    let mut xd: f64 = 0.0_f64;
    xd = f64::from(x);
    let mut yd: f64 = 0.0_f64;
    yd = f64::from(y);
    let mut tx: f64 = 0.0_f64;
    tx = xd;
    let mut ty: f64 = 0.0_f64;
    ty = yd;
    let mut flag: () = ();
    flag = get_flag();
    let mut l: f64 = 0.0_f64;
    if ::core::hint::unlikely((ax) < (1644167168_u32)) {
        let mut t: f64 = 0.0_f64;
        t = (xd) - (((xd) * (xd)) * (0.5_f64));
        l = (1.4426950408889634_f64) * (t);
    } else {
        l = _log2p1(tx);
    }
    let mut t: f64 = 0.0_f64;
    t = (l) * (ty);
    if ::core::hint::unlikely(((f64::to_bits(t)) << (1_u64)) >= (9277415232383221760_u64)) {
        if (f64::to_bits(t)) >= (13862853709232340992_u64) {
            return 0.0_f32;
        } else {
            if ((f64::to_bits(t)) >> (63_u64)) == (0_u64) {
                return f32::INFINITY;
            }
        }
    }
    if ::core::hint::unlikely(((f64::to_bits(t)) << (1_u64)) <= (8993172298867517874_u64)) {
        return if ((f64::to_bits(t)) >> (63_u64)) != (0_u64) {
            1.0_f32
        } else {
            1.0_f32
        };
    }
    let mut midpoint: i32 = 0_i32;
    midpoint = 0_i32;
    let mut exact: i32 = 0_i32;
    exact = is_exact_or_midpoint(x, y, &mut midpoint);
    let mut res: f32 = 0.0_f32;
    res = exp2_1(t);
    if ::core::hint::likely((res) != (-1.0_f32)) {
        if ((exact) != (0_i32)) && ((midpoint) == (0_i32)) {
            let _: () = set_flag(flag);
        }
        return res;
    }
    let _: () = set_flag(flag);
    return (accurate_path(x, y, exact, flag)) as f32;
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
                let y1 = super::cr_compoundf(x1, x2);
                let y2 = core_math::compoundf(x1, x2);
                assert!(
                    (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                    "compoundf({x1} @ {b1:#08x}, {x2} @ {b2:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                    y1b = y1.to_bits(),
                    y2b = y2.to_bits()
                );
            }
        }
    }
}
