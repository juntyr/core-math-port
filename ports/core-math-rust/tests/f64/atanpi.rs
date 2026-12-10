// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn sample() {
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::samples_f64(),
        core_math_rust::f64::atanpi,
        core_math::atanpi,
        "atanpi",
    );
}

#[test]
fn worst_cases() {
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::parse_worst_cases_unary_f64(include_str!(concat!(
            core_math_src::SRC!(),
            "/src/binary64/atanpi/atanpi.wc"
        ))),
        core_math_rust::f64::atanpi,
        core_math::atanpi,
        "atanpi",
    );
}
