// Correctly-rounded Euclidean distance function (hypot) for binary64 values.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/a0fce681ad2f73dcf4876a375ada09e0519dbf70/src/binary64/hypot/hypot.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const fn get_flags() {
    let flag: () = ();
    return flag;
}
const fn set_flags(flag: ()) {}
fn fasttwosum(x: f64, y: f64, e: &mut f64) -> f64 {
    let mut s: f64 = 0.0_f64;
    s = (x) + (y);
    let mut z: f64 = 0.0_f64;
    z = (s) - (x);
    *e = (y) - (z);
    return s;
}
fn as_hypot_denorm(mut a: u64, mut b: u64, flag: ()) -> f64 {
    let mut af: f64 = 0.0_f64;
    af = (u64::cast_signed(a)) as f64;
    let mut bf: f64 = 0.0_f64;
    bf = (u64::cast_signed(b)) as f64;
    let mut underflow: i32 = 0_i32;
    underflow = 0_i32;
    a <<= 1_u64;
    b <<= 1_u64;
    let mut rm: u64 = 0_u64;
    rm = (f64::sqrt(((af) * (af)) + ((bf) * (bf)))) as u64;
    let mut tm: i64 = 0_i64;
    tm = u64::cast_signed((rm) << (1_u64));
    let mut D: i64 = 0_i64;
    D = u64::cast_signed(u64::wrapping_sub(
        u64::wrapping_add(u64::wrapping_mul(a, a), u64::wrapping_mul(b, b)),
        u64::wrapping_mul(i64::cast_unsigned(tm), i64::cast_unsigned(tm)),
    ));
    while (D) > ((2_i64) * (tm)) {
        D -= ((2_i64) * (tm)) + (1_i64);
        tm += 1_i64;
    }
    while (D) < (0_i64) {
        D += ((2_i64) * (tm)) - (1_i64);
        tm -= 1_i64;
    }
    if (D) == (0_i64) {
        let _: () = set_flags(flag);
    }
    let mut rb: i32 = 0_i32;
    rb = ((tm) & (1_i64)) as i32;
    let mut rb2: i32 = 0_i32;
    rb2 = i32::from((D) >= (tm));
    let mut sb: i32 = 0_i32;
    sb = i32::from((D) != (0_i64));
    rm = i64::cast_unsigned((tm) >> (1_i64));
    underflow = i32::from((rm) < (4503599627370496_u64));
    if crate::utils::likely((sb) != (0_i32)) {
        let mut op: f64 = 0.0_f64;
        op = 1.0_f64;
        let mut om: f64 = 0.0_f64;
        om = 1.0_f64;
        if crate::utils::likely((op) == (om)) {
            rm = u64::wrapping_add(rm, (rb) as u64);
            if (((rm) >> (52_u64)) != (0_u64)) && ((rb2) != (0_i32)) {
                underflow = 0_i32;
            }
        } else {
            if (op) > (1.0_f64) {
                rm = u64::wrapping_add(rm, 1_u64);
                if (((rm) >> (52_u64)) != (0_u64)) && (((tm) & (1_i64)) != (0_i64)) {
                    underflow = 0_i32;
                }
            }
        }
        if (underflow) != (0_i32) {
            let mut trig_uf: f64 = 0.0_f64;
            trig_uf = 2.2250738585072014e-308_f64;
            trig_uf = (trig_uf) * (trig_uf);
        }
    }
    let mut xi: f64 = 0.0_f64;
    xi = f64::from_bits(rm);
    return xi;
}
fn as_hypot_hard(x: f64, y: f64, flag: ()) -> f64 {
    let mut op: f64 = 0.0_f64;
    op = 1.0_f64;
    let mut om: f64 = 0.0_f64;
    om = 1.0_f64;
    let mut xi: f64 = 0.0_f64;
    xi = x;
    let mut yi: f64 = 0.0_f64;
    yi = y;
    let mut bm: u64 = 0_u64;
    bm = ((f64::to_bits(xi)) & (4503599627370495_u64)) | (4503599627370496_u64);
    let mut lm: u64 = 0_u64;
    lm = ((f64::to_bits(yi)) & (4503599627370495_u64)) | (4503599627370496_u64);
    let mut be: i32 = 0_i32;
    be = ((f64::to_bits(xi)) >> (52_u64)) as i32;
    let mut le: i32 = 0_i32;
    le = ((f64::to_bits(yi)) >> (52_u64)) as i32;
    let mut ri: f64 = 0.0_f64;
    ri = f64::sqrt(((x) * (x)) + ((y) * (y)));
    let mut bs: i32 = 0_i32;
    bs = 2_i32;
    let mut rm: u64 = 0_u64;
    rm = (f64::to_bits(ri)) & (4503599627370495_u64);
    let mut re: i32 = 0_i32;
    re = (u64::wrapping_sub((f64::to_bits(ri)) >> (52_u64), 1023_u64)) as i32;
    rm |= 4503599627370496_u64;
    {
        let mut i: i32 = 0_i32;
        i = 0_i32;
        while (i) < (3_i32) {
            {
                if crate::utils::likely((rm) == (4503599627370496_u64)) {
                    rm = 9007199254740991_u64;
                    re -= 1_i32;
                } else {
                    rm = u64::wrapping_sub(rm, 1_u64);
                }
            }
            i += 1_i32;
        }
    }
    bm <<= (bs) as u64;
    let mut m2: u64 = 0_u64;
    m2 = u64::wrapping_mul(bm, bm);
    let mut de: i32 = 0_i32;
    de = (be) - (le);
    let mut ls: i32 = 0_i32;
    ls = (bs) - (de);
    if crate::utils::likely((ls) >= (0_i32)) {
        lm <<= (ls) as u64;
        m2 = u64::wrapping_add(m2, u64::wrapping_mul(lm, lm));
    } else {
        let mut lm2: u128 = 0_u128;
        lm2 = u128::wrapping_mul(u128::from(lm), u128::from(lm));
        ls *= 2_i32;
        m2 = u64::wrapping_add(m2, ((lm2) >> ((-(ls)) as u128)) as u64);
        m2 |= u64::from(((lm2) << (((128_i32) + (ls)) as u128)) != (0_u128));
    }
    let mut k: i32 = 0_i32;
    k = (bs) + (re);
    let mut D: i64 = 0_i64;
    loop {
        rm = u64::wrapping_add(
            rm,
            ((1_i32) + (i32::from((rm) >= (9007199254740992_u64)))) as u64,
        );
        let mut tm: u64 = 0_u64;
        tm = (rm) << ((k) as u64);
        let mut rm2: u64 = 0_u64;
        rm2 = u64::wrapping_mul(tm, tm);
        D = u64::cast_signed(u64::wrapping_sub(m2, rm2));
        if (D) <= (0_i64) {
            break;
        }
    }
    if (D) == (0_i64) {
        let _: () = set_flags(flag);
    } else {
        if crate::utils::likely((op) == (om)) {
            let mut tm: u64 = 0_u64;
            tm = u64::wrapping_sub(
                (rm) << ((k) as u64),
                ((1_i32) << ((k) - (i32::from((rm) <= (9007199254740992_u64))))) as u64,
            );
            D = u64::cast_signed(u64::wrapping_sub(m2, u64::wrapping_mul(tm, tm)));
            if crate::utils::likely((D) != (0_i64)) {
                rm = u64::wrapping_add(rm, i64::cast_unsigned((D) >> (63_i64)));
            } else {
                rm = u64::wrapping_sub(
                    rm,
                    (rm) & (((1_i32) << ((1_i32) - (i32::from((rm) <= (9007199254740992_u64)))))
                        as u64),
                );
            }
        } else {
            rm = u64::wrapping_sub(
                rm,
                ((i32::from((op) == (1.0_f64))) << (i32::from((rm) > (9007199254740992_u64))))
                    as u64,
            );
        }
    }
    if (rm) >= (9007199254740992_u64) {
        rm >>= 1_u64;
        re += 1_i32;
    }
    let mut e: i64 = 0_i64;
    e = i64::from(((be) - (1_i32)) + (re));
    xi = f64::from_bits(i64::cast_unsigned(
        ((e) << (52_i64)) + (u64::cast_signed(rm)),
    ));
    return xi;
}
fn as_hypot_overflow() -> f64 {
    let mut z: f64 = 0.0_f64;
    z = 1.7976931348623157e308_f64;
    let mut f: f64 = 0.0_f64;
    f = (z) + (z);
    return f;
}
/// Correctly-rounded Euclidean distance function (hypot) for binary64 values.
#[must_use]
pub fn cr_hypot(mut x: f64, mut y: f64) -> f64 {
    let mut flag: () = ();
    flag = get_flags();
    let mut xi: f64 = 0.0_f64;
    xi = x;
    let mut yi: f64 = 0.0_f64;
    yi = y;
    let mut emsk: u64 = 0_u64;
    emsk = 9218868437227405312_u64;
    let mut ex: u64 = 0_u64;
    ex = (f64::to_bits(xi)) & (emsk);
    let mut ey: u64 = 0_u64;
    ey = (f64::to_bits(yi)) & (emsk);
    x = f64::abs(x);
    y = f64::abs(y);
    if crate::utils::unlikely(((ex) == (emsk)) || ((ey) == (emsk))) {
        let mut wx: u64 = 0_u64;
        wx = (f64::to_bits(xi)) << (1_u64);
        let mut wy: u64 = 0_u64;
        wy = (f64::to_bits(yi)) << (1_u64);
        let mut wm: u64 = 0_u64;
        wm = (emsk) << (1_u64);
        let mut ninf: i32 = 0_i32;
        ninf = i32::from(((wx) == (wm)) ^ ((wy) == (wm)));
        let mut nqnn: i32 = 0_i32;
        nqnn = i32::from((((wx) >> (52_u64)) == (4095_u64)) ^ (((wy) >> (52_u64)) == (4095_u64)));
        if ((ninf) != (0_i32)) && ((nqnn) != (0_i32)) {
            return if (wx) == (wm) { (x) * (x) } else { (y) * (y) };
        }
        return (x) + (y);
    }
    let mut u: f64 = 0.0_f64;
    u = if (x) > (y) { x } else { y };
    let mut v: f64 = 0.0_f64;
    v = if (x) > (y) { y } else { x };
    let mut xd: f64 = 0.0_f64;
    xd = u;
    let mut yd: f64 = 0.0_f64;
    yd = v;
    ey = f64::to_bits(yd);
    if crate::utils::unlikely(((ey) >> (52_u64)) == (0_u64)) {
        if (ey) == (0_u64) {
            return xd;
        }
        ex = f64::to_bits(xd);
        if crate::utils::unlikely(((ex) >> (52_u64)) == (0_u64)) {
            return as_hypot_denorm(ex, ey, flag);
        }
        let mut nz: i32 = 0_i32;
        nz = u32::cast_signed(u64::leading_zeros(ey));
        ey <<= ((nz) - (11_i32)) as u64;
        ey &= 4503599627370495_u64;
        ey = u64::wrapping_sub(
            ey,
            i64::cast_unsigned(((i64::from(nz)) - (12_i64)) << (52_i64)),
        );
        let mut t: f64 = 0.0_f64;
        t = f64::from_bits(ey);
        yd = t;
    }
    let mut de: u64 = 0_u64;
    de = u64::wrapping_sub(f64::to_bits(xd), f64::to_bits(yd));
    if crate::utils::unlikely((de) > (121597189939003392_u64)) {
        let mut r: f64 = 0.0_f64;
        r = f64::mul_add(7.450580596923828e-9_f64, v, u);
        return r;
    }
    let mut off: i64 = 0_i64;
    off = u64::cast_signed(u64::wrapping_sub(
        4607182418800017408_u64,
        (f64::to_bits(xd)) & (emsk),
    ));
    xd = f64::from_bits(u64::wrapping_add(f64::to_bits(xd), i64::cast_unsigned(off)));
    yd = f64::from_bits(u64::wrapping_add(f64::to_bits(yd), i64::cast_unsigned(off)));
    x = xd;
    y = yd;
    let mut x2: f64 = 0.0_f64;
    x2 = (x) * (x);
    let mut dx2: f64 = 0.0_f64;
    dx2 = f64::mul_add(x, x, -(x2));
    let mut y2: f64 = 0.0_f64;
    y2 = (y) * (y);
    let mut dy2: f64 = 0.0_f64;
    dy2 = f64::mul_add(y, y, -(y2));
    let mut r2: f64 = 0.0_f64;
    r2 = (x2) + (y2);
    let mut ir2: f64 = 0.0_f64;
    ir2 = (0.5_f64) / (r2);
    let mut dr2: f64 = 0.0_f64;
    dr2 = (((x2) - (r2)) + (y2)) + ((dx2) + (dy2));
    let mut th: f64 = 0.0_f64;
    th = f64::sqrt(r2);
    let mut rsqrt: f64 = 0.0_f64;
    rsqrt = (th) * (ir2);
    let mut dz: f64 = 0.0_f64;
    dz = (dr2) - (f64::mul_add(th, th, -(r2)));
    let mut tl: f64 = 0.0_f64;
    tl = (rsqrt) * (dz);
    th = fasttwosum(th, tl, &mut tl);
    let mut thd: f64 = 0.0_f64;
    thd = th;
    let mut tld: f64 = 0.0_f64;
    tld = f64::abs(tl);
    ex = f64::to_bits(thd);
    ey = f64::to_bits(tld);
    ex &= 9218868437227405312_u64;
    let mut aidr: u64 = 0_u64;
    aidr = u64::wrapping_sub(u64::wrapping_add(ey, 4602678819172646912_u64), ex);
    let mut mid: u64 = 0_u64;
    mid = (u64::wrapping_add(u64::wrapping_sub(aidr, 4363988038922010624_u64), 16_u64)) >> (5_u64);
    let mut midm: u64 = 0_u64;
    midm = (u64::wrapping_add(u64::wrapping_sub(aidr, 4359484439294640128_u64), 16_u64)) >> (5_u64);
    if crate::utils::unlikely(
        ((((mid) == (0_u64)) || ((midm) == (0_u64))) || ((aidr) < (4156822456062967808_u64)))
            || ((aidr) > (4368491638549380992_u64)),
    ) {
        thd = as_hypot_hard(x, y, flag);
    }
    thd = f64::from_bits(u64::wrapping_sub(
        f64::to_bits(thd),
        i64::cast_unsigned(off),
    ));
    if crate::utils::unlikely((f64::to_bits(thd)) >= (9218868437227405312_u64)) {
        return as_hypot_overflow();
    }
    return thd;
}
#[cfg(test)]
mod tests {
    #[test]
    fn sample() {
        let xs = crate::utils::samples_f64();
        crate::utils::check_binary_f64(
            itertools::Itertools::cartesian_product(xs.iter().copied(), xs.iter().copied()),
            super::cr_hypot,
            core_math::hypot,
            "hypot",
        );
    }

    #[test]
    fn worst_cases() {
        crate::utils::check_binary_f64(
            crate::utils::parse_worst_cases_binary_f64(include_str!(concat!(
                env!("CORE_MATH_SRC"),
                "/src/binary64/hypot/hypot.wc"
            ))),
            super::cr_hypot,
            core_math::hypot,
            "hypot",
        );
    }
}
