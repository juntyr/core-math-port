#[expect(clippy::inline_always)]
#[inline(always)]
pub const fn likely(b: bool) -> bool {
    #[cfg(feature = "likely")]
    {
        core::hint::likely(b)
    }
    #[cfg(not(feature = "likely"))]
    {
        b
    }
}

#[expect(clippy::inline_always)]
#[inline(always)]
pub const fn unlikely(b: bool) -> bool {
    #[cfg(feature = "likely")]
    {
        core::hint::unlikely(b)
    }
    #[cfg(not(feature = "likely"))]
    {
        b
    }
}

// Adopted from
// - https://rust-lang.github.io/packed_simd/src/libm/math/scalbn.rs.html
// - https://github.com/rust-lang/compiler-builtins/blob/099953f8e944dd1aac83a1f0b5f7d07624fdc6c7/libm/src/math/generic/scalbn.rs
pub fn ldexp(x: f64, mut n: i32) -> f64 {
    let x1p1023 = f64::from_bits(0x7fe0000000000000); // 0x1p1023 === 2 ^ 1023
    let x1p53 = f64::from_bits(0x4340000000000000); // 0x1p53 === 2 ^ 53
    let x1p_1022 = f64::from_bits(0x0010000000000000); // 0x1p-1022 === 2 ^ (-1022)

    let mut y = x;

    if n > 1023 {
        y *= x1p1023;
        n -= 1023;
        if n > 1023 {
            y *= x1p1023;
            n -= 1023;
            if n > 1023 {
                n = 1023;
            }
        }
    } else if n < -1022 {
        /* make sure final n < -53 to avoid double
        rounding in the subnormal range */
        y *= x1p_1022 * x1p53;
        n += 1022 - 53;
        if n < -1022 {
            y *= x1p_1022 * x1p53;
            n += 1022 - 53;
            if n < -1022 {
                n = -1022;
            }
        }
    }
    y * f64::from_bits(((0x3ff + n) as u64) << 52)
}
