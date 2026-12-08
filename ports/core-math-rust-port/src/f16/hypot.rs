// Correctly-rounded Euclidean distance function (hypot) for binary16 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/c765931fb285b2f5143556ccfb19c711f4bf3272/src/binary16/hypot/hypotf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

fn is_qnan(u: u16) -> i32 {
    return i32::from((32256_i32) <= ((i32::from(u)) & (32767_i32)));
}
fn is_inf(u: u16) -> i32 {
    return i32::from(((i32::from(u)) == (31744_i32)) || ((i32::from(u)) == (64512_i32)));
}
/// Correctly-rounded Euclidean distance function (hypot) for binary16 value.
#[must_use]
pub fn cr_hypotf16(x: f16, y: f16) -> f16 {
    let mut sx: f16 = 0.0_f16;
    sx = x;
    let mut sy: f16 = 0.0_f16;
    sy = y;
    let mut tx: f64 = 0.0_f64;
    tx = f64::from(x);
    let mut ty: f64 = 0.0_f64;
    ty = f64::from(y);
    let mut ret: f64 = 0.0_f64;
    ret = f64::sqrt(((tx) * (tx)) + ((ty) * (ty)));
    if ((is_inf(f16::to_bits(sx))) != (0_i32)) && ((is_qnan(f16::to_bits(sy))) != (0_i32)) {
        return ((tx) * (tx)) as f16;
    }
    if ((is_inf(f16::to_bits(sy))) != (0_i32)) && ((is_qnan(f16::to_bits(sx))) != (0_i32)) {
        return ((ty) * (ty)) as f16;
    }
    return (ret) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        crate::utils::check_binary_f16(
            itertools::Itertools::cartesian_product(
                (0..=u16::MAX).into_iter().map(f16::from_bits),
                (0..=u16::MAX).into_iter().map(f16::from_bits),
            ),
            super::cr_hypotf16,
            core_math::hypotf16,
            "hypot",
        );
    }
}
