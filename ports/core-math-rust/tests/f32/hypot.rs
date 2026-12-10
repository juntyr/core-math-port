// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn sample() {
    let xs = crate::f32::utils::samples_f32();
    crate::f32::utils::check_binary_f32(
        itertools::Itertools::cartesian_product(xs.iter().copied(), xs.iter().copied()),
        core_math_rust::f32::hypot,
        core_math::hypotf,
        "hypot",
    );
}

#[test]
fn worst_cases() {
    crate::f32::utils::check_binary_f32(
        crate::f32::utils::parse_worst_cases_binary_f32(include_str!(concat!(
            core_math_src::SRC!(),
            "/src/binary32/hypot/hypotf.wc"
        ))),
        core_math_rust::f32::hypot,
        core_math::hypotf,
        "hypot",
    );
}
