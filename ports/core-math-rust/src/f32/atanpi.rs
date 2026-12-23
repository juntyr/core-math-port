// Correctly-rounded half-revolution arc-tangent of binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanpi/atanpif.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

/// Correctly-rounded half-revolution arc-tangent of binary32 value.
#[must_use]
pub fn atanpi(x: f32) -> f32 {
    let mut t: f32 = 0_f32;
    t = x;
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(((f32::to_bits(t)) >> (23_u32)) & (255_u32));
    let mut gt: i32 = 0_i32;
    gt = i32::from((e) >= (127_i32));
    if crate::utils::unlikely((e) > (151_i32)) {
        let mut f: f32 = 0_f32;
        f = f32::copysign(0.5_f32, x);
        if crate::utils::unlikely((e) == (255_i32)) {
            if ((f32::to_bits(t)) << (9_u32)) != (0_u32) {
                return (x) + (x);
            }
            return f;
        }
        if (f32::abs(x)) >= (2.707881e37_f32) {
            return (f) - (f32::copysign(1.4901161e-8_f32, x));
        } else {
            return (f) - ((0.31830987_f32) / (x));
        }
    }
    let mut z: f64 = 0_f64;
    z = f64::from(x);
    if crate::utils::unlikely((e) < (114_i32)) {
        let mut sx: f64 = 0_f64;
        sx = (z) * (0.3183098861837907_f64);
        if crate::utils::unlikely((e) < (102_i32)) {
            return (sx) as f32;
        }
        return ((sx) - (((0.3333333333333333_f64) * (sx)) * ((z) * (z)))) as f32;
    }
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) & (2147483647_u32);
    if crate::utils::unlikely((ax) == (1067608029_u32)) {
        return (f32::copysign(0.28753668_f32, x)) - (f32::copysign(2.7755576e-17_f32, x));
    }
    if crate::utils::unlikely((ax) == (1063859505_u32)) {
        return (f32::copysign(0.23518063_f32, x)) + (f32::copysign(3.7252903e-9_f32, x));
    }
    if crate::utils::unlikely((ax) == (1065353216_u32)) {
        return f32::copysign(0.25_f32, x);
    }
    if (gt) != (0_i32) {
        z = (1.0_f64) / (z);
    }
    let mut z2: f64 = 0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0_f64;
    z4 = (z2) * (z2);
    let mut z8: f64 = 0_f64;
    z8 = (z4) * (z4);
    let mut cn0: f64 = 0_f64;
    cn0 = (0.31830988618379064_f64) + ((z2) * (0.7250620755086127_f64));
    let mut cn2: f64 = 0_f64;
    cn2 = (0.5797844040060893_f64) + ((z2) * (0.193473170705847_f64));
    let mut cn4: f64 = 0_f64;
    cn4 = (0.02469825010811925_f64) + ((z2) * (0.0008063015432615248_f64));
    cn0 += (z4) * (cn2);
    cn0 += (z8) * (cn4);
    cn0 *= z;
    let mut cd0: f64 = 0_f64;
    cd0 = (1.0_f64) + ((z2) * (2.6111830231477096_f64));
    let mut cd2: f64 = 0_f64;
    cd2 = (2.4918407653440666_f64) + ((z2) * (1.0590480183430666_f64));
    let mut cd4: f64 = 0_f64;
    cd4 = (0.19415473041607811_f64) + ((z2) * (0.012196596718179518_f64));
    cd0 += (z4) * (cd2);
    cd4 += (z4) * (0.00011321825378267113_f64);
    cd0 += (z8) * (cd4);
    let mut r: f64 = 0_f64;
    r = (cn0) / (cd0);
    if (gt) != (0_i32) {
        r = (f64::copysign(0.5_f64, z)) - (r);
    }
    return (r) as f32;
}
