#[cfg(test)]
use std::ops::Deref;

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

#[cfg(test)]
pub fn samples_f32() -> impl Deref<Target = [f32]> + IntoIterator<Item = f32> {
    let mut xs: Vec<f32> = Vec::new();

    range_around_f32(0.0, f32::MANTISSA_DIGITS, &mut xs);
    xs.push(-0.0);

    for c in [
        1.0,
        std::f32::consts::E,
        std::f32::consts::FRAC_PI_2,
        std::f32::consts::PI,
        std::f32::consts::SQRT_2,
        std::f32::consts::TAU,
    ] {
        range_around_f32(c, f32::MANTISSA_DIGITS, &mut xs);
        range_around_f32(-c, f32::MANTISSA_DIGITS, &mut xs);
    }

    xs.extend([
        f32::EPSILON,
        -f32::EPSILON,
        f32::INFINITY,
        -f32::INFINITY,
        f32::MAX,
        f32::MIN,
        f32::MIN_POSITIVE,
        -f32::MIN_POSITIVE,
        f32::NAN,
        -f32::NAN,
    ]);

    xs
}

#[cfg(test)]
pub fn samples_f64() -> impl Deref<Target = [f64]> + IntoIterator<Item = f64> {
    let mut xs: Vec<f64> = Vec::new();

    range_around_f64(0.0, f64::MANTISSA_DIGITS, &mut xs);
    xs.push(-0.0);

    for c in [
        1.0,
        std::f64::consts::E,
        std::f64::consts::FRAC_PI_2,
        std::f64::consts::PI,
        std::f64::consts::SQRT_2,
        std::f64::consts::TAU,
    ] {
        range_around_f64(c, f64::MANTISSA_DIGITS, &mut xs);
        range_around_f64(-c, f64::MANTISSA_DIGITS, &mut xs);
    }

    xs.extend([
        f64::EPSILON,
        -f64::EPSILON,
        f64::INFINITY,
        -f64::INFINITY,
        f64::MAX,
        f64::MIN,
        f64::MIN_POSITIVE,
        -f64::MIN_POSITIVE,
        f64::NAN,
        -f64::NAN,
    ]);

    xs
}

#[cfg(test)]
fn range_around_f32(x: f32, n: u32, out: &mut Vec<f32>) {
    let spacing_up = x.next_up() - x;
    for i in 0..n {
        out.push(f32::mul_add(spacing_up, i as f32, x));
    }

    let spacing_down = x.next_down() - x;
    for i in 0..n {
        out.push(f32::mul_add(spacing_down, i as f32, x));
    }
}

#[cfg(test)]
fn range_around_f64(x: f64, n: u32, out: &mut Vec<f64>) {
    let spacing_up = x.next_up() - x;
    for i in 0..n {
        out.push(f64::mul_add(spacing_up, f64::from(i), x));
    }

    let spacing_down = x.next_down() - x;
    for i in 0..n {
        out.push(f64::mul_add(spacing_down, f64::from(i), x));
    }
}
