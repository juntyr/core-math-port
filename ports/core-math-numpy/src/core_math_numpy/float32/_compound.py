# Correctly-rounded compound function for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/9147dc00803ec75171c8365820862e128ea1724e/src/binary32/compound/compoundf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["compound"]

import typing

import numpy

from .. import _utils

lut_0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[18]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.4426950408889634),
        numpy.float64(2.0355273740931317e-17),
        numpy.float64(-0.7213475204444817),
        numpy.float64(-1.0177636800051583e-17),
        numpy.float64(0.4808983469629878),
        numpy.float64(2.5288808125554186e-17),
        numpy.float64(-0.36067376022224085),
        numpy.float64(-5.096856780843964e-18),
        numpy.float64(0.28853900817779266),
        numpy.float64(2.6289836446187457e-17),
        numpy.float64(-0.24044917348149364),
        numpy.float64(0.20609929155556583),
        numpy.float64(-0.180336880114796),
        numpy.float64(0.16029944899207862),
        numpy.float64(-0.14426947904986057),
        numpy.float64(0.13115406763151405),
        numpy.float64(-0.12030649210107214),
        numpy.float64(0.11105797113583867),
    ],
    shape=(18,),
    dtype=numpy.float64,
)
inv: typing.Final[
    numpy.ndarray[tuple[typing.Literal[46]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.40625),
        numpy.float64(1.375),
        numpy.float64(1.34375),
        numpy.float64(1.3125),
        numpy.float64(1.296875),
        numpy.float64(1.265625),
        numpy.float64(1.25),
        numpy.float64(1.21875),
        numpy.float64(1.203125),
        numpy.float64(1.171875),
        numpy.float64(1.15625),
        numpy.float64(1.125),
        numpy.float64(1.109375),
        numpy.float64(1.09375),
        numpy.float64(1.078125),
        numpy.float64(1.0625),
        numpy.float64(1.046875),
        numpy.float64(1.03125),
        numpy.float64(1.0),
        numpy.float64(1.0),
        numpy.float64(0.9765625),
        numpy.float64(0.9609375),
        numpy.float64(0.9453125),
        numpy.float64(0.9375),
        numpy.float64(0.921875),
        numpy.float64(0.90625),
        numpy.float64(0.89453125),
        numpy.float64(0.8828125),
        numpy.float64(0.87109375),
        numpy.float64(0.859375),
        numpy.float64(0.84765625),
        numpy.float64(0.8359375),
        numpy.float64(0.828125),
        numpy.float64(0.81640625),
        numpy.float64(0.8046875),
        numpy.float64(0.796875),
        numpy.float64(0.78515625),
        numpy.float64(0.7734375),
        numpy.float64(0.765625),
        numpy.float64(0.7578125),
        numpy.float64(0.75),
        numpy.float64(0.7421875),
        numpy.float64(0.73046875),
        numpy.float64(0.72265625),
        numpy.float64(0.71484375),
        numpy.float64(0.70703125),
    ],
    shape=(46,),
    dtype=numpy.float64,
)
log2inv: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[46], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(-0.4918530963296747), numpy.float64(1.0820682119194486e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.45943161863729726),
                numpy.float64(3.8053583859449705e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.42626475470209796),
                numpy.float64(1.9932012137193316e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.3923174227787603), numpy.float64(1.6328502208352762e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.37503943134692475),
                numpy.float64(-1.099000777384843e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.33985000288462475),
                numpy.float64(2.0897960245560436e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.32192809488736235), numpy.float64(3.717019964142682e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.28540221886224837), numpy.float64(2.726283638197372e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.2667865406949014), numpy.float64(1.148454798555715e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.22881869049588088), numpy.float64(5.967894054218645e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.20945336562894978), numpy.float64(1.747801539116594e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.16992500144231237),
                numpy.float64(1.0448980122780218e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.14974711950468206),
                numpy.float64(-3.3957331682262494e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.12928301694496647), numpy.float64(1.147571414337692e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.10852445677816905),
                numpy.float64(-5.4046572138033075e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.0874628412503394), numpy.float64(-6.765321226991275e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.06608919045777244), numpy.float64(4.130247852756734e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.044394119358453436),
                numpy.float64(-1.3338680039226223e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [
                numpy.float64(0.034215715337912955),
                numpy.float64(1.1151059892428047e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.057485494660760125),
                numpy.float64(1.1745696149950948e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.08113676272540549), numpy.float64(7.610716771889941e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.09310940439148147), numpy.float64(5.596192057804377e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.11735695063815874), numpy.float64(5.45905252946375e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.14201900487242788), numpy.float64(-4.898294009682521e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.16079621190305607), numpy.float64(-7.518564749957147e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.1798210375848123), numpy.float64(-7.144809625324702e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.19910010007969528),
                numpy.float64(-1.3263604826229526e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2186402864753404), numpy.float64(7.522378350087652e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2384487675555207), numpy.float64(-7.16757233710703e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.25853301359885306),
                numpy.float64(-4.3007535189465375e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2720795454368008), numpy.float64(2.476475356878588e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.29264086791911725), numpy.float64(-3.485682515565736e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.31349947281678164),
                numpy.float64(-2.4630201066282264e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3275746580285044), numpy.float64(2.6214744450027748e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.34894830882107136), numpy.float64(2.32325257219613e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.37064337992039037), numpy.float64(1.0829515961374715e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.38529015588479176), numpy.float64(2.2208024293925304e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4000871578128723), numpy.float64(2.4103897311490816e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4150374992788438), numpy.float64(5.224490061390109e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.43014439166905216), numpy.float64(-3.494516357745965e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4531055401123633), numpy.float64(2.1370790227232135e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.46861853948368787), numpy.float64(2.119503535530862e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4843001617159575), numpy.float64(1.9794762178834054e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5001541129167947), numpy.float64(-4.028869598543938e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        46,
        2,
    ),
    dtype=numpy.float64,
)
exp2_T: typing.Final[
    numpy.ndarray[tuple[typing.Literal[33]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(-0.5),
        numpy.float64(-0.46875),
        numpy.float64(-0.4375),
        numpy.float64(-0.40625),
        numpy.float64(-0.375),
        numpy.float64(-0.34375),
        numpy.float64(-0.3125),
        numpy.float64(-0.28125),
        numpy.float64(-0.25),
        numpy.float64(-0.21875),
        numpy.float64(-0.1875),
        numpy.float64(-0.15625),
        numpy.float64(-0.125),
        numpy.float64(-0.09375),
        numpy.float64(-0.0625),
        numpy.float64(-0.03125),
        numpy.float64(0.0),
        numpy.float64(0.03125),
        numpy.float64(0.0625),
        numpy.float64(0.09375),
        numpy.float64(0.125),
        numpy.float64(0.15625),
        numpy.float64(0.1875),
        numpy.float64(0.21875),
        numpy.float64(0.25),
        numpy.float64(0.28125),
        numpy.float64(0.3125),
        numpy.float64(0.34375),
        numpy.float64(0.375),
        numpy.float64(0.40625),
        numpy.float64(0.4375),
        numpy.float64(0.46875),
        numpy.float64(0.5),
    ],
    shape=(33,),
    dtype=numpy.float64,
)
exp2_U: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[33], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.7071067811865476), numpy.float64(-4.833646656726457e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7225904034885233), numpy.float64(-1.5118790674969937e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7384130729697497), numpy.float64(-1.741997278446398e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7545822137967114), numpy.float64(-5.082276638771475e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7711054127039704), numpy.float64(3.9749174048488104e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7879904225539432), numpy.float64(-5.068458235639152e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8052451659746271), numpy.float64(1.2353596284898944e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8228777390769825), numpy.float64(-5.062839956837386e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8408964152537145), numpy.float64(4.099505010290748e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.859309649061239), numpy.float64(-9.256902091315555e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8781260801866497), numpy.float64(1.4800703477244367e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8973545375015536), numpy.float64(9.113729213956043e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9170040432046712), numpy.float64(1.6415536121228136e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.93708381705515), numpy.float64(-3.061381706502071e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9576032806985737), numpy.float64(-5.3099730280979813e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9785720620877001), numpy.float64(4.480383895518334e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(1.0218971486541166), numpy.float64(5.109225028973444e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0442737824274138), numpy.float64(8.551889705537965e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0671404006768237), numpy.float64(-7.899853966841582e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0905077326652577), numpy.float64(-3.046782079812471e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1143867425958924), numpy.float64(1.0410278456845571e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1387886347566916), numpy.float64(8.912812676025408e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1637248587775775), numpy.float64(3.8292048369240935e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.189207115002721), numpy.float64(3.982015231465646e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.215247359980469), numpy.float64(-7.712630692681488e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.241857812073484), numpy.float64(4.658027591836937e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2690509571917332), numpy.float64(2.667932131342186e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2968395546510096), numpy.float64(2.5382502794888315e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3252366431597413), numpy.float64(-2.8587312100388614e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3542555469368927), numpy.float64(7.70094837980299e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.383909881963832), numpy.float64(-6.770511658794786e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4142135623730951), numpy.float64(-9.667293313452913e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        33,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.uint64]]
] = _utils.stack_into(
    [
        numpy.uint64(0),
        numpy.uint64(16777215),
        numpy.uint64(5791),
        numpy.uint64(321),
        numpy.uint64(75),
        numpy.uint64(31),
        numpy.uint64(17),
        numpy.uint64(11),
        numpy.uint64(7),
        numpy.uint64(5),
        numpy.uint64(5),
        numpy.uint64(3),
        numpy.uint64(3),
        numpy.uint64(3),
        numpy.uint64(3),
        numpy.uint64(3),
    ],
    shape=(16,),
    dtype=numpy.uint64,
)
lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(8.744365362193872e-26), numpy.float64(4.861355328424485e-29)],
    shape=(2,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5: typing.Final[
    numpy.ndarray[tuple[typing.Literal[158]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(536870912.0),
        numpy.float64(268435456.0),
        numpy.float64(134217728.0),
        numpy.float64(67108864.0),
        numpy.float64(33554432.0),
        numpy.float64(16777216.0),
        numpy.float64(8388608.0),
        numpy.float64(4194304.0),
        numpy.float64(2097152.0),
        numpy.float64(1048576.0),
        numpy.float64(524288.0),
        numpy.float64(262144.0),
        numpy.float64(131072.0),
        numpy.float64(65536.0),
        numpy.float64(32768.0),
        numpy.float64(16384.0),
        numpy.float64(8192.0),
        numpy.float64(4096.0),
        numpy.float64(2048.0),
        numpy.float64(1024.0),
        numpy.float64(512.0),
        numpy.float64(256.0),
        numpy.float64(128.0),
        numpy.float64(64.0),
        numpy.float64(32.0),
        numpy.float64(16.0),
        numpy.float64(8.0),
        numpy.float64(4.0),
        numpy.float64(2.0),
        numpy.float64(1.0),
        numpy.float64(0.5),
        numpy.float64(0.25),
        numpy.float64(0.125),
        numpy.float64(0.0625),
        numpy.float64(0.03125),
        numpy.float64(0.015625),
        numpy.float64(0.0078125),
        numpy.float64(0.00390625),
        numpy.float64(0.001953125),
        numpy.float64(0.0009765625),
        numpy.float64(0.00048828125),
        numpy.float64(0.000244140625),
        numpy.float64(0.0001220703125),
        numpy.float64(6.103515625e-5),
        numpy.float64(3.0517578125e-5),
        numpy.float64(1.52587890625e-5),
        numpy.float64(7.62939453125e-6),
        numpy.float64(3.814697265625e-6),
        numpy.float64(1.9073486328125e-6),
        numpy.float64(9.5367431640625e-7),
        numpy.float64(4.76837158203125e-7),
        numpy.float64(2.384185791015625e-7),
        numpy.float64(1.1920928955078125e-7),
        numpy.float64(5.960464477539063e-8),
        numpy.float64(2.9802322387695313e-8),
        numpy.float64(1.4901161193847656e-8),
        numpy.float64(7.450580596923828e-9),
        numpy.float64(3.725290298461914e-9),
        numpy.float64(1.862645149230957e-9),
        numpy.float64(9.313225746154785e-10),
        numpy.float64(4.656612873077393e-10),
        numpy.float64(2.3283064365386963e-10),
        numpy.float64(1.1641532182693481e-10),
        numpy.float64(5.820766091346741e-11),
        numpy.float64(2.9103830456733704e-11),
        numpy.float64(1.4551915228366852e-11),
        numpy.float64(7.275957614183426e-12),
        numpy.float64(3.637978807091713e-12),
        numpy.float64(1.8189894035458565e-12),
        numpy.float64(9.094947017729282e-13),
        numpy.float64(4.547473508864641e-13),
        numpy.float64(2.2737367544323206e-13),
        numpy.float64(1.1368683772161603e-13),
        numpy.float64(5.684341886080802e-14),
        numpy.float64(2.842170943040401e-14),
        numpy.float64(1.4210854715202004e-14),
        numpy.float64(7.105427357601002e-15),
        numpy.float64(3.552713678800501e-15),
        numpy.float64(1.7763568394002505e-15),
        numpy.float64(8.881784197001252e-16),
        numpy.float64(4.440892098500626e-16),
        numpy.float64(2.220446049250313e-16),
        numpy.float64(1.1102230246251565e-16),
        numpy.float64(5.551115123125783e-17),
        numpy.float64(2.7755575615628914e-17),
        numpy.float64(1.3877787807814457e-17),
        numpy.float64(6.938893903907228e-18),
        numpy.float64(3.469446951953614e-18),
        numpy.float64(1.734723475976807e-18),
        numpy.float64(8.673617379884035e-19),
        numpy.float64(4.336808689942018e-19),
        numpy.float64(2.168404344971009e-19),
        numpy.float64(1.0842021724855044e-19),
        numpy.float64(5.421010862427522e-20),
        numpy.float64(2.710505431213761e-20),
        numpy.float64(1.3552527156068805e-20),
        numpy.float64(6.776263578034403e-21),
        numpy.float64(3.3881317890172014e-21),
        numpy.float64(1.6940658945086007e-21),
        numpy.float64(8.470329472543003e-22),
        numpy.float64(4.235164736271502e-22),
        numpy.float64(2.117582368135751e-22),
        numpy.float64(1.0587911840678754e-22),
        numpy.float64(5.293955920339377e-23),
        numpy.float64(2.6469779601696886e-23),
        numpy.float64(1.3234889800848443e-23),
        numpy.float64(6.617444900424222e-24),
        numpy.float64(3.308722450212111e-24),
        numpy.float64(1.6543612251060553e-24),
        numpy.float64(8.271806125530277e-25),
        numpy.float64(4.1359030627651384e-25),
        numpy.float64(2.0679515313825692e-25),
        numpy.float64(1.0339757656912846e-25),
        numpy.float64(5.169878828456423e-26),
        numpy.float64(2.5849394142282115e-26),
        numpy.float64(1.2924697071141057e-26),
        numpy.float64(6.462348535570529e-27),
        numpy.float64(3.2311742677852644e-27),
        numpy.float64(1.6155871338926322e-27),
        numpy.float64(8.077935669463161e-28),
        numpy.float64(4.0389678347315804e-28),
        numpy.float64(2.0194839173657902e-28),
        numpy.float64(1.0097419586828951e-28),
        numpy.float64(5.048709793414476e-29),
        numpy.float64(2.524354896707238e-29),
        numpy.float64(1.262177448353619e-29),
        numpy.float64(6.310887241768095e-30),
        numpy.float64(3.1554436208840472e-30),
        numpy.float64(1.5777218104420236e-30),
        numpy.float64(7.888609052210118e-31),
        numpy.float64(3.944304526105059e-31),
        numpy.float64(1.9721522630525295e-31),
        numpy.float64(9.860761315262648e-32),
        numpy.float64(4.930380657631324e-32),
        numpy.float64(2.465190328815662e-32),
        numpy.float64(1.232595164407831e-32),
        numpy.float64(6.162975822039155e-33),
        numpy.float64(3.0814879110195774e-33),
        numpy.float64(1.5407439555097887e-33),
        numpy.float64(7.703719777548943e-34),
        numpy.float64(3.851859888774472e-34),
        numpy.float64(1.925929944387236e-34),
        numpy.float64(9.62964972193618e-35),
        numpy.float64(4.81482486096809e-35),
        numpy.float64(2.407412430484045e-35),
        numpy.float64(1.2037062152420224e-35),
        numpy.float64(6.018531076210112e-36),
        numpy.float64(3.009265538105056e-36),
        numpy.float64(1.504632769052528e-36),
        numpy.float64(7.52316384526264e-37),
        numpy.float64(3.76158192263132e-37),
        numpy.float64(1.88079096131566e-37),
        numpy.float64(9.4039548065783e-38),
        numpy.float64(4.70197740328915e-38),
        numpy.float64(2.350988701644575e-38),
        numpy.float64(1.1754943508222875e-38),
        numpy.float64(5.877471754111438e-39),
        numpy.float64(2.938735877055719e-39),
    ],
    shape=(158,),
    dtype=numpy.float64,
)


def get_flag() -> None:
    flag: None = None
    return flag


def set_flag(flag: None) -> None:
    pass


def is_signalingf(x: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.int32]:
    x = numpy.array(x, copy=True)
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    u = numpy.array(x)
    u = numpy.array(
        (((u).view(numpy.uint32)) ^ (numpy.uint32(4194304))).view(numpy.float32)
    )
    return numpy.array(
        (
            (((u).view(numpy.uint32)) & (numpy.uint32(2147483647)))
            > (numpy.uint32(2143289344))
        ).astype(numpy.int32, casting="safe")
    )


def isint(y: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.int32]:
    y = numpy.array(y, copy=True)
    wy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    wy = numpy.array(y)
    ey: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    ey = numpy.array(
        (
            ((((wy).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255)))
            - (numpy.uint32(127))
        ).view(numpy.int32)
    )
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    s = numpy.array((ey) + (numpy.int32(9)))
    if (ey) >= (numpy.int32(0)):
        if (s) >= (numpy.int32(32)):
            return numpy.array(numpy.int32(1))

        return numpy.array(
            (
                (((wy).view(numpy.uint32)) << ((s).view(numpy.uint32)))
                == (numpy.uint32(0))
            ).astype(numpy.int32, casting="safe")
        )

    if (((wy).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(0)):
        return numpy.array(numpy.int32(1))

    return numpy.array(numpy.int32(0))


def fast_two_sum(
    s: _utils.Scalar[numpy.float64],
    t: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    s[()] = (a) + (b)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    e = numpy.array((s) - (a))
    t[()] = (b) - (e)


def a_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    hi[()] = (a) * (b)
    lo[()] = _utils.mul_add_float64(numpy.array(a), numpy.array(b), numpy.array(-(hi)))


def s_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    a_mul(hi, lo, a, bh)
    lo[()] = _utils.mul_add_float64(numpy.array(a), numpy.array(bl), numpy.array(lo))


def d_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    ah: _utils.Scalar[numpy.float64],
    al: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    ah = numpy.array(ah, copy=True)
    al = numpy.array(al, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a_mul(hi, s, ah, bh)
    t = numpy.array(
        _utils.mul_add_float64(numpy.array(al), numpy.array(bh), numpy.array(s))
    )
    lo[()] = _utils.mul_add_float64(numpy.array(ah), numpy.array(bl), numpy.array(t))


def p1(z: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    z = numpy.array(z, copy=True)
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c5 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(-0.24052620964966426)),
            numpy.array(z),
            numpy.array(numpy.float64(0.28853899226737745)),
        )
    )
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c3 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(-0.36067375082452474)),
            numpy.array(z),
            numpy.array(numpy.float64(0.4808983469640691)),
        )
    )
    c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c1 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(-0.721347520444768)),
            numpy.array(z),
            numpy.array(numpy.float64(1.4426950408889634)),
        )
    )
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    c5 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.2061866781489112)),
            numpy.array(z2),
            numpy.array(c5),
        )
    )
    c1 = numpy.array(
        _utils.mul_add_float64(numpy.array(c3), numpy.array(z2), numpy.array(c1))
    )
    c1 = numpy.array(
        _utils.mul_add_float64(numpy.array(c5), numpy.array(z4), numpy.array(c1))
    )
    return numpy.array((z) * (c1))


def p2(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    zh: _utils.Scalar[numpy.float64],
    zl: _utils.Scalar[numpy.float64],
) -> None:
    zh = numpy.array(zh, copy=True)
    zl = numpy.array(zl, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h[()] = numpy.float64(0.11105797113583867)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(12))
    while True:
        if (i) < (numpy.int32(7)):
            break

        h[()] = _utils.mul_add_float64(
            numpy.array(h),
            numpy.array(zh),
            numpy.array(
                (lut_0)[((numpy.int32(4)) + (i)).astype(numpy.uintp, casting="unsafe")]
            ),
        )
        i = numpy.array((i) - (numpy.int32(1)))

    s_mul(h, l, numpy.array(h), zh, zl)
    fast_two_sum(h, t, numpy.array(numpy.float64(-0.24044917348149364)), numpy.array(h))
    l[()] = (l) + (t)
    d_mul(h, l, numpy.array(h), numpy.array(l), zh, zl)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.28853900817779266)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(2.6289836446187457e-17)))
    d_mul(h, l, numpy.array(h), numpy.array(l), zh, zl)
    fast_two_sum(h, t, numpy.array(numpy.float64(-0.36067376022224085)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(-5.096856780843964e-18)))
    d_mul(h, l, numpy.array(h), numpy.array(l), zh, zl)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.4808983469629878)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(2.5288808125554186e-17)))
    d_mul(h, l, numpy.array(h), numpy.array(l), zh, zl)
    fast_two_sum(h, t, numpy.array(numpy.float64(-0.7213475204444817)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(-1.0177636800051583e-17)))
    d_mul(h, l, numpy.array(h), numpy.array(l), zh, zl)
    fast_two_sum(h, t, numpy.array(numpy.float64(1.4426950408889634)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(2.0355273740931317e-17)))
    d_mul(h, l, numpy.array(h), numpy.array(l), zh, zl)


def q1(z: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    z = numpy.array(z, copy=True)
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c3 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.009618187397453178)),
            numpy.array(z),
            numpy.array(numpy.float64(0.055504515574106836)),
        )
    )
    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c0 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.6931471805351095)),
            numpy.array(z),
            numpy.array(numpy.float64(1.0)),
        )
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(c3),
            numpy.array(z),
            numpy.array(numpy.float64(0.24022650695393627)),
        )
    )
    return numpy.array(
        _utils.mul_add_float64(numpy.array(c2), numpy.array(z2), numpy.array(c0))
    )


def q2(
    qh: _utils.Scalar[numpy.float64],
    ql: _utils.Scalar[numpy.float64],
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> None:
    h = numpy.array(h, copy=True)
    l = numpy.array(l, copy=True)
    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2 = numpy.array((h) * (h))
    c7: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c7 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(1.321548082021043e-6)),
            numpy.array(h),
            numpy.array(numpy.float64(1.5252789714172188e-5)),
        )
    )
    c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c5 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.00015403530393530196)),
            numpy.array(h),
            numpy.array(numpy.float64(0.0013333558146326069)),
        )
    )
    c5 = numpy.array(
        _utils.mul_add_float64(numpy.array(c7), numpy.array(h2), numpy.array(c5))
    )
    qh[()] = (c5) * (h)
    fast_two_sum(
        qh, ql, numpy.array(numpy.float64(0.009618129107628477)), numpy.array(qh)
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d_mul(qh, ql, numpy.array(qh), numpy.array(ql), h, l)
    fast_two_sum(
        qh, t, numpy.array(numpy.float64(0.05550410866482158)), numpy.array(qh)
    )
    ql[()] = (ql) + ((t) + (numpy.float64(-2.4715450854778426e-18)))
    d_mul(qh, ql, numpy.array(qh), numpy.array(ql), h, l)
    fast_two_sum(
        qh, t, numpy.array(numpy.float64(0.24022650695910072)), numpy.array(qh)
    )
    ql[()] = (ql) + ((t) + (numpy.float64(-9.493917425934395e-18)))
    d_mul(qh, ql, numpy.array(qh), numpy.array(ql), h, l)
    fast_two_sum(qh, t, numpy.array(numpy.float64(0.6931471805599453)), numpy.array(qh))
    ql[()] = (ql) + ((t) + (numpy.float64(2.3190455425771328e-17)))
    d_mul(qh, ql, numpy.array(qh), numpy.array(ql), h, l)
    fast_two_sum(qh, t, numpy.array(numpy.float64(1.0)), numpy.array(qh))
    ql[()] = (ql) + (t)


def _log2p1(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    u = numpy.array((numpy.float64(1.0)) + (x))
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(u)
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m = numpy.array(((v).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    e = numpy.array(
        (
            ((((v).view(numpy.uint64)) >> (numpy.uint64(52))) - (numpy.uint64(1023)))
            + (
                ((m) >= (numpy.uint64(1865452045155277))).astype(
                    numpy.uint64, casting="safe"
                )
            )
        ).view(numpy.int64)
    )
    v = numpy.array(
        (
            ((v).view(numpy.uint64))
            - (((e) * (numpy.int64(4503599627370496))).view(numpy.uint64))
        ).view(numpy.float64)
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(v)
    v = numpy.array((v) + (numpy.float64(2.0)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (
            (((v).view(numpy.uint64)) >> (numpy.uint64(45))) - (numpy.uint64(131117))
        ).astype(numpy.int32, casting="unsafe")
    )
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((inv)[(i).astype(numpy.uintp, casting="unsafe")])
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        _utils.mul_add_float64(
            numpy.array(r), numpy.array(t), numpy.array(numpy.float64(-1.0))
        )
    )
    p: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    p = numpy.array(p1(z))
    return numpy.array(
        ((e).astype(numpy.float64, casting="unsafe"))
        + (
            (((log2inv)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
            + (p)
        )
    )


def exp2_1(t: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float32]:
    t = numpy.array(t, copy=True)
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint(t))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((t) - (k))
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array((numpy.float64(3.015625)) + (r))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (
            (((v).view(numpy.uint64)) >> (numpy.uint64(46))) - (numpy.uint64(65552))
        ).astype(numpy.int32, casting="unsafe")
    )
    r = numpy.array((r) - ((exp2_T)[(i).astype(numpy.uintp, casting="unsafe")]))
    v = numpy.array(
        (((exp2_U)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        * (q1(r))
    )
    err: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    err = numpy.array(numpy.float64(5.062616992290714e-13))
    v = numpy.array(
        (
            ((v).view(numpy.uint64))
            + (
                (
                    ((k).astype(numpy.int64, casting="unsafe"))
                    * (numpy.int64(4503599627370496))
                ).view(numpy.uint64)
            )
        ).view(numpy.float64)
    )
    if (v) < (numpy.float64(1.175494350822881e-38)):
        return numpy.array(numpy.float32(-1.0))

    err = numpy.array(
        (
            (numpy.uint64(4423045007473115136))
            + (
                (
                    ((k).astype(numpy.int64, casting="unsafe"))
                    * (numpy.int64(4503599627370496))
                ).view(numpy.uint64)
            )
        ).view(numpy.float64)
    )
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(((v) - (err)).astype(numpy.float32, casting="unsafe"))
    rb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    rb = numpy.array(((v) + (err)).astype(numpy.float32, casting="unsafe"))
    if (lb) != (rb):
        return numpy.array(numpy.float32(-1.0))

    return numpy.array(lb)


def is_exact_or_midpoint(
    x: _utils.Scalar[numpy.float32],
    y: _utils.Scalar[numpy.float32],
    midpoint: _utils.Scalar[numpy.int32],
) -> _utils.Scalar[numpy.int32]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    v = numpy.array(x)
    w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    w = numpy.array(y)
    if ((((v).view(numpy.uint32)) << (numpy.uint32(1))) != (numpy.uint32(0))) and (
        (((w).view(numpy.uint32)) << (numpy.uint32(16))) != (numpy.uint32(0))
    ):
        return numpy.array(numpy.int32(0))

    if (((v).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(0)):
        return numpy.array(numpy.int32(1))

    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (
            ((((v).view(numpy.uint32)) << (numpy.uint32(1))) >> (numpy.uint32(24)))
            - (numpy.uint32(150))
        ).view(numpy.int32)
    )
    if (
        (((e) < (numpy.int32(-76))) or ((numpy.int32(30)) <= (e)))
        or ((x) == (numpy.float32(1.110223e-16)))
    ) or ((x) == (numpy.float32(-1.110223e-16))):
        return numpy.array(numpy.int32(0))

    vd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    vd = numpy.array((numpy.float64(1.0)) + ((x).astype(numpy.float64, casting="safe")))
    e = numpy.array(
        (
            ((((vd).view(numpy.uint64)) << (numpy.uint64(1))) >> (numpy.uint64(53)))
            - (numpy.uint64(1075))
        ).astype(numpy.int32, casting="unsafe")
    )
    if ((y) >= (numpy.float32(0.0))) and ((isint(y)) != (numpy.int32(0))):
        m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        m = numpy.array(((vd).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
        if (e) >= (numpy.int32(-1074)):
            m = numpy.array((m) | (numpy.uint64(4503599627370496)))
        else:
            e = numpy.array((e) + (numpy.int32(1)))

        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        t = numpy.array(
            (_utils.count_trailing_zeros_uint64(numpy.array(m))).view(numpy.int32)
        )
        m = numpy.array((m) >> ((t).astype(numpy.uint64, casting="unsafe")))
        e = numpy.array((e) + (t))
        if ((y) == (numpy.float32(0.0))) or ((y) == (numpy.float32(1.0))):
            midpoint[()] = ((m) > (numpy.uint64(16777216))).astype(
                numpy.int32, casting="safe"
            )
            return numpy.array(numpy.int32(1))

        if (m) == (numpy.uint64(1)):
            return numpy.array(
                (
                    (
                        (numpy.float32(-149.0))
                        <= ((y) * ((e).astype(numpy.float32, casting="unsafe")))
                    )
                    and (
                        ((y) * ((e).astype(numpy.float32, casting="unsafe")))
                        < (numpy.float32(128.0))
                    )
                ).astype(numpy.int32, casting="safe")
            )

        if ((y) < (numpy.float32(0.0))) or ((numpy.float32(15.0)) < (y)):
            return numpy.array(numpy.int32(0))

        y_int: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        y_int = numpy.array((y).astype(numpy.int32, casting="unsafe"))
        if (m) > ((lut_0_1_2_3)[(y_int).astype(numpy.uintp, casting="unsafe")]):
            return numpy.array(numpy.int32(0))

        my: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        my = numpy.array((m) * (m))
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        i = numpy.array(numpy.int32(2))
        while True:
            if (i) >= (y_int):
                break

            my = numpy.array((my) * (m))
            i = numpy.array((i) + (numpy.int32(1)))

        t = numpy.array(
            (numpy.int32(64))
            - ((_utils.count_leading_zeros_uint64(numpy.array(my))).view(numpy.int32))
        )
        ez: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        ez = numpy.array(((e) * (y_int)) + (t))
        if ((ez) <= (numpy.int32(-149))) or ((numpy.int32(128)) < (ez)):
            return numpy.array(numpy.int32(0))

        midpoint[()] = ((my) > (numpy.uint64(16777216))).astype(
            numpy.int32, casting="safe"
        )
        return numpy.array(
            (((e) * (y_int)) >= (numpy.int32(-149))).astype(numpy.int32, casting="safe")
        )

    n: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    n = numpy.array(((w).view(numpy.uint32)) & (numpy.uint32(8388607)))
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    f = numpy.array(
        (
            ((((w).view(numpy.uint32)) << (numpy.uint32(1))) >> (numpy.uint32(24)))
            - (numpy.uint32(150))
        ).view(numpy.int32)
    )
    if (f) >= (numpy.int32(-149)):
        n = numpy.array((n) | (numpy.uint32(8388608)))
    else:
        f = numpy.array((f) + (numpy.int32(1)))

    t_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    t_0 = numpy.array(
        (_utils.count_trailing_zeros_uint32(numpy.array(n))).view(numpy.int32)
    )
    n = numpy.array((n) >> ((t_0).view(numpy.uint32)))
    f = numpy.array((f) + (t_0))
    m_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m_0 = numpy.array(((vd).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    if (e) >= (numpy.int32(-1074)):
        m_0 = numpy.array((m_0) | (numpy.uint64(4503599627370496)))
    else:
        e = numpy.array((e) + (numpy.int32(1)))

    t_0 = numpy.array(
        (_utils.count_trailing_zeros_uint64(numpy.array(m_0))).view(numpy.int32)
    )
    m_0 = numpy.array((m_0) >> ((t_0).astype(numpy.uint64, casting="unsafe")))
    e = numpy.array((e) + (t_0))
    if (y) < (numpy.float32(0.0)):
        if (m_0) != (numpy.uint64(1)):
            return numpy.array(numpy.int32(0))

        t_0 = numpy.array(
            (
                _utils.count_trailing_zeros_uint32(numpy.array((e).view(numpy.uint32)))
            ).view(numpy.int32)
        )
        if (-(f)) > (t_0):
            return numpy.array(numpy.int32(0))

        ez_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        if (e) >= (numpy.int32(0)):
            ez_0 = numpy.array(
                (
                    (
                        (
                            (-((e) << (f)))
                            if ((f) >= (numpy.int32(0)))
                            else (-((e) >> (-(f))))
                        ).view(numpy.uint32)
                    )
                    * (n)
                ).view(numpy.int32)
            )
        else:
            ez_0 = numpy.array(
                (
                    (
                        (
                            ((-(e)) << (f))
                            if ((f) >= (numpy.int32(0)))
                            else ((-(e)) >> (-(f)))
                        ).view(numpy.uint32)
                    )
                    * (n)
                ).view(numpy.int32)
            )

        return numpy.array(
            ((numpy.int32(-149)) <= (ez_0) < (numpy.int32(128))).astype(
                numpy.int32, casting="safe"
            )
        )

    while True:
        if ((f := f + 1) - 1) == (numpy.int32(0)):
            break

        if ((e) & (numpy.int32(1))) != (numpy.int32(0)):
            return numpy.array(numpy.int32(0))

        e = numpy.array((e) // (numpy.int32(2)))
        dm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dm = numpy.array((m_0).astype(numpy.float64, casting="unsafe"))
        s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        s = numpy.array(
            _utils.round_ties_away_from_zero_float64(numpy.array(numpy.sqrt(dm)))
        )
        if ((s) * (s)) != (dm):
            return numpy.array(numpy.int32(0))

        m_0 = numpy.array((s).astype(numpy.uint64, casting="unsafe"))

    if (m_0) > (numpy.uint64(1)):
        if (numpy.uint32(15)) < (n):
            return numpy.array(numpy.int32(0))

        if (m_0) > ((lut_0_1_2_3)[(n).astype(numpy.uintp, casting="safe")]):
            return numpy.array(numpy.int32(0))

    my_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    my_0 = numpy.array((m_0).astype(numpy.uint32, casting="unsafe"))
    n0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    n0 = numpy.array(n)
    while True:
        if ((n0 := n0 - 1) + 1) <= (numpy.uint32(1)):
            break

        my_0 = numpy.array(
            (((my_0).astype(numpy.uint64, casting="safe")) * (m_0)).astype(
                numpy.uint32, casting="unsafe"
            )
        )

    t_0 = numpy.array(
        (numpy.int32(32))
        - ((_utils.count_leading_zeros_uint32(numpy.array(my_0))).view(numpy.int32))
    )
    return numpy.array(
        (
            ((numpy.int32(-149)) <= ((e) * ((n).view(numpy.int32))))
            and ((((e) * ((n).view(numpy.int32))) + (t_0)) <= (numpy.int32(128)))
        ).astype(numpy.int32, casting="safe")
    )


def exp2_2(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float32],
    y: _utils.Scalar[numpy.float32],
    exact: _utils.Scalar[numpy.int32],
    flag: None,
) -> _utils.Scalar[numpy.float32]:
    h = numpy.array(h, copy=True)
    l = numpy.array(l, copy=True)
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    exact = numpy.array(exact, copy=True)
    if (y) == (numpy.float32(1.0)):
        set_flag(flag)
        res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        res = numpy.array((numpy.float32(1.0)) + (x))
        return numpy.array(res)

    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint(h))
    if ((k) == (numpy.float64(0.0))) and (
        (numpy.abs(h)) <= (numpy.float64(4.299566335638736e-8))
    ):
        return numpy.array(
            ((numpy.float64(1.0)) + ((h) * (numpy.float64(0.5)))).astype(
                numpy.float32, casting="unsafe"
            )
        )

    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((h) - (k))
    fast_two_sum(h, l, r, l)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array((numpy.float64(3.015625)) + (h))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (
            (((v).view(numpy.uint64)) >> (numpy.uint64(46))) - (numpy.uint64(65552))
        ).astype(numpy.int32, casting="unsafe")
    )
    h = numpy.array((h) - ((exp2_T)[(i).astype(numpy.uintp, casting="unsafe")]))
    fast_two_sum(h, l, h, l)
    qh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q2(qh, ql, h, l)
    d_mul(
        qh,
        ql,
        numpy.array(
            ((exp2_U)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ),
        numpy.array(
            ((exp2_U)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        ),
        qh,
        ql,
    )
    fast_two_sum(qh, ql, qh, ql)
    w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    w = numpy.array(qh)
    if ((((w).view(numpy.uint64)) + (numpy.uint64(1))) & (numpy.uint64(268435455))) <= (
        numpy.uint64(2)
    ):
        small: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        small = numpy.array(
            (
                (((k) == (numpy.float64(0.0))) and ((i) == (numpy.int32(16))))
                and ((numpy.abs(h)) <= (numpy.float64(3.814697265625e-6)))
            ).astype(numpy.int32, casting="safe")
        )
        err: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        err = numpy.array(
            (lut_0_1_2_3_4)[(small).astype(numpy.uintp, casting="unsafe")]
        )
        v = numpy.array((qh) + ((ql) - (err)))
        v = numpy.array(
            (
                ((v).view(numpy.uint64))
                + (
                    (
                        ((k).astype(numpy.int64, casting="unsafe"))
                        * (numpy.int64(4503599627370496))
                    ).view(numpy.uint64)
                )
            ).view(numpy.float64)
        )
        w = numpy.array((qh) + ((ql) + (err)))
        w = numpy.array(
            (
                ((w).view(numpy.uint64))
                + (
                    (
                        ((k).astype(numpy.int64, casting="unsafe"))
                        * (numpy.int64(4503599627370496))
                    ).view(numpy.uint64)
                )
            ).view(numpy.float64)
        )
        left: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        right: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        if (exact) != (numpy.int32(0)):
            vtz: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            vtz = numpy.array(
                (
                    _utils.count_trailing_zeros_uint64(
                        numpy.array((v).view(numpy.uint64))
                    )
                ).view(numpy.int32)
            )
            wtz: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            wtz = numpy.array(
                (
                    _utils.count_trailing_zeros_uint64(
                        numpy.array((w).view(numpy.uint64))
                    )
                ).view(numpy.int32)
            )
            set_flag(flag)
            return numpy.array(
                ((v) if ((vtz) >= (wtz)) else (w)).astype(
                    numpy.float32, casting="unsafe"
                )
            )

        left = numpy.array((v).astype(numpy.float32, casting="unsafe"))
        right = numpy.array((w).astype(numpy.float32, casting="unsafe"))
        if (left) != (right):
            print(
                "Rounding test of accurate path failed for compound(%a,%a)\n"
                % (
                    (x).astype(numpy.float64, casting="safe"),
                    (y).astype(numpy.float64, casting="safe"),
                ),
                end="",
            )
            print("Please report the above to core-math@inria.fr\n", end="")
            raise RuntimeError()

    v = numpy.array((qh) + (ql))
    if (
        ((((w).view(numpy.uint64)) << (numpy.uint64(36))) == (numpy.uint64(0)))
        and ((v) == (qh))
    ) and ((ql) != (numpy.float64(0.0))):
        v = numpy.array(
            (
                ((v).view(numpy.uint64))
                + (
                    (
                        (numpy.int32(1))
                        if ((ql) > (numpy.float64(0.0)))
                        else (numpy.int32(-1))
                    ).astype(numpy.uint64, casting="unsafe")
                )
            ).view(numpy.float64)
        )

    v = numpy.array(
        (
            ((v).view(numpy.uint64))
            + (
                (
                    ((k).astype(numpy.int64, casting="unsafe"))
                    * (numpy.int64(4503599627370496))
                ).view(numpy.uint64)
            )
        ).view(numpy.float64)
    )
    res_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    res_0 = numpy.array((v).astype(numpy.float32, casting="unsafe"))
    return numpy.array(res_0)


def log2p1_accurate(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
) -> None:
    x = numpy.array(x, copy=True)
    if (numpy.float64(1.0)) >= (x):
        if (numpy.abs(x)) >= (numpy.float64(1.1102230246251565e-16)):
            fast_two_sum(h, l, numpy.array(numpy.float64(1.0)), x)
        else:
            h[()] = numpy.float64(1.0)
            l[()] = x

    else:
        fast_two_sum(h, l, x, numpy.array(numpy.float64(1.0)))

    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(h)
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m = numpy.array(((v).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    e = numpy.array(
        (
            ((((v).view(numpy.uint64)) >> (numpy.uint64(52))) - (numpy.uint64(1023)))
            + (
                ((m) >= (numpy.uint64(1865452045155277))).astype(
                    numpy.uint64, casting="safe"
                )
            )
        ).view(numpy.int64)
    )
    h[()] = (h) * (
        (lut_0_1_2_3_4_5)[
            ((e) + (numpy.int64(29))).astype(numpy.uintp, casting="unsafe")
        ]
    )
    l[()] = (l) * (
        (lut_0_1_2_3_4_5)[
            ((e) + (numpy.int64(29))).astype(numpy.uintp, casting="unsafe")
        ]
    )
    v = numpy.array((numpy.float64(2.0)) + (h))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (
            (((v).view(numpy.uint64)) >> (numpy.uint64(45))) - (numpy.uint64(131117))
        ).astype(numpy.int32, casting="unsafe")
    )
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((inv)[(i).astype(numpy.uintp, casting="unsafe")])
    zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zh = numpy.array(
        _utils.mul_add_float64(
            numpy.array(r), numpy.array(h), numpy.array(numpy.float64(-1.0))
        )
    )
    zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zl = numpy.array((r) * (l))
    fast_two_sum(zh, zl, zh, zl)
    ph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    p2(ph, pl, zh, zl)
    fast_two_sum(
        h,
        l,
        numpy.array((e).astype(numpy.float64, casting="unsafe")),
        numpy.array(
            ((log2inv)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ),
    )
    l[()] = (l) + (
        ((log2inv)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fast_two_sum(h, t, numpy.array(h), ph)
    l[()] = (l) + ((t) + (pl))


def accurate_path(
    x: _utils.Scalar[numpy.float32],
    y: _utils.Scalar[numpy.float32],
    exact: _utils.Scalar[numpy.int32],
    flag: None,
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    exact = numpy.array(exact, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ax = numpy.array(x)
    if ((x) >= (numpy.float32(1.2089258e24))) and (
        (((ax).view(numpy.uint32)) & (numpy.uint32(8388607))) == (numpy.uint32(0))
    ):
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        e = numpy.array(
            (
                (((ax).view(numpy.uint32)) >> (numpy.uint32(23))) - (numpy.uint32(127))
            ).view(numpy.int32)
        )
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        f = numpy.array(
            (((e).astype(numpy.float32, casting="unsafe")) * (y)).astype(
                numpy.int32, casting="unsafe"
            )
        )
        if (
            (
                ((f).astype(numpy.float64, casting="safe"))
                == (
                    ((e).astype(numpy.float64, casting="safe"))
                    * ((y).astype(numpy.float64, casting="safe"))
                )
            )
            and ((numpy.int32(-149)) <= (f))
        ) and ((f) <= (numpy.int32(127))):
            ret: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ret = numpy.array(
                (
                    (((f) + (numpy.int32(1023))).astype(numpy.uint64, casting="unsafe"))
                    << (numpy.uint64(52))
                ).view(numpy.float64)
            )
            retf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            retf = numpy.array(
                (
                    (ret)
                    * (
                        (numpy.float64(1.0000000149011612))
                        if ((y) > (numpy.float32(0.0)))
                        else (numpy.float64(0.9999999850988388))
                    )
                ).astype(numpy.float32, casting="unsafe")
            )
            return numpy.array((retf).astype(numpy.float64, casting="safe"))

    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    log2p1_accurate(h, l, numpy.array((x).astype(numpy.float64, casting="safe")))
    s_mul(h, l, numpy.array((y).astype(numpy.float64, casting="safe")), h, l)
    return numpy.array(
        (exp2_2(h, l, x, y, exact, flag)).astype(numpy.float64, casting="safe")
    )


def as_compoundf_special(
    x: _utils.Scalar[numpy.float32], y: _utils.Scalar[numpy.float32]
) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    nx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    nx = numpy.array(x)
    ny: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ny = numpy.array(y)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((nx).view(numpy.uint32)) << (numpy.uint32(1)))
    ay: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ay = numpy.array(((ny).view(numpy.uint32)) << (numpy.uint32(1)))
    if ((ax) == (numpy.uint32(0))) or ((ay) == (numpy.uint32(0))):
        if (ax) == (numpy.uint32(0)):
            return numpy.array(
                ((x) + (y))
                if ((is_signalingf(y)) != (numpy.int32(0)))
                else (numpy.float32(1.0))
            )

        if (ay) == (numpy.uint32(0)):
            if (is_signalingf(x)) != (numpy.int32(0)):
                return numpy.array((x) + (y))

            if (x) < (numpy.float32(-1.0)):
                return numpy.array(numpy.uint32(2143289344).view(numpy.float32))
            else:
                return numpy.array(numpy.float32(1.0))

    if (ay) >= (numpy.uint32(4278190080)):
        if (ax) > (numpy.uint32(4278190080)):
            return numpy.array((x) + (y))

        if (ay) == (numpy.uint32(4278190080)):
            if ((nx).view(numpy.uint32)) > (numpy.uint32(3212836864)):
                return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

            sy: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            sy = numpy.array(
                (((ny).view(numpy.uint32)) >> (numpy.uint32(31))).view(numpy.int32)
            )
            if ((nx).view(numpy.uint32)) == (numpy.uint32(3212836864)):
                if (sy) == (numpy.int32(0)):
                    return numpy.array(numpy.float32(0.0))
                else:
                    return numpy.array(-(y))

            if (x) < (numpy.float32(0.0)):
                if (sy) == (numpy.int32(0)):
                    return numpy.array(numpy.float32(0.0))
                else:
                    return numpy.array(-(y))

            if (x) > (numpy.float32(0.0)):
                if (sy) != (numpy.int32(0)):
                    return numpy.array(numpy.float32(0.0))
                else:
                    return numpy.array(y)

            return numpy.array(numpy.float32(1.0))

        return numpy.array((x) + (y))

    if ((nx).view(numpy.uint32)) >= (numpy.uint32(2139095040)):
        if (ax) == (numpy.uint32(4278190080)):
            if (((nx).view(numpy.uint32)) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

            return numpy.array(
                ((numpy.float32(1.0)) / (x))
                if (
                    (((ny).view(numpy.uint32)) >> (numpy.uint32(31)))
                    != (numpy.uint32(0))
                )
                else (x)
            )

        if (ax) > (numpy.uint32(4278190080)):
            return numpy.array((x) + (y))

        if ((nx).view(numpy.uint32)) > (numpy.uint32(3212836864)):
            return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

        if (((ny).view(numpy.uint32)) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            return numpy.array(numpy.float32(numpy.inf))
        else:
            return numpy.array(numpy.float32(0.0))

    return numpy.array(numpy.float32(0.0))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def compound(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
    y: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded compound function for binary32 values."""
    return compound_vectorised(x, y)  # type: ignore[return-value]


def compound_scalar(
    x: _utils.Scalar[numpy.float32], y: _utils.Scalar[numpy.float32]
) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    nx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    nx = numpy.array(x)
    ny: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ny = numpy.array(y)
    if ((nx).view(numpy.uint32)) >= (numpy.uint32(3212836864)):
        return numpy.array(as_compoundf_special(x, y))

    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((nx).view(numpy.uint32)) << (numpy.uint32(1)))
    ay: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ay = numpy.array(((ny).view(numpy.uint32)) << (numpy.uint32(1)))
    if (
        (((ax) == (numpy.uint32(0))) or ((ax) >= (numpy.uint32(4278190080))))
        or ((ay) == (numpy.uint32(0)))
    ) or ((ay) >= (numpy.uint32(4278190080))):
        return numpy.array(as_compoundf_special(x, y))

    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xd = numpy.array((x).astype(numpy.float64, casting="safe"))
    yd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yd = numpy.array((y).astype(numpy.float64, casting="safe"))
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tx = numpy.array(xd)
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ty = numpy.array(yd)
    flag: None = None
    flag = get_flag()  # type: ignore[func-returns-value]
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (ax) < (numpy.uint32(1644167168)):
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t = numpy.array((xd) - (((xd) * (xd)) * (numpy.float64(0.5))))
        l = numpy.array((numpy.float64(1.4426950408889634)) * (t))
    else:
        l = numpy.array(_log2p1(tx))

    t_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t_0 = numpy.array((l) * (ty))
    if (((t_0).view(numpy.uint64)) << (numpy.uint64(1))) >= (
        numpy.uint64(9277415232383221760)
    ):
        if ((t_0).view(numpy.uint64)) >= (numpy.uint64(13862853709232340992)):
            return numpy.array(numpy.float32(0.0))
        else:
            if (((t_0).view(numpy.uint64)) >> (numpy.uint64(63))) == (numpy.uint64(0)):
                return numpy.array(numpy.float32(numpy.inf))

    if (((t_0).view(numpy.uint64)) << (numpy.uint64(1))) <= (
        numpy.uint64(8993172298867517874)
    ):
        return numpy.array(numpy.float32(1.0))

    midpoint: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    midpoint = numpy.array(numpy.int32(0))
    exact: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    exact = numpy.array(is_exact_or_midpoint(x, y, midpoint))
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    res = numpy.array(exp2_1(t_0))
    if (res) != (numpy.float32(-1.0)):
        if ((exact) != (numpy.int32(0))) and ((midpoint) == (numpy.int32(0))):
            set_flag(flag)

        return numpy.array(res)

    set_flag(flag)
    return numpy.array(
        (accurate_path(x, y, exact, flag)).astype(numpy.float32, casting="unsafe")
    )


compound_vectorised = numpy.vectorize(
    compound_scalar, otypes=[numpy.dtype(numpy.float32)], signature="(),()->()"
)
