// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn sample() {
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::samples_f64(),
        core_math_rust_port::f64::cr_atanpi,
        core_math::atanpi,
        "atanpi",
    );
}

#[test]
fn worst_cases() {
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::parse_worst_cases_unary_f64(include_str!(concat!(
            env!("CORE_MATH_SRC"),
            "/src/binary64/atanpi/atanpi.wc"
        ))),
        core_math_rust_port::f64::cr_atanpi,
        core_math::atanpi,
        "atanpi",
    );
}
