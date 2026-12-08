#[cfg(test)]
use std::ops::Deref;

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

#[cfg(feature = "f16")]
#[cfg(test)]
pub fn check_unary_f16(
    xs: impl IntoIterator<Item = f16>,
    ours: impl Fn(f16) -> f16,
    reference: impl Fn(f16) -> f16,
    name: &str,
) {
    for x in xs {
        let b = x.to_bits();
        let y1 = ours(x);
        let y2 = reference(x);
        assert!(
            (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
            "{name}f16({x} @ {b:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
            y1b = y1.to_bits(),
            y2b = y2.to_bits()
        );
    }
}

#[cfg(feature = "f16")]
#[cfg(test)]
pub fn check_unary_binary_f16(
    xs: impl IntoIterator<Item = f16>,
    ours: impl Fn(f16) -> (f16, f16),
    reference: impl Fn(f16) -> (f16, f16),
    name: &str,
) {
    for x in xs {
        let b = x.to_bits();
        let (y11, y12) = ours(x);
        let (y21, y22) = reference(x);
        assert!(
            (y11.to_bits() == y21.to_bits()) || (y11.is_nan() && y21.is_nan()),
            "{name}f16({x} @ {b:#04x}).0 = ({y11} @ {y11b:#04x}) vs ({y21} @ {y21b:#04x})",
            y11b = y11.to_bits(),
            y21b = y21.to_bits()
        );
        assert!(
            (y12.to_bits() == y22.to_bits()) || (y12.is_nan() && y22.is_nan()),
            "{name}f16({x} @ {b:#04x}).1 = ({y12} @ {y12b:#04x}) vs ({y22} @ {y22b:#04x})",
            y12b = y12.to_bits(),
            y22b = y22.to_bits()
        );
    }
}

#[cfg(feature = "f16")]
#[cfg(test)]
pub fn check_unary_binary_f16_i32(
    xs: impl IntoIterator<Item = f16>,
    ours: impl Fn(f16) -> (f16, i32),
    reference: impl Fn(f16) -> (f16, i32),
    name: &str,
) {
    for x in xs {
        let b = x.to_bits();
        let (y11, y12) = ours(x);
        let (y21, y22) = reference(x);
        assert!(
            (y11.to_bits() == y21.to_bits()) || (y11.is_nan() && y21.is_nan()),
            "{name}f16({x} @ {b:#04x}).0 = ({y11} @ {y11b:#04x}) vs ({y21} @ {y21b:#04x})",
            y11b = y11.to_bits(),
            y21b = y21.to_bits()
        );
        assert_eq!(y12, y22, "{name}f16({x} @ {b:#04x}).1 = ({y12}) vs ({y22})");
    }
}

#[cfg(feature = "f16")]
#[cfg(test)]
pub fn check_binary_f16(
    xs: impl IntoIterator<Item = (f16, f16)>,
    ours: impl Fn(f16, f16) -> f16,
    reference: impl Fn(f16, f16) -> f16,
    name: &str,
) {
    for (x1, x2) in xs {
        let b1 = x1.to_bits();
        let b2 = x2.to_bits();
        let y1 = ours(x1, x2);
        let y2 = reference(x1, x2);
        assert!(
            (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
            "{name}f16({x1} @ {b1:#04x}, {x2} @ {b2:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
            y1b = y1.to_bits(),
            y2b = y2.to_bits()
        );
    }
}

#[cfg(test)]
pub fn check_unary_f32(
    xs: impl IntoIterator<Item = f32>,
    ours: impl Fn(f32) -> f32,
    reference: impl Fn(f32) -> f32,
    name: &str,
) {
    for x in xs {
        let b = x.to_bits();
        let y1 = ours(x);
        let y2 = reference(x);
        assert!(
            (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
            "{name}f({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
            y1b = y1.to_bits(),
            y2b = y2.to_bits()
        );
    }
}

#[cfg(test)]
pub fn check_binary_f32(
    xs: impl IntoIterator<Item = (f32, f32)>,
    ours: impl Fn(f32, f32) -> f32,
    reference: impl Fn(f32, f32) -> f32,
    name: &str,
) {
    for (x1, x2) in xs {
        let b1 = x1.to_bits();
        let b2 = x2.to_bits();
        let y1 = ours(x1, x2);
        let y2 = reference(x1, x2);
        assert!(
            (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
            "{name}f({x1} @ {b1:#08x}, {x2} @ {b2:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
            y1b = y1.to_bits(),
            y2b = y2.to_bits()
        );
    }
}

#[cfg(test)]
pub fn check_unary_f64(
    xs: impl IntoIterator<Item = f64>,
    ours: impl Fn(f64) -> f64,
    reference: impl Fn(f64) -> f64,
    name: &str,
) {
    for x in xs {
        let b = x.to_bits();
        let y1 = ours(x);
        let y2 = reference(x);
        assert!(
            (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
            "{name}({x} @ {b:#016x}) = ({y1} @ {y1b:#016x}) vs ({y2} @ {y2b:#016x})",
            y1b = y1.to_bits(),
            y2b = y2.to_bits()
        );
    }
}

#[cfg(test)]
pub fn check_binary_f64(
    xs: impl IntoIterator<Item = (f64, f64)>,
    ours: impl Fn(f64, f64) -> f64,
    reference: impl Fn(f64, f64) -> f64,
    name: &str,
) {
    for (x1, x2) in xs {
        let b1 = x1.to_bits();
        let b2 = x2.to_bits();
        let y1 = ours(x1, x2);
        let y2 = reference(x1, x2);
        assert!(
            (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
            "{name}({x1} @ {b1:#016x}, {x2} @ {b2:#016x}) = ({y1} @ {y1b:#016x}) vs ({y2} @ {y2b:#016x})",
            y1b = y1.to_bits(),
            y2b = y2.to_bits()
        );
    }
}

#[cfg(test)]
fn parse_f32(src: &str) -> f32 {
    let src = match src.split_once('#') {
        Some((src, _)) => src,
        None => src,
    }
    .trim();

    // FIXME: some extra info is not commented out
    let src = match src.split_once(' ') {
        Some((src, _)) => src,
        None => src,
    }
    .trim();

    match src {
        "snan" | "+snan" => f32::from_bits(0x7f800001),
        "-snan" => f32::from_bits(0xff800001),
        "0x0" | "+0x0" => 0.0,
        "-0x0" => -0.0,
        src if src.starts_with("0x") | src.starts_with("-0x") | src.starts_with("+0x") => {
            let src = src.strip_suffix('f').unwrap_or(src);
            match libm::support::hex_float::parse_any(src, 32, 23, libm::support::Round::Nearest) {
                Ok((bits, libm::support::Status::OK)) => f32::from_bits(bits as u32),
                Ok((bits, status)) if status.inexact() => {
                    let value = f32::from_bits(bits as u32);
                    eprintln!(
                        "warning: {src} is too precise for f32, rounded to {value:x}",
                        value = libm::support::Hexf(value)
                    );
                    value
                }
                parsed => unreachable!("{src:?} -> {parsed:?}"),
            }
        }
        src => src.parse().unwrap(),
    }
}

#[cfg(test)]
pub fn parse_worst_cases_binary_f32(src: &str) -> impl IntoIterator<Item = (f32, f32)> {
    let mut xs = Vec::new();

    for line in src.lines() {
        if line.starts_with('#') {
            continue;
        }

        let Some((x1, x2)) = line.split_once(',') else {
            panic!("{line:?}");
        };

        xs.push((parse_f32(x1), parse_f32(x2)));
    }

    xs
}

#[cfg(test)]
fn parse_f64(src: &str) -> f64 {
    let src = match src.split_once('#') {
        Some((src, _)) => src,
        None => src,
    }
    .trim();

    // FIXME: some extra info is not commented out
    let src = match src.split_once(' ') {
        Some((src, _)) => src,
        None => src,
    }
    .trim();

    match src {
        "snan" | "+snan" => f64::from_bits(0x7ff4000000000000),
        "-snan" => f64::from_bits(0xfff4000000000000),
        "0x0" | "+0x0" => 0.0,
        "-0x0" => -0.0,
        src if src.starts_with("0x") | src.starts_with("-0x") | src.starts_with("+0x") => {
            match libm::support::hex_float::parse_any(src, 64, 52, libm::support::Round::Nearest) {
                Ok((bits, libm::support::Status::OK)) => f64::from_bits(bits as u64),
                Ok((bits, status)) if status.inexact() => {
                    let value = f64::from_bits(bits as u64);
                    eprintln!(
                        "warning: {src} is too precise for f64, rounded to {value:x}",
                        value = libm::support::Hexf(value)
                    );
                    value
                }
                parsed => unreachable!("{src:?} -> {parsed:?}"),
            }
        }
        src => src.parse().unwrap(),
    }
}

#[cfg(test)]
pub fn parse_worst_cases_unary_f64(src: &str) -> impl IntoIterator<Item = f64> {
    let mut xs = Vec::new();

    for line in src.lines() {
        if line.starts_with('#') {
            continue;
        }

        xs.push(parse_f64(line));
    }

    xs
}

#[cfg(test)]
pub fn parse_worst_cases_binary_f64(src: &str) -> impl IntoIterator<Item = (f64, f64)> {
    let mut xs = Vec::new();

    for line in src.lines() {
        if line.starts_with('#') {
            continue;
        }

        let Some((x1, x2)) = line.split_once(',') else {
            panic!("{line:?}");
        };

        xs.push((parse_f64(x1), parse_f64(x2)));
    }

    xs
}
