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
