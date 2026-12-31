# Correctly rounded hyperbolic sine for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/sinh/sinh.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["sinh"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[3], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(7.180385960686095e-29)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5), numpy.float64(-1.523885870582321e-28)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.16666666666666666), numpy.float64(9.213309146126262e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        3,
        2,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[5], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.16666666666666666), numpy.float64(9.251858538542912e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008333333333333333),
                numpy.float64(1.1564823185149052e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0001984126984126984),
                numpy.float64(1.720553633109976e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.7557319223985893e-6),
                numpy.float64(-1.8069132505534607e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.5052108385441396e-8),
                numpy.float64(-7.738469464826113e-25),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        5,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[51], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.30299001755646715),
                numpy.float64(0.3076472398520004),
                numpy.float64(-2.1377822382698318e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.31388071487577524),
                numpy.float64(0.3190601423468649),
                numpy.float64(-1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.34514152056570635),
                numpy.float64(0.35203481330285225),
                numpy.float64(6.2592723192585165e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4201333991401245),
                numpy.float64(0.43260271067188394),
                numpy.float64(-2.465190328815662e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4296251699028713),
                numpy.float64(0.4429642251623777),
                numpy.float64(-4.930380657631324e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.45947351342208725),
                numpy.float64(0.47581205771350993),
                numpy.float64(-1.7333369499485123e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4775966244944248),
                numpy.float64(0.49596134150989307),
                numpy.float64(-6.066679324819793e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8202857465751042),
                numpy.float64(0.9154214485698429),
                numpy.float64(1.1555579666323415e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8324843825057703),
                numpy.float64(0.9320279933884077),
                numpy.float64(1.8970409952214273e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8773838938338423),
                numpy.float64(0.9943656656548412),
                numpy.float64(3.5629703971163863e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.185016339536633),
                numpy.float64(1.4824995398105343),
                numpy.float64(-5.700752635386218e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.2499400805943286),
                numpy.float64(1.601805929940096),
                numpy.float64(1.0785207688568521e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.26938426471358),
                numpy.float64(1.638828050846657),
                numpy.float64(-9.860761315262648e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4503004414888254),
                numpy.float64(2.01494785001618),
                numpy.float64(1.9721522630525295e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.714397862380115),
                numpy.float64(2.6866292599310433),
                numpy.float64(-1.9721522630525295e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.8606010575067835),
                numpy.float64(3.1360099384712994),
                numpy.float64(8.743721947518051e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9656974021850588),
                numpy.float64(3.499916026812682),
                numpy.float64(8.088905766426391e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.4011654868547234),
                numpy.float64(5.47270947657074),
                numpy.float64(3.13541394946242e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6925353234887788),
                numpy.float64(7.350681906936157),
                numpy.float64(1.9721522630525295e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.0940598027467026),
                numpy.float64(11.010582167899472),
                numpy.float64(-3.4358590207868288e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.4705864249662364),
                numpy.float64(16.062247485775032),
                numpy.float64(1.0877652325899108e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.315635076388645),
                numpy.float64(2043.6400519132815),
                numpy.float64(3.2343297114061484e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.960078282661085),
                numpy.float64(10582.226207531126),
                numpy.float64(8.077935669463161e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(10.114268934199528),
                numpy.float64(12346.424080601417),
                numpy.float64(-8.077935669463161e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(17.388333161299133),
                numpy.float64(17808492.010525286),
                numpy.float64(-6.462348535570529e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(18.05532709027637),
                numpy.float64(34697559.45436618),
                numpy.float64(2.6560252481194873e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(25.165468674093525),
                numpy.float64(42480946450.22329),
                numpy.float64(6.776263578034403e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(26.11839399977529),
                numpy.float64(110165191726.13094),
                numpy.float64(-1.4690727678941772e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(28.033688490833303),
                numpy.float64(747904632603.6691),
                numpy.float64(2.117582368135751e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(30.26039953391218),
                numpy.float64(6932574447934.166),
                numpy.float64(3.091670257478196e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(32.607090268654645),
                numpy.float64(72451833254484.55),
                numpy.float64(7.331917191433224e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(36.21680092007135),
                numpy.float64(2677483456477309.5),
                numpy.float64(2.2941717969793274e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(39.248194185756915),
                numpy.float64(5.549376156977022e16),
                numpy.float64(1.2698175844150228e-15),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(39.567072919844186),
                numpy.float64(7.633635844414822e16),
                numpy.float64(-2.0539125955565396e-15),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(60.06174039698168),
                numpy.float64(6.073687348575258e25),
                numpy.float64(5.960464477539063e-8),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(62.89131983565637),
                numpy.float64(1.028781553530319e27),
                numpy.float64(-3.0517578125e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(89.11403663154066),
                numpy.float64(2.5159637154374956e38),
                numpy.float64(-1081344.0),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(94.5946582241399),
                numpy.float64(6.038208269509039e40),
                numpy.float64(905969664.0),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(143.5266815223847),
                numpy.float64(1.0760087311882896e62),
                numpy.float64(6.833429016855299e30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(170.40063412375622),
                numpy.float64(5.046904851182803e73),
                numpy.float64(4.900066083661514e40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(170.71172754077605),
                numpy.float64(6.888604824123322e73),
                numpy.float64(2.809371221299268e42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(188.63649973560388),
                numpy.float64(4.1952797428635125e81),
                numpy.float64(-1.8487995712235922e50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(301.663664262519),
                numpy.float64(5.126663166814058e130),
                numpy.float64(1.1363451031099242e99),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(340.8075257062713),
                numpy.float64(5.126226715920517e147),
                numpy.float64(-1.785403405774125e116),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(414.48199762232366),
                numpy.float64(5.084103930744147e179),
                numpy.float64(2.557336412418861e148),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(455.12664958584196),
                numpy.float64(2.2801451094916737e197),
                numpy.float64(-1.3532732693985935e165),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(470.2797657541442),
                numpy.float64(8.687148032216733e203),
                numpy.float64(-1.2076679759428932e171),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(491.59797410203873),
                numpy.float64(1.5749162775397027e213),
                numpy.float64(-3.3455469274103006e181),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(535.5022871124662),
                numpy.float64(1.839324449670326e232),
                numpy.float64(4.0903762017695584e200),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(589.8601769026294),
                numpy.float64(7.447147019077431e255),
                numpy.float64(-2.4652512253939255e224),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(661.0515291649695),
                numpy.float64(6.165969531701819e286),
                numpy.float64(-2.2067993803420066e255),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        51,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(-1.523477860336858e-17), numpy.float64(1.0108892860517005)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.1092250289734445e-17), numpy.float64(1.0218971486541166)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.60083887402709e-18), numpy.float64(1.0330248790212284)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.551889705537964e-17), numpy.float64(1.0442737824274138)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7593257387720916e-18), numpy.float64(1.0556451783605572)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.899853966841582e-17), numpy.float64(1.0671404006768237)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.656660436056593e-17), numpy.float64(1.0787607977571199)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.046782079812471e-17), numpy.float64(1.0905077326652577)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.2660368715706944e-17), numpy.float64(1.102382583307841)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0410278456845571e-16), numpy.float64(1.1143867425958924)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.165856758795456e-17), numpy.float64(1.1265216186082418)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.912812676025407e-17), numpy.float64(1.1387886347566916)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.250710218863828e-17), numpy.float64(1.1511892299529827)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.829204836924094e-17), numpy.float64(1.1637248587775775)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.554203254218078e-17), numpy.float64(1.1763969916502812)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.982015231465646e-17), numpy.float64(1.189207115002721)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.644981499252301e-17), numpy.float64(1.202156731452703)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.712630692681488e-17), numpy.float64(1.215247359980469)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8987816313025296e-17), numpy.float64(1.22848053610687)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.658027591836937e-17), numpy.float64(1.241857812073484)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.7113898212968784e-18), numpy.float64(1.255380757024691)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.667932131342186e-18), numpy.float64(1.2690509571917332)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.713594918243561e-17), numpy.float64(1.2828700160787783)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.5382502794888315e-17), numpy.float64(1.2968395546510096)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.181536135519455e-17), numpy.float64(1.3109612115247644)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.858731210038861e-17), numpy.float64(1.3252366431597413)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.927282594831731e-17), numpy.float64(1.339667524053303)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.700948379802988e-17), numpy.float64(1.3542555469368927)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.593797919118849e-17), numpy.float64(1.3690024229745905)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.770511658794785e-17), numpy.float64(1.383909881963832)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.614213209051323e-17), numpy.float64(1.3989796725383112)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.667293313452913e-17), numpy.float64(1.4142135623730951)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2031642489053654e-17), numpy.float64(1.42961333839197)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.023758134993988e-17), numpy.float64(1.4451808069770467)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.600377186075217e-17), numpy.float64(1.460917794180647)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.4839945568927964e-17), numpy.float64(1.4768261459394993)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4192920154284036e-17), numpy.float64(1.4929077282912648)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.016455327754295e-16), numpy.float64(1.5091644275934228)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.1024941712342561e-16), numpy.float64(1.5255981507445384)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.94983480969762e-17), numpy.float64(1.5422108254079407)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.7812070533575275e-17), numpy.float64(1.559004400237837)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0136916471278304e-17), numpy.float64(1.5759808451078865)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0094406542311962e-16), numpy.float64(1.593142151342267)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.4707192569797888e-17), numpy.float64(1.6104903319492543)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.712955084707083e-17), numpy.float64(1.6280274218573478)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0125679913674774e-16), numpy.float64(1.645755478153965)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.890992696713101e-17), numpy.float64(1.6636765803267364)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.199010020581498e-17), numpy.float64(1.681792830507429)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.0237193703977e-18), numpy.float64(1.7001063537185235)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8513804182631107e-17), numpy.float64(1.718619298122478)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.164389299292957e-17), numpy.float64(1.7373338352737062)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.960140695448874e-17), numpy.float64(1.7562521603732995)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.429731796556571e-17), numpy.float64(1.7753764925265212)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.822745842791209e-17), numpy.float64(1.7947090750031072)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.969531538920349e-17), numpy.float64(1.8142521755003989)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.2831072242456266e-17), numpy.float64(1.8340080864093424)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.761887490727594e-17), numpy.float64(1.8539791250833855)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.122763413004143e-17), numpy.float64(1.8741676341103)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.40340353521653e-17), numpy.float64(1.8945759815869656)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0619946056195964e-16), numpy.float64(1.9152065613971474)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0332385960676326e-16), numpy.float64(1.9360617934922943)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.960767791036667e-17), numpy.float64(1.9571441241754002)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.0388753109278167e-17), numpy.float64(1.978456026387951)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        64,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(9.336185335478462e-17), numpy.float64(1.0001692397053021)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.141333931318957e-18), numpy.float64(1.0003385080526823)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.962424022020573e-17), numpy.float64(1.0005078050469876)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.115123297685667e-17), numpy.float64(1.0006771306930664)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.422990024586488e-17), numpy.float64(1.0008464849957674)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.8245220747761684e-17), numpy.float64(1.001015867959941)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.180424565592133e-17), numpy.float64(1.0011852795904375)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8973728416792996e-17), numpy.float64(1.0013547198921082)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.06044106726912e-17), numpy.float64(1.0015241888698057)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.17327634990032e-17), numpy.float64(1.0016936865283832)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.3307196246722662e-17), numpy.float64(1.0018632128726943)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.572692594322112e-17), numpy.float64(1.002032767907594)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.929937785484517e-17), numpy.float64(1.002202351637938)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.461377247994717e-17), numpy.float64(1.0023719640685822)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.19488324163994e-17), numpy.float64(1.0025416052043845)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.6366159286922646e-17), numpy.float64(1.0027112750502025)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.610944063243938e-17), numpy.float64(1.0028809736108952)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7530784779823324e-17), numpy.float64(1.0030507008913223)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.753923525628267e-17), numpy.float64(1.0032204568963443)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.684922005117958e-18), numpy.float64(1.0033902416308227)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.490035430981776e-17), numpy.float64(1.0035600550996193)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.710380605818421e-17), numpy.float64(1.0037298973075977)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.4958916958571545e-17), numpy.float64(1.003899768259621)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.753787549840241e-17), numpy.float64(1.004069667960554)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0576221196292857e-16), numpy.float64(1.0042395964152628)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.209188738127126e-17), numpy.float64(1.0044095536286128)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.6700166857554785e-17), numpy.float64(1.0045795396054717)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.6231463554124514e-17), numpy.float64(1.0047495543507072)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.3028539278028114e-17), numpy.float64(1.004919597869188)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6418046976773032e-17), numpy.float64(1.0050896701657839)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.726698431828413e-17), numpy.float64(1.005259771245365)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.499186535455033e-17), numpy.float64(1.0054299011128027)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.680931314444582e-17), numpy.float64(1.0056000597729693)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.0005474910301175e-17), numpy.float64(1.005770247230737)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.190499111509974e-17), numpy.float64(1.00594046349098)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.3908068671065786e-17), numpy.float64(1.006110708558573)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.14020864257305e-17), numpy.float64(1.006280982438391)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.762151043749534e-17), numpy.float64(1.00645128513531)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.745278477310458e-17), numpy.float64(1.0066216166542072)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8998557240346293e-17), numpy.float64(1.0067919769999607)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.637430032316406e-17), numpy.float64(1.006962366177449)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2528654462453979e-17), numpy.float64(1.0071327841915512)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.020578887843694e-17), numpy.float64(1.007303231047148)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.8693942586085655e-17), numpy.float64(1.0074737067491204)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.224029937687454e-17), numpy.float64(1.0076442113023503)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.361543551478456e-17), numpy.float64(1.0078147447117207)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.65251323306195e-17), numpy.float64(1.007985306982115)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.252058756084308e-17), numpy.float64(1.0081558981184175)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.917232268060916e-17), numpy.float64(1.0083265181255139)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.136047404162522e-17), numpy.float64(1.0084971670082898)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.7268683712243217e-17), numpy.float64(1.0086678447716324)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.619954693673941e-17), numpy.float64(1.0088385514204294)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.56545690151302e-17), numpy.float64(1.0090092869595693)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.717310013708818e-17), numpy.float64(1.0091800513939415)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.062572406825526e-17), numpy.float64(1.0093508447284363)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.432141230342882e-17), numpy.float64(1.0095216669679448)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.566818801313411e-17), numpy.float64(1.0096925181173586)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.1043695780393687e-16), numpy.float64(1.0098633981815708)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.767317427160398e-17), numpy.float64(1.0100343071654745)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.8354849784403835e-18), numpy.float64(1.0102052450739643)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.015121289715441e-17), numpy.float64(1.0103762119119353)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.161802873619573e-17), numpy.float64(1.0105472076842836)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0504659134084051e-16), numpy.float64(1.010718232395906)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        64,
        2,
    ),
    dtype=numpy.float64,
)


def fasttwosum(
    x: _utils.Scalar[numpy.float64],
    y: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x) + (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((s) - (x))
    e[()] = (y) - (z)
    return numpy.array(s)


def muldd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((xh) * (ch))
    l[()] = (
        (_utils.mul_add_float64(numpy.array(xh), numpy.array(ch), numpy.array(-(h))))
        + ((xh) * (cl))
    ) + ((xl) * (ch))
    return numpy.array(h)


def mulddd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((xh) * (ch))
    l[()] = (
        _utils.mul_add_float64(numpy.array(xh), numpy.array(ch), numpy.array(-(h)))
    ) + ((xl) * (ch))
    return numpy.array(h)


def polydd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        fasttwosum(
            numpy.array(
                ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(l),
            cl,
        )
    )
    cl = numpy.array(
        (cl) + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd(xh, xl, ch, cl, cl))
        ch = numpy.array(
            fasttwosum(
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
                ),
                ch,
                e,
            )
        )
        cl = numpy.array(
            (
                (cl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            )
            + (e)
        )

    l[()] = cl
    return numpy.array(ch)


def as_exp_accurate(
    x: _utils.Scalar[numpy.float64],
    t: _utils.Scalar[numpy.float64],
    th: _utils.Scalar[numpy.float64],
    tl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t = numpy.array(t, copy=True)
    th = numpy.array(th, copy=True)
    tl = numpy.array(tl, copy=True)
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dx = numpy.array((x) - ((numpy.float64(0.00016922538588914904)) * (t)))
    dxl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dxl = numpy.array((numpy.float64(1.0256140314162804e-14)) * (t))
    dxll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dxll = numpy.array(
        ((numpy.float64(3.2042720746546034e-31)) * (t))
        + (
            _utils.mul_add_float64(
                numpy.array(numpy.float64(1.0256140314162804e-14)),
                numpy.array(t),
                numpy.array(-(dxl)),
            )
        )
    )
    dxh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dxh = numpy.array((dx) + (dxl))
    dxl = numpy.array((((dx) - (dxh)) + (dxl)) + (dxll))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(
        (dxh)
        * (
            (numpy.float64(0.041666666666666664))
            + (
                (dxh)
                * (
                    (numpy.float64(0.008333333338507347))
                    + ((dxh) * (numpy.float64(0.0013888888882434365)))
                )
            )
        )
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array(polydd(dxh, dxl, numpy.array(numpy.int32(3)), lut, fl))
    fh = numpy.array(muldd(dxh, dxl, fh, fl, fl))
    fh = numpy.array(muldd(th, tl, fh, fl, fl))
    zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zh = numpy.array((th) + (fh))
    zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zl = numpy.array(((th) - (zh)) + (fh))
    uh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    uh = numpy.array((zh) + (tl))
    ul: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ul = numpy.array((((zh) - (uh)) + (tl)) + (zl))
    vh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    vh = numpy.array((uh) + (fl))
    vl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    vl = numpy.array((((uh) - (vh)) + (fl)) + (ul))
    l[()] = vl
    return numpy.array(vh)


def as_sinh_zero(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((x) * (x))
    x2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2l = numpy.array(
        _utils.mul_add_float64(numpy.array(x), numpy.array(x), numpy.array(-(x2)))
    )
    y2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y2 = numpy.array(
        (x2)
        * (
            (numpy.float64(1.6059043837926057e-10))
            + (
                (x2)
                * (
                    (numpy.float64(7.647161643548583e-13))
                    + ((x2) * (numpy.float64(2.8135131492069468e-15)))
                )
            )
        )
    )
    y1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y1 = numpy.array(polydd(x2, x2l, numpy.array(numpy.int32(5)), lut_0, y2))
    y1 = numpy.array(mulddd(y1, y2, x, y2))
    y1 = numpy.array(muldd(y1, y2, x2, x2l, y2))
    y0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y0 = numpy.array(fasttwosum(x, y1, y1))
    y1 = numpy.array(fasttwosum(y1, y2, y2))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(y1)
    if (((t).view(numpy.uint64)) & (numpy.uint64(1048575))) == (numpy.uint64(0)):
        w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        w = numpy.array(y2)
        if (
            (((w).view(numpy.uint64)) ^ ((t).view(numpy.uint64))) >> (numpy.uint64(63))
        ) != (numpy.uint64(0)):
            t = numpy.array(
                (((t).view(numpy.uint64)) - (numpy.uint64(1))).view(numpy.float64)
            )
        else:
            t = numpy.array(
                (((t).view(numpy.uint64)) + (numpy.uint64(1))).view(numpy.float64)
            )

        y1 = numpy.array(t)

    return numpy.array((y0) + (y1))


def as_sinh_database(
    x: _utils.Scalar[numpy.float64], f: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b = numpy.array(numpy.int32(50))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    m = numpy.array(numpy.int32(25))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    while True:
        if (a) > (b):
            break

        if (
            ((lut_0_1)[(m).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ) < (ax):
            a = numpy.array((m) + (numpy.int32(1)))
        else:
            if (
                ((lut_0_1)[(m).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            ) == (ax):
                f = numpy.array(
                    (
                        (numpy.copysign(numpy.float64(1.0), x))
                        * (
                            ((lut_0_1)[(m).astype(numpy.uintp, casting="unsafe"), :])[
                                numpy.uintp(1)
                            ]
                        )
                    )
                    + (
                        (numpy.copysign(numpy.float64(1.0), x))
                        * (
                            ((lut_0_1)[(m).astype(numpy.uintp, casting="unsafe"), :])[
                                numpy.uintp(2)
                            ]
                        )
                    )
                )
                break
            else:
                b = numpy.array((m) - (numpy.int32(1)))

        m = numpy.array(((a) + (b)) // (numpy.int32(2)))

    return numpy.array(f)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def sinh(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly rounded hyperbolic sine for binary64 values."""
    return sinh_vectorised(x)  # type: ignore[return-value]


def sinh_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    v0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v0 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(ax),
            numpy.array(numpy.float64(5909.278887481194)),
            numpy.array(numpy.float64(100663296.5)),
        )
    )
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    jt = numpy.array(v0)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(v0)
    v = numpy.array(
        (((v).view(numpy.uint64)) & (numpy.uint64(18446744073642442752))).view(
            numpy.float64
        )
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array((v) - (numpy.float64(100663296.0)))
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(ax)
    aix: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    aix = numpy.array((ix).view(numpy.uint64))
    if (aix) < (numpy.uint64(4598175219545276416)):
        if (aix) < (numpy.uint64(4492080543488425719)):
            return numpy.array(
                _utils.mul_add_float64(
                    numpy.array(x),
                    numpy.array(numpy.float64(2.7755575615628914e-17)),
                    numpy.array(x),
                )
            )

        x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2 = numpy.array((x) * (x))
        x3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x3 = numpy.array((x2) * (x))
        x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x4 = numpy.array((x2) * (x2))
        p: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        p = numpy.array(
            (x3)
            * (
                (
                    (numpy.float64(0.16666666666666666))
                    + ((x2) * (numpy.float64(0.008333333333335132)))
                )
                + (
                    (x4)
                    * (
                        (
                            (numpy.float64(0.00019841269832592963))
                            + ((x2) * (numpy.float64(2.7557330544555877e-6)))
                        )
                        + ((x4) * (numpy.float64(2.5059397415904265e-8)))
                    )
                )
            )
        )
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        e = numpy.array((x3) * (numpy.float64(1.942890293094024e-16)))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb = numpy.array((x) + ((p) - (e)))
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub = numpy.array((x) + ((p) + (e)))
        if (lb) == (ub):
            return numpy.array(lb)

        return numpy.array(as_sinh_zero(x))

    if (aix) > (numpy.uint64(4649460627574225021)):
        if (aix) >= (numpy.uint64(9218868437227405312)):
            return numpy.array((x) + (x))

        return numpy.array(
            (numpy.copysign(numpy.float64(8.98846567431158e307), x))
            * (numpy.float64(2.0))
        )

    il: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    il = numpy.array(
        ((((jt).view(numpy.uint64)) << (numpy.uint64(14))) >> (numpy.uint64(40))).view(
            numpy.int64
        )
    )
    jl: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    jl = numpy.array(-(il))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array((il) & (numpy.int64(63)))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i0 = numpy.array(((il) >> (numpy.int64(6))) & (numpy.int64(63)))
    ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    ie = numpy.array((il) >> (numpy.int64(12)))
    j1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j1 = numpy.array((jl) & (numpy.int64(63)))
    j0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j0 = numpy.array(((jl) >> (numpy.int64(6))) & (numpy.int64(63)))
    je: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    je = numpy.array((jl) >> (numpy.int64(12)))
    sp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sp = numpy.array(
        ((((numpy.int64(1022)) + (ie)).view(numpy.uint64)) << (numpy.uint64(52))).view(
            numpy.float64
        )
    )
    sm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sm = numpy.array(
        ((((numpy.int64(1022)) + (je)).view(numpy.uint64)) << (numpy.uint64(52))).view(
            numpy.float64
        )
    )
    t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0h = numpy.array(
        ((lut_0_1_2)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0l = numpy.array(
        ((lut_0_1_2)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((lut_0_1_2_3)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1l = numpy.array(
        ((lut_0_1_2_3)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array((t0h) * (t1h))
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl = numpy.array(
        (((t0h) * (t1l)) + ((t1h) * (t0l)))
        + (
            _utils.mul_add_float64(
                numpy.array(t0h), numpy.array(t1h), numpy.array(-(th))
            )
        )
    )
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dx = numpy.array(
        ((ax) - ((numpy.float64(0.00016922538588914904)) * (t)))
        + ((numpy.float64(1.0256140314162804e-14)) * (t))
    )
    dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dx2 = numpy.array((dx) * (dx))
    mx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    mx = numpy.array(-(dx))
    pp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pp = numpy.array(
        (dx)
        * (
            ((numpy.float64(1.0)) + ((dx) * (numpy.float64(0.5))))
            + (
                (dx2)
                * (
                    (numpy.float64(0.1666666668218872))
                    + ((dx) * (numpy.float64(0.041666666640865824)))
                )
            )
        )
    )
    rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (aix) > (numpy.uint64(4617315517961601024)):
        if (aix) > (numpy.uint64(4630367062351886330)):
            sp = numpy.array(
                (
                    (((numpy.int64(1021)) + (ie)) << (numpy.int64(52))).view(
                        numpy.uint64
                    )
                ).view(numpy.float64)
            )
            rh = numpy.array(th)
            rl = numpy.array((tl) + ((th) * (pp)))
            rh = numpy.array((rh) * (numpy.copysign(numpy.float64(1.0), x)))
            rl = numpy.array((rl) * (numpy.copysign(numpy.float64(1.0), x)))
            e_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            e_0 = numpy.array((numpy.float64(1.2001398071409368e-19)) * (th))
            lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            lb_0 = numpy.array((rh) + ((rl) - (e_0)))
            ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ub_0 = numpy.array((rh) + ((rl) + (e_0)))
            if (lb_0) == (ub_0):
                return numpy.array(((lb_0) * (sp)) * (numpy.float64(2.0)))

            th = numpy.array(as_exp_accurate(ax, t, th, tl, tl))
            th = numpy.array(fasttwosum(th, tl, tl))
            th = numpy.array((th) * (numpy.copysign(numpy.float64(1.0), x)))
            tl = numpy.array((tl) * (numpy.copysign(numpy.float64(1.0), x)))
            ul: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ul = numpy.array(tl)
            ml: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                (), dtype=numpy.int64
            )
            ml = numpy.array(
                (
                    (((ul).view(numpy.uint64)) + (numpy.uint64(8)))
                    & (numpy.uint64(1048575))
                ).view(numpy.int64)
            )
            th = numpy.array((th) + (tl))
            th = numpy.array((th) * (numpy.float64(2.0)))
            th = numpy.array((th) * (sp))
            if (ml) <= (numpy.int64(16)):
                return numpy.array(as_sinh_database(x, th))

            return numpy.array(th)

        q0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        q0h = numpy.array(
            ((lut_0_1_2)[(j0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        )
        q1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        q1h = numpy.array(
            ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(1)
            ]
        )
        qh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        qh = numpy.array((q0h) * (q1h))
        th = numpy.array((th) * (sp))
        tl = numpy.array((tl) * (sp))
        qh = numpy.array((qh) * (sm))
        pm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        pm = numpy.array(
            (mx)
            * (
                ((numpy.float64(1.0)) + ((mx) * (numpy.float64(0.5))))
                + (
                    (dx2)
                    * (
                        (numpy.float64(0.1666666668218872))
                        + ((mx) * (numpy.float64(0.041666666640865824)))
                    )
                )
            )
        )
        em: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        em = numpy.array((qh) + ((qh) * (pm)))
        rh = numpy.array(th)
        rl = numpy.array(((tl) - (em)) + ((th) * (pp)))
        rh = numpy.array((rh) * (numpy.copysign(numpy.float64(1.0), x)))
        rl = numpy.array((rl) * (numpy.copysign(numpy.float64(1.0), x)))
        e_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        e_0_1 = numpy.array((numpy.float64(1.2202568396382264e-19)) * (rh))
        lb_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb_0_1 = numpy.array((rh) + ((rl) - (e_0_1)))
        ub_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub_0_1 = numpy.array((rh) + ((rl) + (e_0_1)))
        if (lb_0_1) == (ub_0_1):
            return numpy.array(lb_0_1)

        th = numpy.array(as_exp_accurate(ax, t, th, tl, tl))
        if (aix) > (numpy.uint64(4629531531950843494)):
            rh = numpy.array((th) - (qh))
            rl = numpy.array((((th) - (rh)) - (qh)) + (tl))
        else:
            qh = numpy.array((q0h) * (q1h))
            q0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            q0l = numpy.array(
                ((lut_0_1_2)[(j0).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            )
            q1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            q1l = numpy.array(
                ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            )
            ql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ql = numpy.array(
                (((q0h) * (q1l)) + ((q1h) * (q0l)))
                + (
                    _utils.mul_add_float64(
                        numpy.array(q0h), numpy.array(q1h), numpy.array(-(qh))
                    )
                )
            )
            qh = numpy.array((qh) * (sm))
            ql = numpy.array((ql) * (sm))
            qh = numpy.array(
                as_exp_accurate(numpy.array(-(ax)), numpy.array(-(t)), qh, ql, ql)
            )
            rh = numpy.array((th) - (qh))
            rl = numpy.array(((((th) - (rh)) - (qh)) - (ql)) + (tl))

    else:
        q0h_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        q0h_0 = numpy.array(
            ((lut_0_1_2)[(j0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        )
        q0l_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        q0l_0 = numpy.array(
            ((lut_0_1_2)[(j0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        )
        q1h_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        q1h_0 = numpy.array(
            ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(1)
            ]
        )
        q1l_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        q1l_0 = numpy.array(
            ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        qh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        qh_0 = numpy.array((q0h_0) * (q1h_0))
        ql_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ql_0 = numpy.array(
            (((q0h_0) * (q1l_0)) + ((q1h_0) * (q0l_0)))
            + (
                _utils.mul_add_float64(
                    numpy.array(q0h_0), numpy.array(q1h_0), numpy.array(-(qh_0))
                )
            )
        )
        th = numpy.array((th) * (sp))
        tl = numpy.array((tl) * (sp))
        qh_0 = numpy.array((qh_0) * (sm))
        ql_0 = numpy.array((ql_0) * (sm))
        pm_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        pm_0 = numpy.array(
            (mx)
            * (
                ((numpy.float64(1.0)) + ((mx) * (numpy.float64(0.5))))
                + (
                    (dx2)
                    * (
                        (numpy.float64(0.1666666668218872))
                        + ((mx) * (numpy.float64(0.041666666640865824)))
                    )
                )
            )
        )
        fph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fph = numpy.array(th)
        fpl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fpl = numpy.array((tl) + ((th) * (pp)))
        fmh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fmh = numpy.array(qh_0)
        fml: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fml = numpy.array((ql_0) + ((qh_0) * (pm_0)))
        rh = numpy.array((fph) - (fmh))
        rl = numpy.array(((((fph) - (rh)) - (fmh)) - (fml)) + (fpl))
        rh = numpy.array((rh) * (numpy.copysign(numpy.float64(1.0), x)))
        rl = numpy.array((rl) * (numpy.copysign(numpy.float64(1.0), x)))
        e_0_1_2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        e_0_1_2 = numpy.array((numpy.float64(3.800001559619605e-19)) * (rh))
        lb_0_1_2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb_0_1_2 = numpy.array((rh) + ((rl) - (e_0_1_2)))
        ub_0_1_2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub_0_1_2 = numpy.array((rh) + ((rl) + (e_0_1_2)))
        if (lb_0_1_2) == (ub_0_1_2):
            return numpy.array(lb_0_1_2)

        th = numpy.array(as_exp_accurate(ax, t, th, tl, tl))
        qh_0 = numpy.array(
            as_exp_accurate(numpy.array(-(ax)), numpy.array(-(t)), qh_0, ql_0, ql_0)
        )
        rh = numpy.array((th) - (qh_0))
        rl = numpy.array(((((th) - (rh)) - (qh_0)) - (ql_0)) + (tl))

    rh = numpy.array(fasttwosum(rh, rl, rl))
    ul_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ul_0 = numpy.array(rl)
    ml_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    ml_0 = numpy.array(
        (
            (((ul_0).view(numpy.uint64)) + (numpy.uint64(8))) & (numpy.uint64(1048575))
        ).view(numpy.int64)
    )
    rh = numpy.array((rh) * (numpy.copysign(numpy.float64(1.0), x)))
    rl = numpy.array((rl) * (numpy.copysign(numpy.float64(1.0), x)))
    rh = numpy.array((rh) + (rl))
    if (ml_0) <= (numpy.int64(16)):
        return numpy.array(as_sinh_database(x, rh))

    return numpy.array(rh)


sinh_vectorised = numpy.vectorize(
    sinh_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
