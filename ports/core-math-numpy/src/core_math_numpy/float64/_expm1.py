# Correctly rounded e^x-1 function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/expm1/expm1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["expm1"]

import typing

import numpy

from .. import _utils

db: typing.Final[
    numpy.ndarray[tuple[typing.Literal[38]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.11941886519949067),
        numpy.float64(0.2754060095862775),
        numpy.float64(0.27755765846625235),
        numpy.float64(0.2890189893844592),
        numpy.float64(0.37641383522340355),
        numpy.float64(0.3864676908333609),
        numpy.float64(0.4342466565055342),
        numpy.float64(0.5006933289508785),
        numpy.float64(0.837522455340574),
        numpy.float64(0.9072748486163491),
        numpy.float64(4.613042960553475),
        numpy.float64(6.0598594832526835),
        numpy.float64(16.55983372179868),
        numpy.float64(17.83500450381271),
        numpy.float64(28.26876911181362),
        numpy.float64(37.862797029174125),
        numpy.float64(49.229206176268114),
        numpy.float64(94.5946582241399),
        numpy.float64(143.5266815223847),
        numpy.float64(170.40063412375622),
        numpy.float64(170.71172754077605),
        numpy.float64(301.663664262519),
        numpy.float64(414.48199762232366),
        numpy.float64(470.2797657541442),
        numpy.float64(535.5022871124662),
        numpy.float64(-0.10437659580587229),
        numpy.float64(-0.26719162429499793),
        numpy.float64(-0.2727912012622591),
        numpy.float64(-0.31963083006878507),
        numpy.float64(-0.36778644247009107),
        numpy.float64(-0.3776469183707618),
        numpy.float64(-0.40383574410560363),
        numpy.float64(-0.5382665940940305),
        numpy.float64(-0.5681328666204585),
        numpy.float64(-0.9300183637496172),
        numpy.float64(-1.0403571407112755),
        numpy.float64(-1.1664532184587633),
        numpy.float64(-1.8912684161004483),
    ],
    shape=(38,),
    dtype=numpy.float64,
)
lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.uint64]]
] = _utils.stack_into(
    [numpy.uint64(8571910355427349843), numpy.uint64(3078)],
    shape=(2,),
    dtype=numpy.uint64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[11], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.16666666666666666), numpy.float64(9.251858538542969e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.041666666666666664), numpy.float64(2.312964634635329e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008333333333333333),
                numpy.float64(1.1564823173247946e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.001388888888888889),
                numpy.float64(-5.3005439427021786e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0001984126984126984),
                numpy.float64(1.7209547147978358e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.48015873015873e-5), numpy.float64(2.1496993363906636e-23)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.7557319223985893e-6),
                numpy.float64(-1.8583040755160046e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.755731922398589e-7),
                numpy.float64(2.4805440528173178e-23),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.5052108385441717e-8),
                numpy.float64(1.4639725357390741e-24),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.0876756987867674e-9),
                numpy.float64(1.8498580855208408e-25),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6059043836822621e-10),
                numpy.float64(1.2583393781282993e-26),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        11,
        2,
    ),
    dtype=numpy.float64,
)
t0: typing.Final[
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
t1: typing.Final[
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
lut_0_1_2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[7], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(0.5), numpy.float64(2.2752803697148587e-30)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.16666666666666666), numpy.float64(9.251858538539695e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.041666666666666664), numpy.float64(2.311375602431149e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008333333333333333),
                numpy.float64(1.1645814375470794e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0013888888892440137),
                numpy.float64(-7.022792706270539e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0001984126983733902),
                numpy.float64(-1.0602991841308864e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        7,
        2,
    ),
    dtype=numpy.float64,
)
tz: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[65], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-1.0231869534531498e-17),
                numpy.float64(-0.22119921692859512),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.313807232301296e-17),
                numpy.float64(-0.21509100668250825),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.426586044764942e-17), numpy.float64(-0.20893488914970404)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.6020337682703143e-17), numpy.float64(-0.2027304885886756)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.661886830920417e-17),
                numpy.float64(-0.19647742631093923),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.0008114075382227e-17),
                numpy.float64(-0.19017532065792075),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.554697808700811e-18), numpy.float64(-0.18382378697766022)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.149396189997403e-17),
                numpy.float64(-0.17742243760133536),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.7604408719539223e-17),
                numpy.float64(-0.17097088181959963),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.561592821517568e-17), numpy.float64(-0.16446872585873495)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.8967887440685524e-17),
                numpy.float64(-0.15791557285661761),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2088650680117402e-17),
                numpy.float64(-0.15131102283849607),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7204900005057594e-17),
                numpy.float64(-0.14465467269257748),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.763785158040174e-18), numpy.float64(-0.1379461161454243)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.146598011714697e-19), numpy.float64(-0.13118494373715683)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.1452399010158893e-17),
                numpy.float64(-0.12437074279646176),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.224526916735663e-17),
                numpy.float64(-0.11750309741540454),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.530240945009792e-17), numpy.float64(-0.11058158842404442)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.7460497709066285e-17),
                numpy.float64(-0.10360579336484954),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.0811956998712977e-17),
                numpy.float64(-0.09657528646691327),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.325048324577564e-17),
                numpy.float64(-0.08948963861996584),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2920689673580445e-17),
                numpy.float64(-0.08234841734818421),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0614261758612887e-17),
                numpy.float64(-0.07515118678379518),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.167464604196626e-18),
                numpy.float64(-0.06789750764047242),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.152447043447057e-17),
                numpy.float64(-0.06058693718652419),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.5480066918496995e-17),
                numpy.float64(-0.05321902921787114),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.392457164103672e-17),
                numpy.float64(-0.04579333403081165),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.5877873473605866e-18),
                numpy.float64(-0.0383093983945747),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.801151707083219e-17),
                numpy.float64(-0.03076676552365587),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.59650273368323e-18), numpy.float64(-0.023164975049937975)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.7493026566356186e-17),
                numpy.float64(-0.015503562994591547),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.8192701381719798e-18),
                numpy.float64(-0.007782061739756485),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(4.229455495208723e-17), numpy.float64(0.007843097206447935)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.0530467874932267e-17),
                numpy.float64(0.015747708586685727),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8124461803844703e-17), numpy.float64(0.0237143166023579)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.1578125052084337e-17), numpy.float64(0.03174340749910265)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1038442468719412e-18), numpy.float64(0.03983547133623)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.327900898877614e-17),
                numpy.float64(0.047991002016632756),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.011958971782554e-17), numpy.float64(0.05621049731693195)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.2934210303960824e-18),
                numpy.float64(0.06449445891785943),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.976174935473522e-17), numpy.float64(0.07284339243487747)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.08832530424018e-17), numpy.float64(0.08125780744903965)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.0889548002981385e-17), numpy.float64(0.08973821753809319)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.0315852964578147e-17),
                numpy.float64(0.09828514030782587),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.184587797682552e-17), numpy.float64(0.10689909742365744)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.298211318168963e-17), numpy.float64(0.1155806146424807)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4900036878700333e-17),
                numpy.float64(0.12433022184475073),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.370737708558031e-18), numpy.float64(0.13314845306682632)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2069701773647767e-17), numpy.float64(0.1420358465335656)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.7613173622701076e-17), numpy.float64(0.1509929446911764)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.002941214515411e-18), numpy.float64(0.16002029424032516)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.156742078931154e-17), numpy.float64(0.16911844616950444)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.439076284168112e-17), numpy.float64(0.1782879557886632)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.415816207759217e-19), numpy.float64(0.1875293827631006)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.89991778046089e-18), numpy.float64(0.19684329114762478)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.9295715071105525e-17), numpy.float64(0.20623024942098067)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.2223555445971666e-17), numpy.float64(0.2156908305205475)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.822851245069697e-17), numpy.float64(0.2252256118773076)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.104366491258746e-19), numpy.float64(0.234835175451091)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.66171795099051e-17), numpy.float64(0.24452010776609512)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3050032175111173e-17), numpy.float64(0.25428099994668374)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.541497933603795e-17), numpy.float64(0.2641184477534664)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.187472928105996e-17), numpy.float64(0.27403305161966096)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.133257464457841e-17), numpy.float64(0.2840254166877415)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        65,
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


def fastsum(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    yh: _utils.Scalar[numpy.float64],
    yl: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    yh = numpy.array(yh, copy=True)
    yl = numpy.array(yl, copy=True)
    sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(fasttwosum(xh, yh, sl))
    e[()] = ((xl) + (yl)) + (sl)
    return numpy.array(sh)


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
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    l[()] = (((ch) * (xl)) + ((cl) * (xh))) + (
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


def mulddd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    c: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    c = numpy.array(c, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((c) * (xh))
    l[()] = ((c) * (xl)) + (
        _utils.mul_add_float64(numpy.array(c), numpy.array(xh), numpy.array(-(h)))
    )
    return numpy.array(h)


def opolydd(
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
    ch = numpy.array(
        ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd(xh, xl, ch, cl, cl))
        ch = numpy.array(
            fastsum(
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
                ),
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
                ),
                ch,
                cl,
                cl,
            )
        )

    l[()] = cl
    return numpy.array(ch)


def opolyddd(
    x: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        fasttwosum(
            numpy.array(
                ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(l),
            l,
        )
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]) + (l)
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(mulddd(ch, cl, x, cl))
        ch = numpy.array(
            fastsum(
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
                ),
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
                ),
                ch,
                cl,
                cl,
            )
        )

    l[()] = cl
    return numpy.array(ch)


def as_ldexp(
    x: _utils.Scalar[numpy.float64], i: _utils.Scalar[numpy.int64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    i = numpy.array(i, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ix = numpy.array(
        (
            ((ix).view(numpy.uint64)) + (((i).view(numpy.uint64)) << (numpy.uint64(52)))
        ).view(numpy.float64)
    )
    return numpy.array(ix)


def as_expm1_database(
    x: _utils.Scalar[numpy.float64], f: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b = numpy.array(numpy.int32(37))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    m = numpy.array(numpy.int32(18))
    while True:
        if (a) > (b):
            break

        if (((db)[(m).astype(numpy.uintp, casting="unsafe")]).view(numpy.uint64)) < (
            (ix).view(numpy.uint64)
        ):
            a = numpy.array((m) + (numpy.int32(1)))
        else:
            if (
                ((db)[(m).astype(numpy.uintp, casting="unsafe")]).view(numpy.uint64)
            ) == ((ix).view(numpy.uint64)):
                jf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                jf = numpy.array(f)
                dr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                dr = numpy.array(
                    (
                        (
                            (
                                (numpy.uint64(206401791260))
                                >> ((m).astype(numpy.uint64, casting="unsafe"))
                            )
                            << (numpy.uint64(63))
                        )
                        | (
                            (
                                (
                                    (((jf).view(numpy.uint64)) >> (numpy.uint64(52)))
                                    & (numpy.uint64(2047))
                                )
                                - (numpy.uint64(54))
                            )
                            << (numpy.uint64(52))
                        )
                    ).view(numpy.float64)
                )
                t: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
                    (), dtype=numpy.uint64
                )
                t = numpy.array(
                    (
                        (
                            (lut)[
                                ((m) >> (numpy.int32(5))).astype(
                                    numpy.uintp, casting="unsafe"
                                )
                            ]
                        )
                        >> (
                            (((m) << (numpy.int32(1))) & (numpy.int32(63))).astype(
                                numpy.uint64, casting="unsafe"
                            )
                        )
                    )
                    & (numpy.uint64(3))
                )
                k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                    (), dtype=numpy.int64
                )
                k = numpy.array(numpy.int64(-1))
                while True:
                    if (k) > (numpy.int64(1)):
                        break

                    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    r = numpy.array(
                        (((jf).view(numpy.uint64)) + ((k).view(numpy.uint64))).view(
                            numpy.float64
                        )
                    )
                    if (((r).view(numpy.uint64)) & (numpy.uint64(3))) == (t):
                        return numpy.array((r) + (dr))

                    k = numpy.array((k) + (numpy.int64(1)))

                break
            else:
                b = numpy.array((m) - (numpy.int32(1)))

        m = numpy.array(((a) + (b)) >> (numpy.int32(1)))

    return numpy.array(f)


def as_expm1_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    if (numpy.abs(x)) < (numpy.float64(0.25)):
        fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fl = numpy.array(
            (x)
            * (
                (numpy.float64(1.147074559877144e-11))
                + (
                    (x)
                    * (
                        (numpy.float64(7.647163730401437e-13))
                        + (
                            (x)
                            * (
                                (numpy.float64(4.7794758077432926e-14))
                                + (
                                    (x)
                                    * (
                                        (numpy.float64(2.811458162324019e-15))
                                        + (
                                            (x)
                                            * (
                                                (numpy.float64(1.5631408654506689e-16))
                                                + (
                                                    (x)
                                                    * (
                                                        numpy.float64(
                                                            8.220634658394565e-18
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            )
        )
        fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh = numpy.array(opolyddd(x, numpy.array(numpy.int32(11)), lut_0_1, fl))
        fh = numpy.array(mulddd(fh, fl, x, fl))
        fh = numpy.array(mulddd(fh, fl, x, fl))
        fh = numpy.array(mulddd(fh, fl, x, fl))
        hx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        hx = numpy.array((numpy.float64(0.5)) * (x))
        x2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2h = numpy.array((x) * (hx))
        x2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2l = numpy.array(
            _utils.mul_add_float64(numpy.array(x), numpy.array(hx), numpy.array(-(x2h)))
        )
        fh = numpy.array(fastsum(x2h, x2l, fh, fl, fl))
        v2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        v0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        v0 = numpy.array(fasttwosum(x, fh, v2))
        v1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        v1 = numpy.array(fasttwosum(v2, fl, v2))
        v0 = numpy.array(fasttwosum(v0, v1, v1))
        v1 = numpy.array(fasttwosum(v1, v2, v2))
        ix = numpy.array(v1)
        if (((ix).view(numpy.uint64)) & (numpy.uint64(4503599627370495))) == (
            numpy.uint64(0)
        ):
            if (((ix).view(numpy.uint64)) << (numpy.uint64(1))) == (numpy.uint64(0)):
                return numpy.array(as_expm1_database(x, v0))

            v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            v = numpy.array(v2)
            d: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                (), dtype=numpy.int64
            )
            d = numpy.array(
                (
                    (
                        (
                            (
                                (
                                    (((ix).view(numpy.uint64)).view(numpy.int64))
                                    >> (numpy.int64(63))
                                )
                                ^ (
                                    (((v).view(numpy.uint64)).view(numpy.int64))
                                    >> (numpy.int64(63))
                                )
                            ).view(numpy.uint64)
                        )
                        << (numpy.uint64(1))
                    )
                    + (numpy.uint64(1))
                ).view(numpy.int64)
            )
            ix = numpy.array(
                (((ix).view(numpy.uint64)) + ((d).view(numpy.uint64))).view(
                    numpy.float64
                )
            )
            v1 = numpy.array(ix)

        return numpy.array((v0) + (v1))
    else:
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t = numpy.array(numpy.rint((x) * (numpy.float64(5909.278887481194))))
        jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        jt = numpy.array((t).astype(numpy.int64, casting="unsafe"))
        i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        i0 = numpy.array(((jt) >> (numpy.int64(6))) & (numpy.int64(63)))
        i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        i1 = numpy.array((jt) & (numpy.int64(63)))
        ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        ie = numpy.array((jt) >> (numpy.int64(12)))
        t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0h = numpy.array(
            ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        )
        t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0l = numpy.array(
            ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        )
        t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t1h = numpy.array(
            ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        )
        t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t1l = numpy.array(
            ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(muldd(t0h, t0l, t1h, t1l, tl))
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
        fl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh_0 = numpy.array(
            opolydd(dxh, dxl, numpy.array(numpy.int32(7)), lut_0_1_2, fl_0)
        )
        fh_0 = numpy.array(muldd(dxh, dxl, fh_0, fl_0, fl_0))
        fh_0 = numpy.array(muldd(fh_0, fl_0, th, tl, fl_0))
        fh_0 = numpy.array(fastsum(th, tl, fh_0, fl_0, fl_0))
        off: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        off = numpy.array(
            (
                (((numpy.int64(3071)) - (ie)).view(numpy.uint64)) << (numpy.uint64(52))
            ).view(numpy.float64)
        )
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        if (ie) < (numpy.int64(53)):
            fh_0 = numpy.array(fasttwosum(off, fh_0, e))
        else:
            if (ie) < (numpy.int64(104)):
                fh_0 = numpy.array(fasttwosum(fh_0, off, e))
            else:
                e = numpy.array(numpy.float64(0.0))

        fl_0 = numpy.array((fl_0) + (e))
        fh_0 = numpy.array(fasttwosum(fh_0, fl_0, fl_0))
        ix = numpy.array(fl_0)
        d_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        d_0 = numpy.array(
            (((ix).view(numpy.uint64)) + (numpy.uint64(8)))
            & (numpy.uint64(4503599627370495))
        )
        if (d_0) <= (numpy.uint64(8)):
            fh_0 = numpy.array(as_expm1_database(x, fh_0))

        fh_0 = numpy.array(as_ldexp(fh_0, ie))
        return numpy.array(fh_0)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def expm1(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly rounded e^x-1 function for binary64 values."""
    return expm1_vectorised(x)  # type: ignore[return-value]


def expm1_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    aix: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    aix = numpy.array(((ix).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    if (aix) < (numpy.uint64(4598175219545276416)):
        if (aix) < (numpy.uint64(4368491638549381120)):
            if (aix) == (numpy.uint64(0)):
                return numpy.array(x)

            res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            res = numpy.array(
                _utils.mul_add_float64(
                    numpy.array(numpy.float64(5.551115123125783e-17)),
                    numpy.array(numpy.abs(x)),
                    numpy.array(x),
                )
            )
            return numpy.array(res)

        sx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sx = numpy.array((numpy.float64(128.0)) * (x))
        fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fx = numpy.array(numpy.rint(sx))
        z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z = numpy.array((sx) - (fx))
        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2 = numpy.array((z) * (z))
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        i = numpy.array((fx).astype(numpy.int64, casting="unsafe"))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(
            ((tz)[((i) + (numpy.int64(32))).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(1)
            ]
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl = numpy.array(
            ((tz)[((i) + (numpy.int64(32))).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh = numpy.array((z) * (numpy.float64(0.0078125)))
        fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fl = numpy.array(
            (z2)
            * (
                (
                    (numpy.float64(3.0517578125e-5))
                    + ((z) * (numpy.float64(7.947285970050844e-8)))
                )
                + (
                    (z2)
                    * (
                        (numpy.float64(1.5522042910260805e-10))
                        + (
                            (z)
                            * (
                                (numpy.float64(2.4253205264225237e-13))
                                + ((z) * (numpy.float64(3.1579677127348593e-16)))
                            )
                        )
                    )
                )
            )
        )
        eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        eps = numpy.array(
            ((z2) * (numpy.float64(4.404571325722362e-20)))
            + (numpy.float64(4.930380657631324e-32))
        )
        rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rh = numpy.array(fasttwosum(th, fh, rl))
        rl = numpy.array((rl) + ((tl) + (fl)))
        fh = numpy.array(muldd(th, tl, fh, fl, fl))
        fh = numpy.array(fastsum(rh, rl, fh, fl, fl))
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub = numpy.array((fh) + ((fl) + (eps)))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb = numpy.array((fh) + ((fl) - (eps)))
        if (ub) != (lb):
            return numpy.array(as_expm1_accurate(x))

        return numpy.array(lb)
    else:
        if (aix) >= (numpy.uint64(4649454530587146736)):
            if (aix) > (numpy.uint64(9218868437227405312)):
                return numpy.array((x) + (x))

            if (aix) == (numpy.uint64(9218868437227405312)):
                if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) != (
                    numpy.uint64(0)
                ):
                    return numpy.array(numpy.float64(-1.0))
                else:
                    return numpy.array(x)

            if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) == (numpy.uint64(0)):
                return numpy.array(numpy.float64(numpy.inf))

        if ((ix).view(numpy.uint64)) >= (numpy.uint64(13853739099206662138)):
            if ((ix).view(numpy.uint64)) >= (numpy.uint64(13853836650999914722)):
                return numpy.array(numpy.float64(-1.0))

            return numpy.array(
                (
                    (
                        ((numpy.float64(36.7368005696771)) + (x))
                        + (numpy.float64(6.739832990259606e-16))
                    )
                    * (numpy.float64(8.008566259537294e-17))
                )
                - (numpy.float64(0.9999999999999999))
            )

        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t = numpy.array(numpy.rint((x) * (numpy.float64(5909.278887481194))))
        jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        jt = numpy.array((t).astype(numpy.int64, casting="unsafe"))
        i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        i0 = numpy.array(((jt) >> (numpy.int64(6))) & (numpy.int64(63)))
        i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        i1 = numpy.array((jt) & (numpy.int64(63)))
        ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        ie = numpy.array((jt) >> (numpy.int64(12)))
        t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0h = numpy.array(
            ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        )
        t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0l = numpy.array(
            ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        )
        t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t1h = numpy.array(
            ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
        )
        t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t1l = numpy.array(
            ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        )
        tl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th_0 = numpy.array(muldd(t0h, t0l, t1h, t1l, tl_0))
        dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dx = numpy.array(
            ((x) - ((numpy.float64(0.00016922538588914904)) * (t)))
            + ((numpy.float64(1.0256140314162804e-14)) * (t))
        )
        dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dx2 = numpy.array((dx) * (dx))
        p: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        p = numpy.array(
            ((numpy.float64(1.0)) + ((dx) * (numpy.float64(0.5))))
            + (
                (dx2)
                * (
                    (numpy.float64(0.16666666674124284))
                    + ((dx) * (numpy.float64(0.04166666665427057)))
                )
            )
        )
        fh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh_0 = numpy.array(th_0)
        tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tx = numpy.array((th_0) * (dx))
        fl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fl_0 = numpy.array((tl_0) + ((tx) * (p)))
        eps_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        eps_0 = numpy.array((numpy.float64(1.64e-19)) * (th_0))
        off: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        off = numpy.array(
            (
                (((numpy.int64(3071)) - (ie)).view(numpy.uint64)) << (numpy.uint64(52))
            ).view(numpy.float64)
        )
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        if (ie) < (numpy.int64(53)):
            fh_0 = numpy.array(fasttwosum(off, fh_0, e))
        else:
            if (ie) < (numpy.int64(75)):
                fh_0 = numpy.array(fasttwosum(fh_0, off, e))
            else:
                e = numpy.array(numpy.float64(0.0))

        fl_0 = numpy.array((fl_0) + (e))
        ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub_0 = numpy.array((fh_0) + ((fl_0) + (eps_0)))
        lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb_0 = numpy.array((fh_0) + ((fl_0) - (eps_0)))
        if (ub_0) != (lb_0):
            return numpy.array(as_expm1_accurate(x))

        return numpy.array(as_ldexp(lb_0, ie))


expm1_vectorised = numpy.vectorize(
    expm1_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
