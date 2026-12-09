use std::ops::Deref;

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

fn range_around_f32(x: f32, n: u32, out: &mut Vec<f32>) {
    let spacing_up = x.next_up() - x;
    for i in 0..n {
        #[expect(clippy::cast_precision_loss)]
        out.push(f32::mul_add(spacing_up, i as f32, x));
    }

    let spacing_down = x.next_down() - x;
    for i in 0..n {
        #[expect(clippy::cast_precision_loss)]
        out.push(f32::mul_add(spacing_down, i as f32, x));
    }
}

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

fn parse_f32(src: &str) -> f32 {
    let src = match src.split_once('#') {
        Some((src, _)) => src,
        None => src,
    }
    .trim();

    match src {
        "snan" | "+snan" => f32::from_bits(0x7f80_0001),
        "-snan" => f32::from_bits(0xff80_0001),
        "0x0" | "+0x0" => 0.0,
        "-0x0" => -0.0,
        src if src.starts_with("0x") | src.starts_with("-0x") | src.starts_with("+0x") => {
            let src = src.strip_suffix('f').unwrap_or(src);
            match libm::support::hex_float::parse_any(src, 32, 23, libm::support::Round::Nearest) {
                #[expect(clippy::cast_possible_truncation)]
                Ok((bits, libm::support::Status::OK)) => f32::from_bits(bits as u32),
                Ok((bits, status)) if status.inexact() => {
                    #[expect(clippy::cast_possible_truncation)]
                    let value = f32::from_bits(bits as u32);
                    eprintln!(
                        "warning: {src} is too precise for f32, rounded to {value:x}",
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

pub fn parse_worst_cases_binary_f32(src: &str) -> impl IntoIterator<Item = (f32, f32)> {
    let mut xs = Vec::new();

    for line in src.lines() {
        if line.starts_with('#') {
            continue;
        }

        #[expect(clippy::panic)]
        let Some((x1, x2)) = line.split_once(',') else {
            panic!("{line:?}");
        };

        xs.push((parse_f32(x1), parse_f32(x2)));
    }

    xs
}
