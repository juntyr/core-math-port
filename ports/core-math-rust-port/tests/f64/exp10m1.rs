// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn sample() {
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::samples_f64(),
        core_math_rust_port::f64::cr_exp10m1,
        core_math::exp10m1,
        "exp10m1",
    );
}

#[test]
fn worst_cases() {
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::parse_worst_cases_unary_f64(include_str!(concat!(
            env!("CORE_MATH_SRC"),
            "/src/binary64/exp10m1/exp10m1.wc"
        ))),
        core_math_rust_port::f64::cr_exp10m1,
        core_math::exp10m1,
        "exp10m1",
    );
}
