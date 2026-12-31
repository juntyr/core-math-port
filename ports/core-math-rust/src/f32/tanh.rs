// Correctly-rounded hyperbolic tangent function for binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanh/tanhf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const LUT: &[f32; 2] = &[1.0_f32, -1.0_f32];
/// Correctly-rounded hyperbolic tangent function for binary32 value.
#[must_use]
pub fn tanh(x: f32) -> f32 {
    let mut z: f64 = 0_f64;
    z = f64::from(x);
    let mut t: f32 = 0_f32;
    t = x;
    let mut ux: u32 = 0_u32;
    ux = f32::to_bits(t);
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(((ux) >> (23_u32)) & (255_u32));
    if crate::utils::unlikely((e) == (255_i32)) {
        if ((ux) << (9_u32)) != (0_u32) {
            return (x) + (x);
        }
        return (LUT)[((ux) >> (31_u32)) as usize];
    }
    if crate::utils::unlikely((e) < (115_i32)) {
        if crate::utils::unlikely((e) < (102_i32)) {
            if crate::utils::unlikely(((ux) << (1_u32)) == (0_u32)) {
                return x;
            }
            let mut res: f32 = 0_f32;
            res = f32::mul_add(-(x), f32::abs(x), x);
            return res;
        }
        let mut x2: f32 = 0_f32;
        x2 = (x) * (x);
        return f32::mul_add(x, (-0.33333334_f32) * (x2), x);
    }
    if ((ux) << (1_u32)) > (2183158118_u32) {
        return (f32::copysign(1.0_f32, x)) - (f32::copysign(2.9802322e-8_f32, x));
    }
    let mut z2: f64 = 0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0_f64;
    z4 = (z2) * (z2);
    let mut z8: f64 = 0_f64;
    z8 = (z4) * (z4);
    let mut n0: f64 = 0_f64;
    n0 = (1.0_f64) + ((z2) * (0.14869591254532963_f64));
    let mut n2: f64 = 0_f64;
    n2 = (0.00551287098907202_f64) + ((z2) * (7.653349704714027e-5_f64));
    let mut n4: f64 = 0_f64;
    n4 = (4.4724281332217524e-7_f64) + ((z2) * (1.0666590627970085e-9_f64));
    let mut n6: f64 = 0_f64;
    n6 = (8.352093632538344e-13_f64) + ((z2) * (9.376645859884988e-17_f64));
    n0 += (z4) * (n2);
    n4 += (z4) * (n6);
    n0 += (z8) * (n4);
    let mut d0: f64 = 0_f64;
    d0 = (1.0_f64) + ((z2) * (0.4820292458786627_f64));
    let mut d2: f64 = 0_f64;
    d2 = (0.03285595294862704_f64) + ((z2) * (0.0007262056643542124_f64));
    let mut d4: f64 = 0_f64;
    d4 = (6.510296665448557e-6_f64) + ((z2) * (2.4619801106746077e-8_f64));
    let mut d6: f64 = 0_f64;
    d6 = (3.5204157099784045e-11_f64) + ((z2) * (1.2726168760182741e-14_f64));
    d0 += (z4) * (d2);
    d4 += (z4) * (d6);
    d0 += (z8) * (d4);
    let mut r: f64 = 0_f64;
    r = ((z) * (n0)) / (d0);
    return (r) as f32;
}
