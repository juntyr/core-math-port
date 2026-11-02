// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary32/atanpi/atanpif.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_atanpif(x: f32) -> f32 {
    let mut t: f32 = 0_f32;
    t = x;
    let mut e: i32 = 0_i32;
    e = u32::cast_signed(((f32::to_bits(t)) >> (23_u32)) & (255_u32));
    let mut gt: i32 = 0_i32;
    gt = i32::from((e) >= (127_i32));
    if ::core::hint::unlikely((e) > (151_i32)) {
        let mut f: f32 = 0_f32;
        f = f32::copysign(0.5_f32, x);
        if ::core::hint::unlikely((e) == (255_i32)) {
            if ((f32::to_bits(t)) << (9_u32)) != (0_u32) {
                return (x) + (x);
            }
            return f;
        }
        if (f32::abs(x)) >= (27078810000000000000000000000000000000_f32) {
            return (f) - (f32::copysign(0.000000014901161_f32, x));
        } else {
            return (f) - ((0.31830987_f32) / (x));
        }
    }
    let mut z: f64 = 0_f64;
    z = f64::from(x);
    if ::core::hint::unlikely((e) < (114_i32)) {
        let mut sx: f64 = 0_f64;
        sx = (z) * (0.3183098861837907_f64);
        if ::core::hint::unlikely((e) < (102_i32)) {
            return (sx) as f32;
        }
        return ((sx) - (((0.3333333333333333_f64) * (sx)) * ((z) * (z)))) as f32;
    }
    let mut ax: u32 = 0_u32;
    ax = (f32::to_bits(t)) & (2147483647_u32);
    if ::core::hint::unlikely((ax) == (1067608029_u32)) {
        return (f32::copysign(0.28753668_f32, x))
            - (f32::copysign(0.000000000000000027755576_f32, x));
    }
    if ::core::hint::unlikely((ax) == (1063859505_u32)) {
        return (f32::copysign(0.23518063_f32, x)) + (f32::copysign(0.0000000037252903_f32, x));
    }
    if ::core::hint::unlikely((ax) == (1065353216_u32)) {
        return f32::copysign(0.25_f32, x);
    }
    if (gt) != (0_i32) {
        z = (1_f64) / (z);
    }
    let mut z2: f64 = 0_f64;
    z2 = (z) * (z);
    let mut z4: f64 = 0_f64;
    z4 = (z2) * (z2);
    let mut z8: f64 = 0_f64;
    z8 = (z4) * (z4);
    let cn: &[f64; 6] = &[
        0.31830988618379064_f64,
        0.7250620755086127_f64,
        0.5797844040060893_f64,
        0.193473170705847_f64,
        0.02469825010811925_f64,
        0.0008063015432615248_f64,
    ];
    let cd: &[f64; 7] = &[
        1_f64,
        2.6111830231477096_f64,
        2.4918407653440666_f64,
        1.0590480183430666_f64,
        0.19415473041607811_f64,
        0.012196596718179518_f64,
        0.00011321825378267113_f64,
    ];
    let mut cn0: f64 = 0_f64;
    cn0 = ((cn)[0_usize]) + ((z2) * ((cn)[1_usize]));
    let mut cn2: f64 = 0_f64;
    cn2 = ((cn)[2_usize]) + ((z2) * ((cn)[3_usize]));
    let mut cn4: f64 = 0_f64;
    cn4 = ((cn)[4_usize]) + ((z2) * ((cn)[5_usize]));
    cn0 += (z4) * (cn2);
    cn0 += (z8) * (cn4);
    cn0 *= z;
    let mut cd0: f64 = 0_f64;
    cd0 = ((cd)[0_usize]) + ((z2) * ((cd)[1_usize]));
    let mut cd2: f64 = 0_f64;
    cd2 = ((cd)[2_usize]) + ((z2) * ((cd)[3_usize]));
    let mut cd4: f64 = 0_f64;
    cd4 = ((cd)[4_usize]) + ((z2) * ((cd)[5_usize]));
    let mut cd6: f64 = 0_f64;
    cd6 = (cd)[6_usize];
    cd0 += (z4) * (cd2);
    cd4 += (z4) * (cd6);
    cd0 += (z8) * (cd4);
    let mut r: f64 = 0_f64;
    r = (cn0) / (cd0);
    if (gt) != (0_i32) {
        r = (f64::copysign(0.5_f64, z)) - (r);
    }
    (r) as f32
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_atanpif(x);
            let y2 = core_math::atanpif(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "atanpif({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
