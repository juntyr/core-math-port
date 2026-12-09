// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn exhaustive() {
    crate::f32::utils::check_unary_f32(
        (0..=u32::MAX).map(f32::from_bits),
        core_math_rust_port::f32::cr_exp10m1f,
        core_math::exp10m1f,
        "exp10m1",
    );
}
