// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

#[test]
fn exhaustive() {
    unsafe extern "C" {
        static mut signgam: core::ffi::c_int;
    }

    crate::f16::utils::check_unary_binary_f16_i32(
        (0..=u16::MAX).map(f16::from_bits),
        core_math_rust_port::f16::cr_lgammaf16,
        |x| {
            unsafe {
                signgam = 0;
            }
            let y1 = core_math::lgammaf16(x);
            let y2 = unsafe { signgam };
            (y1, y2)
        },
        "lgamma",
    );
}
