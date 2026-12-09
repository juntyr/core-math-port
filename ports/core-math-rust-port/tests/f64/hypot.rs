// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn sample() {
    let xs = crate::f64::utils::samples_f64();
    crate::f64::utils::check_binary_f64(
        itertools::Itertools::cartesian_product(xs.iter().copied(), xs.iter().copied()),
        core_math_rust_port::f64::cr_hypot,
        core_math::hypot,
        "hypot",
    );
}

#[test]
fn worst_cases() {
    crate::f64::utils::check_binary_f64(
        crate::f64::utils::parse_worst_cases_binary_f64(include_str!(concat!(
            env!("CORE_MATH_SRC"),
            "/src/binary64/hypot/hypot.wc"
        ))),
        core_math_rust_port::f64::cr_hypot,
        core_math::hypot,
        "hypot",
    );
}
