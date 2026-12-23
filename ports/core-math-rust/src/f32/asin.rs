// Correctly-rounded arc-sine function for binary32 value.
//
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/asin/asinf.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const LUT_0: &[f64; 12] = &[
    0.1666666666666473_f64,
    0.07500000000425495_f64,
    0.044642856775806136_f64,
    0.030381960865898193_f64,
    0.022371723076598973_f64,
    0.01736016508415668_f64,
    0.01388117521087077_f64,
    0.012193412697105537_f64,
    0.0064317722535114155_f64,
    0.019772599269663224_f64,
    -0.016582844751635805_f64,
    0.03214361520381252_f64,
];
const LUT_0_1: &[f64; 12] = &[
    1.4142135623730947_f64,
    0.11785113019794026_f64,
    0.026516504277464867_f64,
    0.007891817376506467_f64,
    0.0026853981502991025_f64,
    0.000988848836905083_f64,
    0.00038253952347123667_f64,
    0.00015842231966484147_f64,
    5.141249514992934e-5_f64,
    5.100236375743145e-5_f64,
    -1.66352623873716e-5_f64,
    2.1931983490736225e-5_f64,
];
fn as_special(x: f32) -> f32 {
    let mut t: f32 = 0_f32;
    t = x;
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if (ax) > (4278190080_u32) {
        return (x) + (x);
    }
    return f32::NAN;
}
fn poly12(z: f64, c: &[f64]) -> f64 {
    let mut z2: f64 = 0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0_f64;
    z4 = (z2) * (z2);
    let mut c0: f64 = 0_f64;
    c0 = ((c)[0_usize]) + ((z) * ((c)[1_usize]));
    let mut c2: f64 = 0_f64;
    c2 = ((c)[2_usize]) + ((z) * ((c)[3_usize]));
    let mut c4: f64 = 0_f64;
    c4 = ((c)[4_usize]) + ((z) * ((c)[5_usize]));
    let mut c6: f64 = 0_f64;
    c6 = ((c)[6_usize]) + ((z) * ((c)[7_usize]));
    let mut c8: f64 = 0_f64;
    c8 = ((c)[8_usize]) + ((z) * ((c)[9_usize]));
    let mut c10: f64 = 0_f64;
    c10 = ((c)[10_usize]) + ((z) * ((c)[11_usize]));
    c0 += (c2) * (z2);
    c4 += (c6) * (z2);
    c8 += (z2) * (c10);
    c0 += (z4) * ((c4) + ((z4) * (c8)));
    return c0;
}
/// Correctly-rounded arc-sine function for binary32 value.
#[must_use]
pub fn asin(x: f32) -> f32 {
    let mut xs: f64 = 0_f64;
    xs = f64::from(x);
    let mut r: f64 = 0_f64;
    let mut t: f32 = 0_f32;
    t = x;
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) << (1_u32);
    if crate::utils::unlikely((ax) > (2130706432_u32)) {
        return as_special(x);
    }
    if crate::utils::likely((ax) < (2126680064_u32)) {
        if crate::utils::unlikely((ax) < (1929379840_u32)) {
            return f32::mul_add(x, 2.9802322e-8_f32, x);
        }
        let mut z: f64 = 0_f64;
        z = xs;
        let mut z2: f64 = 0_f64;
        z2 = (z) * (z);
        let mut z4: f64 = 0_f64;
        z4 = (z2) * (z2);
        let mut z8: f64 = 0_f64;
        z8 = (z4) * (z4);
        let mut z16: f64 = 0_f64;
        z16 = (z8) * (z8);
        r = (z)
            * (((((1.000000000000001_f64) + ((z2) * (0.16666694674143204_f64)))
                + ((z4) * ((0.07497112542795417_f64) + ((z2) * (0.0458179575336707_f64)))))
                + ((z8)
                    * (((0.005331008900413985_f64) + ((z2) * (0.34410258152367046_f64)))
                        + ((z4)
                            * ((-2.680930042099564_f64) + ((z2) * (15.541270760972983_f64)))))))
                + ((z16)
                    * ((((-63.17329833405016_f64) + ((z2) * (184.79515144873312_f64)))
                        + ((z4)
                            * ((-390.0198166803775_f64) + ((z2) * (589.2790780950768_f64)))))
                        + ((z8)
                            * (((-621.89777643639_f64) + ((z2) * (435.8403729646551_f64)))
                                + ((z4)
                                    * ((-182.48552714860514_f64)
                                        + ((z2) * (34.63705332873756_f64)))))))));
        let mut ub: f32 = 0_f32;
        ub = (r) as f32;
        let mut lb: f32 = 0_f32;
        lb = ((r) - ((z) * (9.015999891115456e-10_f64))) as f32;
        if (ub) == (lb) {
            return ub;
        }
    }
    if (ax) < (2113929216_u32) {
        let mut z: f64 = 0_f64;
        z = xs;
        let mut z2: f64 = 0_f64;
        z2 = (z) * (z);
        let mut c0: f64 = 0_f64;
        c0 = poly12(z2, LUT_0);
        r = (z) + (((z) * (z2)) * (c0));
    } else {
        if crate::utils::unlikely((ax) == (2119526538_u32)) {
            return (f32::copysign(0.72992426_f32, x)) + (f32::copysign(1.4901161e-8_f32, x));
        }
        if crate::utils::unlikely((ax) == (2115007540_u32)) {
            return (f32::copysign(0.56112206_f32, x)) + (f32::copysign(1.4901161e-8_f32, x));
        }
        let mut bx: f64 = 0_f64;
        bx = f64::abs(xs);
        let mut z: f64 = 0_f64;
        z = (1.0_f64) - (bx);
        let mut s: f64 = 0_f64;
        s = f64::sqrt(z);
        r = (1.5707963267948966_f64) - ((s) * (poly12(z, LUT_0_1)));
        r = f64::copysign(r, xs);
    }
    return (r) as f32;
}
