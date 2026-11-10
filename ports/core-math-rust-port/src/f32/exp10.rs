// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/6329007335102e37aba29b5b2ccfbe7b28f7379c/src/binary32/exp10/exp10f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

pub fn cr_exp10f(x: f32) -> f32 {
    let c: &[f64; 6] = &[
        0.6931471805599453_f64,
        0.24022650695910072_f64,
        0.05550410866402609_f64,
        0.009618129107500536_f64,
        0.001333362331326638_f64,
        0.00015403602972146417_f64,
    ];
    let b: &[f64; 4] = &[
        1.0_f64,
        0.021660849391257477_f64,
        0.0002345984913513542_f64,
        1.6938658699950235e-6_f64,
    ];
    let tb: &[u64; 32] = &[
        4607182418800017408_u64,
        4607281034790536564_u64,
        4607381810190059791_u64,
        4607484792283487057_u64,
        4607590029391122811_u64,
        4607697570891348394_u64,
        4607807467243790904_u64,
        4607919770012999393_u64,
        4608034531892639509_u64,
        4608151806730217931_u64,
        4608271649552348194_u64,
        4608394116590569773_u64,
        4608519265307732519_u64,
        4608647154424958850_u64,
        4608777843949196329_u64,
        4608911395201373573_u64,
        4609047870845172685_u64,
        4609187334916431732_u64,
        4609329852853191047_u64,
        4609475491526397459_u64,
        4609624319271280859_u64,
        4609776405919417829_u64,
        4609931822831497360_u64,
        4610090642930804061_u64,
        4610252940737434541_u64,
        4610418792403263047_u64,
        4610588275747672732_u64,
        4610761470294069353_u64,
        4610938457307194503_u64,
        4611119319831255903_u64,
        4611304142728892634_u64,
        4611493012720993600_u64,
    ];
    let ex: &[f32; 10] = &[
        10.0_f32,
        100.0_f32,
        1000.0_f32,
        10000.0_f32,
        100000.0_f32,
        1000000.0_f32,
        10000000.0_f32,
        100000000.0_f32,
        1000000000.0_f32,
        10000000000.0_f32,
    ];
    let mut iln102: f64 = 0.0_f64;
    iln102 = 106.30169903639559_f64;
    let mut iln102h: f64 = 0.0_f64;
    iln102h = 3.3219280913472176_f64;
    let mut iln102l: f64 = 0.0_f64;
    iln102l = 3.5401447880558664e-9_f64;
    let mut t: f32 = 0.0_f32;
    t = x;
    let mut z: f64 = 0.0_f64;
    z = f64::from(x);
    let mut ux: u32 = 0_u32;
    ux = (f32::to_bits(t)) << (1_u32);
    if ::core::hint::unlikely(!(1924002246_u32..=2218017076_u32).contains(&(ux))) {
        if (ux) < (1924002246_u32) {
            return ((1.0_f64)
                + ((z)
                    * ((2.302585092994046_f64)
                        + ((z) * ((2.650949055239199_f64) + ((z) * (2.034678592293476_f64)))))))
                as f32;
        }
        if (ux) >= (4278190080_u32) {
            if (ux) > (4278190080_u32) {
                return (x) + (x);
            }
            let ir: &[f32; 2] = &[f32::INFINITY, 0.0_f32];
            return (ir)[((f32::to_bits(t)) >> (31_u32)) as usize];
        }
        if (f32::to_bits(t)) > (3258149364_u32) {
            let mut y: f64 = 0.0_f64;
            y = (1.401298464324817e-45_f64)
                + (((z) + (44.8534693539332_f64)) * (2.3275063689815626e-45_f64));
            y = f64::max(y, 3.503246160812043e-46_f64);
            let mut r: f32 = 0.0_f32;
            r = (y) as f32;
            return r;
        }
        if (f32::to_bits(t)) < (2147483648_u32) {
            let mut r: f32 = 0.0_f32;
            r = f32::INFINITY;
            return r;
        }
    }
    if ::core::hint::unlikely(((f32::to_bits(t)) << (12_u32)) == (0_u32)) {
        let mut k: u32 = 0_u32;
        k = u32::wrapping_sub((f32::to_bits(t)) >> (20_u32), 1016_u32);
        if (k) <= (26_u32) {
            let mut bt: u32 = 0_u32;
            bt = (1_u32) << (k);
            let mut msk: u32 = 0_u32;
            msk = 123015425_u32;
            if ((bt) & (msk)) != (0_u32) {
                return (ex)[(u32::cast_signed(u32::count_ones(
                    (msk) & (u32::wrapping_sub(bt, 1_u32)),
                ))) as usize];
            }
        }
    }
    let mut a: f64 = 0.0_f64;
    a = (iln102) * (z);
    let mut ia: f64 = 0.0_f64;
    ia = f64::round_ties_even(a);
    let mut h: f64 = 0.0_f64;
    h = (a) - (ia);
    let mut ja: i64 = 0_i64;
    ja = (ia) as i64;
    let mut sv: f64 = 0.0_f64;
    sv = f64::from_bits(u64::wrapping_add(
        (tb)[((ja) & (31_i64)) as usize],
        (i64::cast_unsigned((ja) >> (5_i64))) << (52_u64),
    ));
    let mut h2: f64 = 0.0_f64;
    h2 = (h) * (h);
    let mut r: f64 = 0.0_f64;
    r = ((((b)[0_usize]) + ((h) * ((b)[1_usize])))
        + ((h2) * (((b)[2_usize]) + ((h) * ((b)[3_usize])))))
        * (sv);
    let mut ub: f32 = 0.0_f32;
    ub = (r) as f32;
    let mut lb: f32 = 0.0_f32;
    lb = ((r) - ((r) * (1.45e-10_f64))) as f32;
    if ::core::hint::unlikely((ub) != (lb)) {
        h = (((iln102h) * (z)) - ((ia) * (0.03125_f64))) + ((iln102l) * (z));
        let mut s: f64 = 0.0_f64;
        s = sv;
        h2 = (h) * (h);
        let mut w: f64 = 0.0_f64;
        w = (s) * (h);
        r = (s)
            + ((w)
                * ((((c)[0_usize]) + ((h) * ((c)[1_usize])))
                    + ((h2)
                        * ((((c)[2_usize]) + ((h) * ((c)[3_usize])))
                            + ((h2) * (((c)[4_usize]) + ((h) * ((c)[5_usize]))))))));
        ub = (r) as f32;
    }
    return ub;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b in 0..=u32::MAX {
            let x = f32::from_bits(b);
            let y1 = super::cr_exp10f(x);
            let y2 = core_math::exp10f(x);
            assert!(
                (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                "exp10f({x} @ {b:#08x}) = ({y1} @ {y1b:#08x}) vs ({y2} @ {y2b:#08x})",
                y1b = y1.to_bits(),
                y2b = y2.to_bits()
            );
        }
    }
}
