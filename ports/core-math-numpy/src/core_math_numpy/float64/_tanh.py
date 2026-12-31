# Correctly rounded hyperbolic tangent function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanh/tanh.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tanh"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[12], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.2090839974007307),
                numpy.float64(0.2060895682174111),
                numpy.float64(6.938893903907228e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.25045124584266104),
                numpy.float64(0.2453427932931634),
                numpy.float64(-4.930380657631324e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2732616759729058),
                numpy.float64(0.2666572131426731),
                numpy.float64(-2.465190328815662e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.29014730604948313),
                numpy.float64(0.28227038751434835),
                numpy.float64(1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.30366226016540027),
                numpy.float64(0.29466049539433053),
                numpy.float64(-1.232595164407831e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.31632581559201983),
                numpy.float64(0.3061809362935471),
                numpy.float64(-2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.461477120447514),
                numpy.float64(0.43128734008648434),
                numpy.float64(1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.47467676321215935),
                numpy.float64(0.44197029676395017),
                numpy.float64(-2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.503783454716579),
                numpy.float64(0.4650874392328906),
                numpy.float64(-4.930380657631324e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5312951816943817),
                numpy.float64(0.4863705116640336),
                numpy.float64(-2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6013177353473791),
                numpy.float64(0.5379865745157587),
                numpy.float64(2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6444266668744435),
                numpy.float64(0.5679060815628252),
                numpy.float64(-4.930380657631324e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        12,
        3,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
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
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[9], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-0.3333333333333333),
                numpy.float64(-1.8503717077079184e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.13333333333333333), numpy.float64(1.8503716978873156e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.05396825396825397), numpy.float64(2.555280216203743e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.021869488536155203),
                numpy.float64(-1.7506565827004166e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.008863235529902196),
                numpy.float64(-7.74871507811202e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0035921280365724616),
                numpy.float64(-3.90923225015485e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0014558343870500075),
                numpy.float64(-4.528021102697416e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0005900274408832999),
                numpy.float64(-5.0907881059533396e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.00023912911212249058),
                numpy.float64(-1.1938491442160294e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        9,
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
lut_0_1_2_3_4: typing.Final[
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


def as_tanh_database(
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
    b = numpy.array(numpy.int32(11))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    m = numpy.array(numpy.int32(5))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    while True:
        if (a) > (b):
            break

        if (((lut)[(m).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]) < (
            ax
        ):
            a = numpy.array((m) + (numpy.int32(1)))
        else:
            if (
                ((lut)[(m).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ) == (ax):
                f = numpy.array(
                    (
                        (numpy.copysign(numpy.float64(1.0), x))
                        * (
                            ((lut)[(m).astype(numpy.uintp, casting="unsafe"), :])[
                                numpy.uintp(1)
                            ]
                        )
                    )
                    + (
                        (numpy.copysign(numpy.float64(1.0), x))
                        * (
                            ((lut)[(m).astype(numpy.uintp, casting="unsafe"), :])[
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


def fasttwosub(
    x: _utils.Scalar[numpy.float64],
    y: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x) - (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x) - (s))
    e[()] = (z) - (y)
    return numpy.array(s)


def muldd_acc(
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
    plh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    plh = numpy.array((xl) * (ch))
    phl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    phl = numpy.array((xh) * (cl))
    phh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    phh = numpy.array((xh) * (ch))
    phh_rest: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    phh_rest = numpy.array(
        _utils.mul_add_float64(numpy.array(xh), numpy.array(ch), numpy.array(-(phh)))
    )
    phh_rest = numpy.array((phh_rest) + ((phl) + (plh)))
    return numpy.array(fasttwosum(phh, phh_rest, l))


def mulddd_acc(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    c: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    c = numpy.array(c, copy=True)
    pl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pl = numpy.array((xl) * (c))
    ph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ph = numpy.array((xh) * (c))
    ph_rest: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ph_rest = numpy.array(
        _utils.mul_add_float64(numpy.array(xh), numpy.array(c), numpy.array(-(ph)))
    )
    ph_rest = numpy.array((ph_rest) + (pl))
    return numpy.array(fasttwosum(ph, ph_rest, l))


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
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        fasttwosum(
            numpy.array(
                ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(l),
            t,
        )
    )
    cl = numpy.array(
        (t) + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd_acc(xh, xl, ch, cl, cl))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(
            fasttwosum(
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
                ),
                ch,
                tl,
            )
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (
                (cl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            )
            + (tl)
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
    fh = numpy.array(polydd(dxh, dxl, numpy.array(numpy.int32(3)), lut_0, fl))
    fh = numpy.array(muldd_acc(dxh, dxl, fh, fl, fl))
    fh = numpy.array(muldd_acc(th, tl, fh, fl, fl))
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


def as_tanh_zero(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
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
            (numpy.float64(9.691532755754035e-5))
            + (
                (x2)
                * (
                    (numpy.float64(-3.927741240271311e-5))
                    + (
                        (x2)
                        * (
                            (numpy.float64(1.590775186439605e-5))
                            + (
                                (x2)
                                * (
                                    (numpy.float64(-6.360840639260085e-6))
                                    + ((x2) * (numpy.float64(2.1673633623487625e-6)))
                                )
                            )
                        )
                    )
                )
            )
        )
    )
    y1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y1 = numpy.array(polydd(x2, x2l, numpy.array(numpy.int32(9)), lut_0_1, y2))
    y1 = numpy.array(mulddd_acc(y1, y2, x, y2))
    y1 = numpy.array(muldd_acc(y1, y2, x2, x2l, y2))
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
        if (numpy.abs(x)) == (numpy.float64(0.2090839974007307)):
            return numpy.array(as_tanh_database(x, numpy.array((y0) + (y1))))

    return numpy.array((y0) + (y1))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def tanh(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly rounded hyperbolic tangent function for binary64 values."""
    return tanh_vectorised(x)  # type: ignore[return-value]


def tanh_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(ax)
    aix: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    aix = numpy.array((ix).view(numpy.uint64))
    if (aix) >= (numpy.uint64(4626058566311021002)):
        if (aix) > (numpy.uint64(9218868437227405312)):
            return numpy.array((x) + (x))

        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(numpy.copysign(numpy.float64(1.0), x))
        if (aix) == (numpy.uint64(9218868437227405312)):
            return numpy.array(f)

        df: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        df = numpy.array(numpy.copysign(numpy.float64(2.7755575615628914e-17), x))
        return numpy.array((f) - (df))

    v0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v0 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(ax),
            numpy.array(numpy.float64(-11818.557774962388)),
            numpy.array(numpy.float64(50331648.5)),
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
        (((v).view(numpy.uint64)) & (numpy.uint64(18446744073575333888))).view(
            numpy.float64
        )
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array((v) - (numpy.float64(50331648.0)))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array(
        ((((jt).view(numpy.uint64)) >> (numpy.uint64(27))) & (numpy.uint64(63))).view(
            numpy.int64
        )
    )
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i0 = numpy.array(
        ((((jt).view(numpy.uint64)) >> (numpy.uint64(33))) & (numpy.uint64(63))).view(
            numpy.int64
        )
    )
    ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    ie = numpy.array(
        ((((jt).view(numpy.uint64)) << (numpy.uint64(13))).view(numpy.int64))
        >> (numpy.int64(52))
    )
    sp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sp = numpy.array(
        ((((numpy.int64(1023)) + (ie)).view(numpy.uint64)) << (numpy.uint64(52))).view(
            numpy.float64
        )
    )
    t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0h = numpy.array(
        ((lut_0_1_2_3)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((lut_0_1_2_3_4)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array((t0h) * (t1h))
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (aix) < (numpy.uint64(4615475797513820176)):
        if (aix) < (numpy.uint64(4598175219545276416)):
            if (aix) <= (numpy.uint64(4489265212858409599)):
                if (aix) == (numpy.uint64(0)):
                    return numpy.array(x)

                res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                res = numpy.array(
                    _utils.mul_add_float64(
                        numpy.array(x),
                        numpy.array(numpy.float64(-2.7755575615628914e-17)),
                        numpy.array(x),
                    )
                )
                return numpy.array(res)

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
            x8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            x8 = numpy.array((x4) * (x4))
            p1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            p1 = numpy.array(
                (
                    (numpy.float64(-0.008863221769815069))
                    + ((x2) * (numpy.float64(0.003591725367929998)))
                )
                + (
                    (x4)
                    * (
                        (numpy.float64(-0.001449063961717272))
                        + ((x2) * (numpy.float64(0.0005287354884097332)))
                    )
                )
            )
            p0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            p0 = numpy.array(
                (
                    (numpy.float64(-0.3333333333333333))
                    + ((x2) * (numpy.float64(0.13333333333332006)))
                )
                + (
                    (x4)
                    * (
                        (numpy.float64(-0.053968253965448285))
                        + ((x2) * (numpy.float64(0.021869488267393555)))
                    )
                )
            )
            p0 = numpy.array((p0) + ((x8) * (p1)))
            p0 = numpy.array((p0) * (x3))
            rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            rh = numpy.array(fasttwosum(x, p0, rl))
            e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            e = numpy.array((x3) * (numpy.float64(3.885780586188048e-16)))
            lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            lb = numpy.array((rh) + ((rl) - (e)))
            ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ub = numpy.array((rh) + ((rl) + (e)))
            if (lb) == (ub):
                return numpy.array(lb)

            return numpy.array(as_tanh_zero(x))

        t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0l = numpy.array(
            ((lut_0_1_2_3)[(i0).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t1l = numpy.array(
            ((lut_0_1_2_3_4)[(i1).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        tl = numpy.array(
            (((t0h) * (t1l)) + ((t1h) * (t0l)))
            + (
                _utils.mul_add_float64(
                    numpy.array(t0h), numpy.array(t1h), numpy.array(-(th))
                )
            )
        )
        th = numpy.array((th) * (sp))
        tl = numpy.array((tl) * (sp))
        dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dx = numpy.array(
            (((numpy.float64(-8.461269294457452e-5)) * (t)) - (ax))
            - ((numpy.float64(-5.128070157081402e-15)) * (t))
        )
        dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dx2 = numpy.array((dx) * (dx))
        p: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        p = numpy.array(
            (dx)
            * (
                ((numpy.float64(2.0)) + ((dx) * (numpy.float64(2.0))))
                + (
                    (dx2)
                    * (
                        (numpy.float64(1.3333333339299427))
                        + ((dx) * (numpy.float64(0.6666666664683292)))
                    )
                )
            )
        )
        rh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rh_0 = numpy.array(th)
        rl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rl_0 = numpy.array((tl) + ((rh_0) * (p)))
        rh_0 = numpy.array(fasttwosum(rh_0, rl_0, rl_0))
        ph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ph = numpy.array(rh_0)
        pl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        pl = numpy.array(rl_0)
        qh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        qh = numpy.array(rh_0)
        ql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ql = numpy.array(rl_0)
        qd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        qh = numpy.array(fasttwosum(numpy.array(numpy.float64(1.0)), qh, qd))
        ql = numpy.array((ql) + (qd))
        rqh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rqh = numpy.array((numpy.float64(1.0)) / (qh))
        rql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rql = numpy.array(
            (
                ((ql) * (rqh))
                + (
                    _utils.mul_add_float64(
                        numpy.array(rqh),
                        numpy.array(qh),
                        numpy.array(numpy.float64(-1.0)),
                    )
                )
            )
            * (-(rqh))
        )
        ph = numpy.array(muldd_acc(ph, pl, rqh, rql, pl))
        e_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        e_0 = numpy.array((rh_0) * (numpy.float64(2.278518628114068e-19)))
        rh_0 = numpy.array(fasttwosub(numpy.array(numpy.float64(0.5)), ph, rl_0))
        rl_0 = numpy.array((rl_0) - (pl))
        rh_0 = numpy.array((rh_0) * (numpy.copysign(numpy.float64(2.0), x)))
        rl_0 = numpy.array((rl_0) * (numpy.copysign(numpy.float64(2.0), x)))
        lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb_0 = numpy.array((rh_0) + ((rl_0) - (e_0)))
        ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub_0 = numpy.array((rh_0) + ((rl_0) + (e_0)))
        if (lb_0) == (ub_0):
            return numpy.array(lb_0)

    else:
        dx_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dx_0 = numpy.array(
            _utils.mul_add_float64(
                numpy.array(numpy.float64(-8.461269293944645e-5)),
                numpy.array(t),
                numpy.array(-(ax)),
            )
        )
        dx2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dx2_0 = numpy.array((dx_0) * (dx_0))
        p_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        p_0 = numpy.array(
            (dx_0)
            * (
                ((numpy.float64(2.0)) + ((dx_0) * (numpy.float64(2.0))))
                + (
                    (dx2_0)
                    * (
                        (numpy.float64(1.3333333339299427))
                        + ((dx_0) * (numpy.float64(0.6666666664683292)))
                    )
                )
            )
        )
        rh_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rh_0_1 = numpy.array((th) * (sp))
        rh_0_1 = numpy.array(
            (rh_0_1)
            + (((p_0) + ((numpy.float64(6.591949208711867e-17)) * (ax))) * (rh_0_1))
        )
        e_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        e_0_1 = numpy.array((rh_0_1) * (numpy.float64(1.887379141862766e-15)))
        rh_0_1 = numpy.array(
            ((numpy.float64(2.0)) * (rh_0_1)) / ((numpy.float64(1.0)) + (rh_0_1))
        )
        one: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        one = numpy.array(numpy.copysign(numpy.float64(1.0), x))
        rh_0_1 = numpy.array(numpy.copysign(rh_0_1, x))
        lb_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb_0_1 = numpy.array((one) - ((rh_0_1) + (e_0_1)))
        ub_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub_0_1 = numpy.array((one) - ((rh_0_1) - (e_0_1)))
        if (lb_0_1) == (ub_0_1):
            return numpy.array(lb_0_1)

        t0l_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0l_0 = numpy.array(
            ((lut_0_1_2_3)[(i0).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        t1l_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t1l_0 = numpy.array(
            ((lut_0_1_2_3_4)[(i1).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        tl = numpy.array(
            (((t0h) * (t1l_0)) + ((t1h) * (t0l_0)))
            + (
                _utils.mul_add_float64(
                    numpy.array(t0h), numpy.array(t1h), numpy.array(-(th))
                )
            )
        )
        th = numpy.array((th) * (sp))
        tl = numpy.array((tl) * (sp))

    rl_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rh_0_1_2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rh_0_1_2 = numpy.array(
        as_exp_accurate(numpy.array((numpy.float64(-2.0)) * (ax)), t, th, tl, rl_0_1)
    )
    qd_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    qh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    qh_0 = numpy.array(fasttwosum(numpy.array(numpy.float64(1.0)), rh_0_1_2, qd_0))
    ql_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ql_0 = numpy.array((rl_0_1) + (qd_0))
    qh_0 = numpy.array(fasttwosum(qh_0, ql_0, ql_0))
    rqh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rqh_0 = numpy.array((numpy.float64(1.0)) / (qh_0))
    rql_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rql_0 = numpy.array(
        (
            ((ql_0) * (rqh_0))
            + (
                _utils.mul_add_float64(
                    numpy.array(rqh_0),
                    numpy.array(qh_0),
                    numpy.array(numpy.float64(-1.0)),
                )
            )
        )
        * (-(rqh_0))
    )
    pl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ph_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ph_0 = numpy.array(muldd_acc(rh_0_1_2, rl_0_1, rqh_0, rql_0, pl_0))
    rh_0_1_2 = numpy.array(fasttwosub(numpy.array(numpy.float64(0.5)), ph_0, rl_0_1))
    rl_0_1 = numpy.array((rl_0_1) - (pl_0))
    rh_0_1_2 = numpy.array(fasttwosum(rh_0_1_2, rl_0_1, rl_0_1))
    res_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res_0 = numpy.array(
        ((numpy.copysign(numpy.float64(2.0), x)) * (rh_0_1_2))
        + ((numpy.copysign(numpy.float64(2.0), x)) * (rl_0_1))
    )
    lu: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    lu = numpy.array(rl_0_1)
    if ((((lu).view(numpy.uint64)) + (numpy.uint64(32))) & (numpy.uint64(1048575))) < (
        numpy.uint64(65)
    ):
        return numpy.array(as_tanh_database(x, res_0))

    return numpy.array(res_0)


tanh_vectorised = numpy.vectorize(
    tanh_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
