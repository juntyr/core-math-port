use std::ops::Deref;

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

fn parse_f64(src: &str) -> f64 {
    let src = match src.split_once('#') {
        Some((src, _)) => src,
        None => src,
    }
    .trim();

    match src {
        "snan" | "+snan" => f64::from_bits(0x7ff4_0000_0000_0000),
        "-snan" => f64::from_bits(0xfff4_0000_0000_0000),
        "0x0" | "+0x0" => 0.0,
        "-0x0" => -0.0,
        src if src.starts_with("0x") | src.starts_with("-0x") | src.starts_with("+0x") => {
            match libm::support::hex_float::parse_any(src, 64, 52, libm::support::Round::Nearest) {
                #[expect(clippy::cast_possible_truncation)]
                Ok((bits, libm::support::Status::OK)) => f64::from_bits(bits as u64),
                Ok((bits, status)) if status.inexact() => {
                    #[expect(clippy::cast_possible_truncation)]
                    let value = f64::from_bits(bits as u64);
                    eprintln!(
                        "warning: {src} is too precise for f64, rounded to {value:x}",
                        value = libm::support::Hexf(value)
                    );
                    value
                }
                #[expect(clippy::unreachable)]
                parsed => unreachable!("{src:?} -> {parsed:?}"),
            }
        }
        #[expect(clippy::unwrap_used)]
        src => src.parse().unwrap(),
    }
}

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

pub fn parse_worst_cases_binary_f64(src: &str) -> impl IntoIterator<Item = (f64, f64)> {
    let mut xs = Vec::new();

    for line in src.lines() {
        if line.starts_with('#') {
            continue;
        }

        #[expect(clippy::panic)]
        let Some((x1, x2)) = line.split_once(',') else {
            panic!("{line:?}");
        };

        xs.push((parse_f64(x1), parse_f64(x2)));
    }

    xs
}
