// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn exhaustive() {
    crate::f16::utils::check_binary_f16(
        itertools::Itertools::cartesian_product(
            (0..=u16::MAX).map(f16::from_bits),
            (0..=u16::MAX).map(f16::from_bits),
        ),
        core_math_rust_port::f16::cr_compoundf16,
        core_math::compoundf16,
        "compound",
    );
}
