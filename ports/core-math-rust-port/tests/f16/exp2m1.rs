// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn exhaustive() {
    crate::f16::utils::check_unary_f16(
        (0..=u16::MAX).map(f16::from_bits),
        core_math_rust_port::f16::cr_exp2m1f16,
        core_math::exp2m1f16,
        "exp2m1",
    );
}
