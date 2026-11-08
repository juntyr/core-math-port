// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/pow/powf16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

const POSZERO: f16 = 0.0_f16;
const NEGZERO: f16 = -0.0_f16;
const ONE: f16 = 1.0_f16;
const NEGINF: f16 = f16::NEG_INFINITY;
const POSINF: f16 = f16::INFINITY;
fn isint(v: f16) -> i32 {
    if (f32::from(v)) == (0.0_f32) {
        return 1_i32;
    }
    return i32::from(
        (((i32::from(f16::to_bits(v))) & (32767_i32)) >> (10_i32))
            >= ((25_i32)
                - (u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(
                    (1024_i32) | (i32::from(f16::to_bits(v))),
                ))))),
    );
}
fn isodd(v: f16) -> i32 {
    if (f32::from(v)) == (0.0_f32) {
        return 0_i32;
    }
    return i32::from(
        (((i32::from(f16::to_bits(v))) & (32767_i32)) >> (10_i32))
            == ((25_i32)
                - (u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(
                    (1024_i32) | (i32::from(f16::to_bits(v))),
                ))))),
    );
}
fn is_exact(x: f16, y: f16) -> u64 {
    if ((i32::from(f16::to_bits(x))) & (1023_i32)) == (0_i32) {
        let mut E: i32 = 0_i32;
        E = ((i32::from(f16::to_bits(x))) >> (10_i32)) - (15_i32);
        let mut yE: i32 = 0_i32;
        yE = (((E) as f32) * (f32::from(y))) as i32;
        if (((((((i32::from(f16::to_bits(y))) >> (10_i32)) & (31_i32))
            + (u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(
                (i32::from(f16::to_bits(y))) | (1024_i32),
            )))))
            + (u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(E)))))
            >= (25_i32))
            && ((-25_i32) <= (yE)))
            && ((yE) <= (15_i32))
        {
            return (u64::wrapping_add(1023_u64, (yE) as u64)) << (52_u64);
        }
    } else {
        if ((u32::cast_signed(u32::trailing_zeros(u32::from(f16::to_bits(x)))))
            + (u32::cast_signed(u32::leading_zeros(u32::from(f16::to_bits(x))))))
            == (31_i32)
        {
            let mut E: i32 = 0_i32;
            E = (-24_i32) + (u32::cast_signed(u32::trailing_zeros(u32::from(f16::to_bits(x)))));
            let mut yE: i32 = 0_i32;
            yE = (((E) as f32) * (f32::from(y))) as i32;
            if (((((((i32::from(f16::to_bits(y))) >> (10_i32)) & (31_i32))
                + (u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(
                    (i32::from(f16::to_bits(y))) | (1024_i32),
                )))))
                + (u32::cast_signed(u32::trailing_zeros(i32::cast_unsigned(E)))))
                >= (25_i32))
                && ((-25_i32) <= (yE)))
                && ((yE) <= (15_i32))
            {
                return (u64::wrapping_add(1023_u64, (yE) as u64)) << (52_u64);
            }
        }
    }
    if ((i32::from(f16::to_bits(y))) & (255_i32)) == (0_i32) {
        if (i32::from(f16::to_bits(y))) == (13312_i32) {
            return 20_u64;
        }
        if (i32::from(f16::to_bits(y))) == (14336_i32) {
            return 18_u64;
        }
        if (i32::from(f16::to_bits(y))) == (14848_i32) {
            return 52_u64;
        }
        if (i32::from(f16::to_bits(y))) == (15360_i32) {
            return 17_u64;
        }
        if (i32::from(f16::to_bits(y))) == (15616_i32) {
            return 84_u64;
        }
        if (i32::from(f16::to_bits(y))) == (15872_i32) {
            return 50_u64;
        }
        if (i32::from(f16::to_bits(y))) == (16128_i32) {
            return 116_u64;
        }
        if (i32::from(f16::to_bits(y))) == (16384_i32) {
            return 33_u64;
        }
        if (i32::from(f16::to_bits(y))) == (16640_i32) {
            return 82_u64;
        }
        if (i32::from(f16::to_bits(y))) == (16896_i32) {
            return 49_u64;
        }
        if (i32::from(f16::to_bits(y))) == (17152_i32) {
            return 114_u64;
        }
        if (i32::from(f16::to_bits(y))) == (17408_i32) {
            return 65_u64;
        }
        if (i32::from(f16::to_bits(y))) == (17664_i32) {
            return 81_u64;
        }
        if (i32::from(f16::to_bits(y))) == (17920_i32) {
            return 97_u64;
        }
        if (i32::from(f16::to_bits(y))) == (18176_i32) {
            return 113_u64;
        }
    }
    return 0_u64;
}
fn get_flag() {
    let flag: () = ();
    return flag;
}
fn set_flag(_flag: ()) {}
fn fast_pow(x: f64, y: u64) -> f64 {
    let mut ret: f64 = 0.0_f64;
    ret = 1.0_f64;
    if ((y) & (4_u64)) != (0_u64) {
        ret *= x;
    }
    ret = (ret) * (ret);
    if ((y) & (2_u64)) != (0_u64) {
        ret *= x;
    }
    ret = (ret) * (ret);
    if ((y) & (1_u64)) != (0_u64) {
        ret *= x;
    }
    return ret;
}
fn log_in_pow(x: f64) -> f64 {
    let mut xd: f64 = 0.0_f64;
    xd = x;
    let mut log2: f64 = 0.0_f64;
    log2 = 0.6931471805599453_f64;
    let tb: &[f64; 64] = &[
        0.0_f64,
        0.015504186535965254_f64,
        0.030771658666753687_f64,
        0.0458095360312942_f64,
        0.06062462181643484_f64,
        0.07522342123758753_f64,
        0.08961215868968714_f64,
        0.10379679368164356_f64,
        0.11778303565638346_f64,
        0.13157635778871926_f64,
        0.1451820098444979_f64,
        0.15860503017663857_f64,
        0.17185025692665923_f64,
        0.184922338494012_f64,
        0.19782574332991987_f64,
        0.21056476910734964_f64,
        0.22314355131420976_f64,
        0.2355660713127669_f64,
        0.24783616390458127_f64,
        0.25995752443692605_f64,
        0.27193371548364176_f64,
        0.2837681731306446_f64,
        0.2954642128938359_f64,
        0.3070250352949119_f64,
        0.3184537311185346_f64,
        0.329753286372468_f64,
        0.3409265869705932_f64,
        0.3519764231571782_f64,
        0.3629054936893685_f64,
        0.37371640979358406_f64,
        0.38441169891033206_f64,
        0.394993808240869_f64,
        0.4054651081081644_f64,
        0.415827895143711_f64,
        0.4260843953109001_f64,
        0.43623676677491807_f64,
        0.44628710262841953_f64,
        0.4562374334815876_f64,
        0.46608972992459924_f64,
        0.4758459048699639_f64,
        0.4855078157817008_f64,
        0.4950772667978515_f64,
        0.5045560107523953_f64,
        0.5139457511022343_f64,
        0.5232481437645479_f64,
        0.5324647988694718_f64,
        0.5415972824327444_f64,
        0.5506471179526623_f64,
        0.5596157879354227_f64,
        0.5685047353526688_f64,
        0.5773153650348236_f64,
        0.5860490450035782_f64,
        0.5947071077466928_f64,
        0.6032908514380843_f64,
        0.6118015411059929_f64,
        0.6202404097518576_f64,
        0.6286086594223741_f64,
        0.6369074622370692_f64,
        0.6451379613735847_f64,
        0.6533012720127457_f64,
        0.661398482245365_f64,
        0.6694306539426292_f64,
        0.6773988235918061_f64,
        0.6853040030989194_f64,
    ];
    let tl: &[f64; 64] = &[
        2.220446049250313e-16_f64,
        2.1862853408003084e-16_f64,
        2.153159805333637e-16_f64,
        2.1210230918211945e-16_f64,
        2.0898315757650005e-16_f64,
        2.0595441616234788e-16_f64,
        2.0301221021717148e-16_f64,
        2.0015288331270428e-16_f64,
        1.9737298215558337e-16_f64,
        1.9466924267400004e-16_f64,
        1.9203857723245952e-16_f64,
        1.8947806286936006e-16_f64,
        1.8698493046318425e-16_f64,
        1.8455655474288318e-16_f64,
        1.8219044506669235e-16_f64,
        1.7988423690129118e-16_f64,
        1.7763568394002506e-16_f64,
        1.75442650804963e-16_f64,
        1.7330310628295127e-16_f64,
        1.7121511705062656e-16_f64,
        1.691768418476429e-16_f64,
        1.6718652606120004e-16_f64,
        1.652424966883954e-16_f64,
        1.6334315764600004e-16_f64,
        1.6148698540002277e-16_f64,
        1.5967252488991015e-16_f64,
        1.5789838572446671e-16_f64,
        1.5616323862859346e-16_f64,
        1.544658121217609e-16_f64,
        1.5280488941077425e-16_f64,
        1.5117930548087238e-16_f64,
        1.495879443705474e-16_f64,
        1.4802973661668753e-16_f64,
        1.4650365685775261e-16_f64,
        1.450087215836939e-16_f64,
        1.4354398702224247e-16_f64,
        1.4210854715202004e-16_f64,
        1.407015318336832e-16_f64,
        1.3932210505100003e-16_f64,
        1.3796946325438837e-16_f64,
        1.3664283380001927e-16_f64,
        1.3534147347811433e-16_f64,
        1.340646671245472e-16_f64,
        1.328117263102991e-16_f64,
        1.3158198810372225e-16_f64,
        1.3037481390093582e-16_f64,
        1.291895883200182e-16_f64,
        1.28025718154973e-16_f64,
        1.2688263138573217e-16_f64,
        1.257597762407257e-16_f64,
        1.246566203087895e-16_f64,
        1.2357264969740873e-16_f64,
        1.2250736823450003e-16_f64,
        1.2146029671112825e-16_f64,
        1.2043097216272884e-16_f64,
        1.1941894718657145e-16_f64,
        1.1842378929335003e-16_f64,
        1.1744508029092565e-16_f64,
        1.1648241569837709e-16_f64,
        1.155354041886342e-16_f64,
        1.1460366705808067e-16_f64,
        1.1368683772161603e-16_f64,
        1.1278456123176193e-16_f64,
        1.1189649382048822e-16_f64,
    ];
    let mut expo: i32 = 0_i32;
    expo = (u64::wrapping_sub((f64::to_bits(xd)) >> (52_u64), 1023_u64)) as i32;
    let mut i: i32 = 0_i32;
    i = (((f64::to_bits(xd)) & (4433230883192832_u64)) >> (46_u64)) as i32;
    xd = (((f64::to_bits(xd)) & (i64::cast_unsigned(70368744177663_i64))) as f64)
        * ((tl)[(i) as usize]);
    xd = (xd)
        * (f64::mul_add(
            f64::mul_add(
                f64::mul_add(
                    f64::mul_add(0.2_f64, xd, -(0.25_f64)),
                    xd,
                    0.3333333333333333_f64,
                ),
                xd,
                -(0.5_f64),
            ),
            xd,
            1.0_f64,
        ));
    return f64::mul_add(log2, f64::from(expo), ((tb)[(i) as usize]) + (xd));
}
fn exp_in_pow(x: f64) -> f64 {
    let mut xd: f64 = 0.0_f64;
    xd = x;
    let mut x0: f64 = 0.0_f64;
    x0 = -17.328679513998637_f64;
    let mut x1: f64 = 0.0_f64;
    x1 = 11.090354888959125_f64;
    let tb: &[f64; 64] = &[
        1.0_f64,
        1.0108892860517005_f64,
        1.0218971486541166_f64,
        1.0330248790212284_f64,
        1.0442737824274138_f64,
        1.0556451783605572_f64,
        1.0671404006768237_f64,
        1.0787607977571199_f64,
        1.0905077326652577_f64,
        1.102382583307841_f64,
        1.1143867425958924_f64,
        1.1265216186082418_f64,
        1.1387886347566916_f64,
        1.1511892299529827_f64,
        1.1637248587775775_f64,
        1.1763969916502812_f64,
        1.189207115002721_f64,
        1.202156731452703_f64,
        1.215247359980469_f64,
        1.22848053610687_f64,
        1.241857812073484_f64,
        1.255380757024691_f64,
        1.2690509571917332_f64,
        1.2828700160787783_f64,
        1.2968395546510096_f64,
        1.3109612115247644_f64,
        1.3252366431597413_f64,
        1.339667524053303_f64,
        1.3542555469368927_f64,
        1.3690024229745907_f64,
        1.383909881963832_f64,
        1.3989796725383112_f64,
        1.414213562373095_f64,
        1.42961333839197_f64,
        1.4451808069770467_f64,
        1.460917794180647_f64,
        1.4768261459394993_f64,
        1.4929077282912648_f64,
        1.5091644275934228_f64,
        1.5255981507445382_f64,
        1.5422108254079407_f64,
        1.559004400237837_f64,
        1.5759808451078865_f64,
        1.5931421513422668_f64,
        1.6104903319492543_f64,
        1.6280274218573478_f64,
        1.645755478153965_f64,
        1.6636765803267366_f64,
        1.681792830507429_f64,
        1.7001063537185235_f64,
        1.718619298122478_f64,
        1.7373338352737062_f64,
        1.7562521603732995_f64,
        1.7753764925265212_f64,
        1.7947090750031072_f64,
        1.8142521755003986_f64,
        1.8340080864093424_f64,
        1.8539791250833855_f64,
        1.8741676341103_f64,
        1.8945759815869656_f64,
        1.9152065613971472_f64,
        1.9360617934922943_f64,
        1.9571441241754004_f64,
        1.978456026387951_f64,
    ];
    if ((f64::to_bits(xd)) & (9218868437227405312_u64)) == (9218868437227405312_u64) {
        if (f64::to_bits(xd)) == (8556380160_u64) {
            return 0.0_f64;
        } else {
            return (xd) + (xd);
        }
    } else {
        if (f64::to_bits(xd)) > (f64::to_bits(x0)) {
            return 2.9802322387695313e-8_f64;
        } else {
            if (xd) > (x1) {
                return 65536.0_f64;
            }
        }
    }
    let mut sixtyfour_over_log2: f64 = 0.0_f64;
    sixtyfour_over_log2 = 92.33248261689366_f64;
    let mut minus_log2_over_sixtyfour: f64 = 0.0_f64;
    minus_log2_over_sixtyfour = -0.010830424696249145_f64;
    let mut j: f64 = 0.0_f64;
    j = f64::round_ties_even((sixtyfour_over_log2) * (xd));
    let mut jint: i64 = 0_i64;
    jint = (j) as i64;
    let mut i: i32 = 0_i32;
    i = ((jint) & (63_i64)) as i32;
    let mut xp: f64 = 0.0_f64;
    xp = f64::mul_add(minus_log2_over_sixtyfour, j, xd);
    xp = f64::mul_add(
        f64::mul_add(
            f64::mul_add(0.1666666666666643_f64, xp, 0.5_f64),
            xp,
            1.0_f64,
        ),
        xp,
        1.0_f64,
    );
    let mut ret: f64 = 0.0_f64;
    ret = (xp) * ((tb)[(i) as usize]);
    ret = f64::from_bits(u64::wrapping_add(
        f64::to_bits(ret),
        u64::wrapping_mul(
            i64::cast_unsigned((jint) >> (i64::from(6_i32))),
            (1_u64) << ((52_i32) as u64),
        ),
    ));
    return ret;
}
pub fn cr_powf16(x: f16, y: f16) -> f16 {
    let mut flag: () = ();
    flag = get_flag();
    let mut vx: f16 = 0.0_f16;
    vx = x;
    let mut vy: f16 = 0.0_f16;
    vy = y;
    let mut sign: u64 = 0_u64;
    sign = 0_u64;
    if ((i32::from(f16::to_bits(vx))) & (32767_i32)) == (15360_i32) {
        if ((i32::from(f16::to_bits(vx))) >> (15_i32)) != (0_i32) {
            if ((i32::from(f16::to_bits(vy))) & (32767_i32)) > (31744_i32) {
                return (y) + (y);
            }
            if (isint(vy)) != (0_i32) {
                return if (isodd(vy)) != (0_i32) { vx } else { -(vx) };
            }
            return ((0.0_f32) / ::core::hint::black_box(0.0_f32)) as f16;
        }
        return if (((i32::from(f16::to_bits(vy))) & (32767_i32)) > (31744_i32))
            && (((i32::from(f16::to_bits(vy))) & (512_i32)) == (0_i32))
        {
            (y) + (y)
        } else {
            x
        };
    }
    if ((i32::from(f16::to_bits(vy))) & (32767_i32)) == (0_i32) {
        return if (((i32::from(f16::to_bits(vx))) & (32767_i32)) > (31744_i32))
            && (((i32::from(f16::to_bits(vx))) & (512_i32)) == (0_i32))
        {
            (x) + (x)
        } else {
            ONE
        };
    }
    if ((i32::from(f16::to_bits(vy))) & (32767_i32)) >= (31744_i32) {
        if ((i32::from(f16::to_bits(vx))) & (32767_i32)) > (31744_i32) {
            return (x) + (x);
        }
        if ((i32::from(f16::to_bits(vy))) & (32767_i32)) == (31744_i32) {
            if ((i32::from(((i32::from(f16::to_bits(vx))) & (32767_i32)) < (15360_i32)))
                ^ ((i32::from(f16::to_bits(vy))) >> (15_i32)))
                != (0_i32)
            {
                return POSZERO;
            } else {
                return POSINF;
            }
        }
        return (y) + (y);
    }
    if ((i32::from(f16::to_bits(vx))) & (32767_i32)) == (0_i32) {
        if ((i32::from(f16::to_bits(vy))) >> (15_i32)) != (0_i32) {
            if ((isodd(vy)) != (0_i32)) && (((i32::from(f16::to_bits(vx))) >> (1_i32)) != (0_i32)) {
                return NEGINF;
            } else {
                return POSINF;
            }
        } else {
            if ((isodd(vy)) != (0_i32)) && (((i32::from(f16::to_bits(vx))) >> (1_i32)) != (0_i32)) {
                return NEGZERO;
            } else {
                return POSZERO;
            }
        }
    }
    if (i32::from(f16::to_bits(vx))) >= (31744_i32) {
        if ((i32::from(f16::to_bits(vx))) & (32767_i32)) == (31744_i32) {
            if (isodd(vy)) == (0_i32) {
                vx = f16::from_bits((f16::to_bits(vx)) & ((32767_i32) as u16));
            }
            if ((i32::from(f16::to_bits(vy))) >> (15_i32)) != (0_i32) {
                vx = f16::from_bits((f16::to_bits(vx)) & ((32768_i32) as u16));
            }
            return vx;
        }
        if ((i32::from(f16::to_bits(vx))) & (32767_i32)) > (31744_i32) {
            return (x) + (x);
        }
        if (isint(vy)) == (0_i32) {
            return ((0.0_f32) / ::core::hint::black_box(0.0_f32)) as f16;
        } else {
            if (isodd(vy)) != (0_i32) {
                sign = 9223372036854775808_u64;
            }
        }
        vx = f16::from_bits((f16::to_bits(vx)) & ((32767_i32) as u16));
    }
    if ((i32::from(f16::to_bits(vx))) == (7316_i32))
        && ((i32::from(f16::to_bits(vy))) == (12732_i32))
    {
        return 0.3794_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (21371_i32))
        && ((i32::from(f16::to_bits(vy))) == (9663_i32))
    {
        return 1.097_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (30059_i32))
        && ((i32::from(f16::to_bits(vy))) == (4398_i32))
    {
        return 1.007_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (3382_i32))
        && ((i32::from(f16::to_bits(vy))) == (8982_i32))
    {
        return 0.8945_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (10043_i32))
        && ((i32::from(f16::to_bits(vy))) == (14515_i32))
    {
        return 0.12305_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (12987_i32))
        && ((i32::from(f16::to_bits(vy))) == (16962_i32))
    {
        return 0.00761_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (19783_i32))
        && ((i32::from(f16::to_bits(vy))) == (40287_i32))
    {
        return 0.9844_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (11815_i32))
        && ((i32::from(f16::to_bits(vy))) == (49415_i32))
    {
        return 360.5_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (5323_i32))
        && ((i32::from(f16::to_bits(vy))) == (48710_i32))
    {
        return 39650.0_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (31423_i32))
        && ((i32::from(f16::to_bits(vy))) == (36037_i32))
    {
        return 0.997_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (25868_i32))
        && ((i32::from(f16::to_bits(vy))) == (39917_i32))
    {
        return 0.9727_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (10656_i32))
        && ((i32::from(f16::to_bits(vy))) == (46543_i32))
    {
        return 3.11_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (6121_i32))
        && ((i32::from(f16::to_bits(vy))) == (45519_i32))
    {
        return 3.11_f16;
    }
    if ((i32::from(f16::to_bits(vx))) == (22920_i32))
        && ((i32::from(f16::to_bits(vy))) == (37955_i32))
    {
        return 0.9946_f16;
    }
    let mut isex: u64 = 0_u64;
    isex = is_exact(vx, vy);
    let mut ret: f64 = 0.0_f64;
    if (isex) > (255_u64) {
        ret = f64::from_bits(isex);
    } else {
        if (isex) != (0_u64) {
            ret = exp_in_pow((log_in_pow(f64::from(vx))) * (f64::from(vy)));
            let mut test_exact1: f64 = 0.0_f64;
            test_exact1 = fast_pow(f64::from(vx), (isex) >> (4_u64));
            let mut test_exact2: f64 = 0.0_f64;
            test_exact2 = f64::from_bits(
                (u64::wrapping_add(f64::to_bits(ret), 1099511627776_u64))
                    & (18446741874686296064_u64),
            );
            test_exact2 = fast_pow(test_exact2, (isex) & ((15_i32) as u64));
            if (f64::to_bits(test_exact1)) == (f64::to_bits(test_exact2)) {
                ret = f64::from_bits(
                    (u64::wrapping_add(f64::to_bits(ret), (1_u64) << ((40_i32) as u64)))
                        & ((16777214_u64) << ((40_i32) as u64)),
                );
                let _: () = set_flag(flag);
            }
        } else {
            ret = exp_in_pow((log_in_pow(f64::from(vx))) * (f64::from(vy)));
        }
    }
    ret = f64::from_bits(u64::wrapping_add(f64::to_bits(ret), sign));
    return (ret) as f16;
}
#[cfg(test)]
mod tests {
    #[test]
    fn exhaustive() {
        for b1 in 0..=u16::MAX {
            for b2 in 0..=u16::MAX {
                let x1 = f16::from_bits(b1);
                let x2 = f16::from_bits(b2);
                let y1 = super::cr_powf16(x1, x2);
                let y2 = core_math::powf16(x1, x2);
                assert!(
                    (y1.to_bits() == y2.to_bits()) || (y1.is_nan() && y2.is_nan()),
                    "powf16({x1} @ {b1:#04x}, {x2} @ {b2:#04x}) = ({y1} @ {y1b:#04x}) vs ({y2} @ {y2b:#04x})",
                    y1b = y1.to_bits(),
                    y2b = y2.to_bits()
                );
            }
        }
    }
}
