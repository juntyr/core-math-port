// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn sample() {
    let xs = crate::f32::utils::samples_f32();
    crate::f32::utils::check_binary_f32(
        itertools::Itertools::cartesian_product(xs.iter().copied(), xs.iter().copied()),
        core_math_rust_port::f32::cr_hypotf,
        core_math::hypotf,
        "hypot",
    );
}

#[test]
fn worst_cases() {
    crate::f32::utils::check_binary_f32(
        crate::f32::utils::parse_worst_cases_binary_f32(include_str!(concat!(
            env!("CORE_MATH_SRC"),
            "/src/binary32/hypot/hypotf.wc"
        ))),
        core_math_rust_port::f32::cr_hypotf,
        core_math::hypotf,
        "hypot",
    );
}
