# Correctly-rounded tangent function for binary64 half-revolution arguments
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanpi/tanpi.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tanpi"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[49], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(4.7300152614670414e-17),
                numpy.float64(1.4859781196792462e-16),
                numpy.float64(6.162975822039155e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.053019709321352e-17),
                numpy.float64(2.215771490442798e-16),
                numpy.float64(-6.162975822039155e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.292017791417242e-17),
                numpy.float64(2.9191734830542063e-16),
                numpy.float64(1.232595164407831e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.460030522934083e-17),
                numpy.float64(2.9719562393584925e-16),
                numpy.float64(1.232595164407831e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.044756190499533e-16),
                numpy.float64(9.565383680045377e-16),
                numpy.float64(4.930380657631324e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.154596998034989e-15),
                numpy.float64(1.6193644061242723e-14),
                numpy.float64(-7.888609052210118e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.324804587121192e-15),
                numpy.float64(1.9869959626290963e-14),
                numpy.float64(7.888609052210118e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.3227224240105025e-14),
                numpy.float64(1.672182566436905e-13),
                numpy.float64(6.310887241768095e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.598483836318183e-14),
                numpy.float64(2.07297483450082e-13),
                numpy.float64(-6.310887241768095e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.230876666481243e-14),
                numpy.float64(2.2716469014431327e-13),
                numpy.float64(6.310887241768095e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.152311206172029e-13),
                numpy.float64(6.761685073549034e-13),
                numpy.float64(-2.524354896707238e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.683189778661054e-13),
                numpy.float64(1.1571081950418585e-12),
                numpy.float64(5.048709793414476e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.063144104335874e-13),
                numpy.float64(1.5906336322248056e-12),
                numpy.float64(-5.048709793414476e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.720782895071451e-12),
                numpy.float64(1.1689184208759033e-11),
                numpy.float64(4.0389678347315804e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6600735696506734e-11),
                numpy.float64(8.356867584422933e-11),
                numpy.float64(3.2311742677852644e-27),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.416418299130756e-11),
                numpy.float64(2.9582550551677683e-10),
                numpy.float64(1.2924697071141057e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.8415272826066846e-10),
                numpy.float64(8.926921236012129e-10),
                numpy.float64(2.5849394142282115e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.2298183289334222e-9),
                numpy.float64(3.863588227427315e-9),
                numpy.float64(-2.0679515313825692e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9638891552115813e-7),
                numpy.float64(6.169739742478152e-7),
                numpy.float64(2.6469779601696886e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2980997412817642e-7),
                numpy.float64(7.219693264428649e-7),
                numpy.float64(2.6469779601696886e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.2361236028460906e-7),
                numpy.float64(1.0166582136813314e-6),
                numpy.float64(5.293955920339377e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.924172683468177e-7),
                numpy.float64(2.489452268821197e-6),
                numpy.float64(1.0587911840678754e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.652446997294825e-6),
                numpy.float64(1.775768596337365e-5),
                numpy.float64(8.470329472543003e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.4971583686115285e-5),
                numpy.float64(7.845054401774347e-5),
                numpy.float64(3.3881317890172014e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.889727046057379e-5),
                numpy.float64(0.00018503123430704056),
                numpy.float64(-6.776263578034403e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.891887614015306e-5),
                numpy.float64(0.0001850991105536073),
                numpy.float64(6.776263578034403e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00013550697375431335),
                numpy.float64(0.00042570773897332296),
                numpy.float64(1.3552527156068805e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00017833292991614478),
                numpy.float64(0.0005602494811346317),
                numpy.float64(-2.710505431213761e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00040192521437566866),
                numpy.float64(0.0012626859718398071),
                numpy.float64(-5.421010862427522e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0008034084128252969),
                numpy.float64(0.002523987327240911),
                numpy.float64(1.0842021724855044e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0009068602941416568),
                numpy.float64(0.0028489933460715097),
                numpy.float64(1.0842021724855044e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0013333836111766196),
                numpy.float64(0.0041889726590195195),
                numpy.float64(-2.168404344971009e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.010396726272931965),
                numpy.float64(0.03267389881171746),
                numpy.float64(-1.734723475976807e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0118869508517391),
                numpy.float64(0.03736132676057837),
                numpy.float64(1.734723475976807e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01690579768975447),
                numpy.float64(0.05316112472139383),
                numpy.float64(1.734723475976807e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.03718418268553021),
                numpy.float64(0.11735184921280624),
                numpy.float64(3.469446951953614e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.05412630294955446),
                numpy.float64(0.17170087922733931),
                numpy.float64(6.938893903907228e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.06987851294171177),
                numpy.float64(0.2231257847757009),
                numpy.float64(-6.938893903907228e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.09966711869753327),
                numpy.float64(0.3237639054241983),
                numpy.float64(1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.10234483371468589),
                numpy.float64(0.3330836001897263),
                numpy.float64(1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1023476186079835),
                numpy.float64(0.3330933198734586),
                numpy.float64(1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.10973245167988503),
                numpy.float64(0.35907296645266135),
                numpy.float64(1.3877787807814457e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.22378711739814902),
                numpy.float64(0.8475121486047265),
                numpy.float64(2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.23400189847406203),
                numpy.float64(0.9042144342912691),
                numpy.float64(-2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.24478471169419852),
                numpy.float64(0.9677567749487057),
                numpy.float64(2.7755575615628914e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.3863368970269599),
                numpy.float64(2.680416060023711),
                numpy.float64(1.1102230246251565e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4280124558427595),
                numpy.float64(4.34609210855004),
                numpy.float64(-2.220446049250313e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4664196791119597),
                numpy.float64(9.443868939328663),
                numpy.float64(4.440892098500626e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.48292704243799284),
                numpy.float64(18.62621535668404),
                numpy.float64(8.881784197001252e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        49,
        3,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[32], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(9.097765655528944e-20), numpy.float64(0.049126849769467254)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.3100671162822435e-18), numpy.float64(0.09849140335716425)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.079064681800001e-18), numpy.float64(0.14833598753834742)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.391794477636538e-19), numpy.float64(0.198912367379658)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.389934381474096e-18), numpy.float64(0.25048696019130545)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2766990847826405e-17), numpy.float64(0.3033466836073424)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0216199149473033e-17), numpy.float64(0.3578057213145241)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4349369327986523e-17), numpy.float64(0.41421356237309503)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.741884799204787e-17), numpy.float64(0.4729647758913199)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.2626469389262167e-17), numpy.float64(0.5345111359507917)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.9566641441253576e-17), numpy.float64(0.5993769336819238)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.1042270233610004e-17), numpy.float64(0.6681786379192989)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.623665809492506e-17), numpy.float64(0.7416505462720354)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.2923147594675738e-17), numpy.float64(0.8206787908286604)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.1564367263640407e-17), numpy.float64(0.9063471690191471)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(8.769565272746272e-17), numpy.float64(1.1033299757334756)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.1244788699148428e-17), numpy.float64(1.2185035255879764)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.9251662671937787e-17), numpy.float64(1.3483439134867201)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.974100888958305e-17), numpy.float64(1.496605762665489)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.3797277757262252e-17), numpy.float64(1.668399205583507)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.945807107795785e-17), numpy.float64(1.8708684117893895)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.259485526521204e-17), numpy.float64(2.1143223575486405)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2537167179050217e-16), numpy.float64(2.414213562373095)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.3237772982434003e-17), numpy.float64(2.7948127724904768)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.53295779936916e-17), numpy.float64(3.2965582089383205)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.271622592512587e-17), numpy.float64(3.9922237837700845)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.95379181037367e-17), numpy.float64(5.027339492125848)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8658009130558321e-16), numpy.float64(6.7414524054149885)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.362306887894472e-16), numpy.float64(10.15317038760886)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.3792881581892444e-17), numpy.float64(20.355467624987188)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        32,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1_2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(-1.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[5], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.02454369260617026), numpy.float64(9.567553118338697e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.928314952897997e-6),
                numpy.float64(-2.1615622354208456e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1875126696551896e-9),
                numpy.float64(-3.6931646863639206e-26),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.8954607951315737e-13),
                numpy.float64(5.3513261844359426e-30),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.068019738778885e-17),
                numpy.float64(1.2048483746230456e-33),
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
lut_0_1_2_3_4_5_6: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[3], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(10.33542556009994), numpy.float64(-4.533124565157889e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(40.80262463803753), numpy.float64(-1.2689610152651054e-15)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(162.99995197525544), numpy.float64(2.9213955720341702e-15)],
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
    ahlh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahlh = numpy.array((ch) * (xl))
    alhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    alhh = numpy.array((cl) * (xh))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhl = numpy.array(
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + ((alhh) + (ahlh)))
    return numpy.array(fasttwosum(ahhh, ahhl, l))


def mulddd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    ahlh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahlh = numpy.array((ch) * (xl))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhl = numpy.array(
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + (ahlh))
    ch = numpy.array((ahhh) + (ahhl))
    l[()] = ((ahhh) - (ch)) + (ahhl)
    return numpy.array(ch)


def fastsumddd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array(fasttwosum(xh, ch, tl))
    l[()] = (xl) + (tl)
    return numpy.array(th)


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
    ch = numpy.array(
        (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]) + (l)
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        (
            (
                (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
                - (ch)
            )
            + (l)
        )
        + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd_acc(xh, xl, ch, cl, cl))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(
            (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl = numpy.array(
            (
                (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
                - (th)
            )
            + (ch)
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (cl)
            + (
                (tl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            )
        )

    l[()] = cl
    return numpy.array(ch)


def as_tanpi_database(
    x: _utils.Scalar[numpy.float64], f: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    aix: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    aix = numpy.array(((ix).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    p: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    p = numpy.array(numpy.uint64(0))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (((aix) >> (numpy.uint64(52))) - (numpy.uint64(1022))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    if (e) >= (numpy.int32(0)):
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t = numpy.array(
            (
                (aix)
                & (
                    ~(
                        (numpy.uint64(18446744073709551615))
                        >> (
                            ((numpy.int32(12)) + (e)).astype(
                                numpy.uint64, casting="unsafe"
                            )
                        )
                    )
                )
            ).view(numpy.float64)
        )
        ax = numpy.array((ax) - (t))
        p = numpy.array(
            (
                ((aix) | (numpy.uint64(4503599627370496)))
                >> (((numpy.int32(52)) - (e)).astype(numpy.uint64, casting="unsafe"))
            )
            & (numpy.uint64(1))
        )
        if (p) != (numpy.uint64(0)):
            ax = numpy.array((numpy.float64(0.5)) - (ax))

    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sgn = numpy.array(numpy.float64(1.0))
    if ((p) ^ (((ix).view(numpy.uint64)) >> (numpy.uint64(63)))) != (numpy.uint64(0)):
        sgn = numpy.array(numpy.float64(-1.0))

    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b = numpy.array(numpy.int32(48))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    m = numpy.array(numpy.int32(24))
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
                        (sgn)
                        * (
                            ((lut)[(m).astype(numpy.uintp, casting="unsafe"), :])[
                                numpy.uintp(1)
                            ]
                        )
                    )
                    + (
                        (sgn)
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


def divdd(
    nh: _utils.Scalar[numpy.float64],
    nl: _utils.Scalar[numpy.float64],
    mh: _utils.Scalar[numpy.float64],
    ml: _utils.Scalar[numpy.float64],
    tl: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    nh = numpy.array(nh, copy=True)
    nl = numpy.array(nl, copy=True)
    mh = numpy.array(mh, copy=True)
    ml = numpy.array(ml, copy=True)
    imh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    imh = numpy.array((numpy.float64(1.0)) / (mh))
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array((nh) * (imh))
    tl[()] = (
        _utils.mul_add_float64(numpy.array(nh), numpy.array(imh), numpy.array(-(th)))
    ) + (
        (
            (nl)
            + (
                (nh)
                * (
                    (
                        _utils.mul_add_float64(
                            numpy.array(-(mh)),
                            numpy.array(imh),
                            numpy.array(numpy.float64(1.0)),
                        )
                    )
                    - ((ml) * (imh))
                )
            )
        )
        * (imh)
    )
    return numpy.array(th)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def tanpi(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded tangent function for binary64 half-revolution arguments"""
    return tanpi_vectorised(x)  # type: ignore[return-value]


def tanpi_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array(((ix).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    if (ax) >= (numpy.uint64(4553139223271571456)):
        if (ax) >= (numpy.uint64(4814348001659060224)):
            if (ax) >= (numpy.uint64(9218868437227405312)):
                if (ax) > (numpy.uint64(9218868437227405312)):
                    return numpy.array((x) + (x))

                return numpy.array(
                    numpy.uint64(9221120237041090560).view(numpy.float64)
                )

            e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            e = numpy.array(
                ((ax) >> (numpy.uint64(52))).astype(numpy.int32, casting="unsafe")
            )
            s: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            s = numpy.array((e) - (numpy.int32(1069)))
            if (s) > (numpy.int32(6)):
                return numpy.array(numpy.copysign(numpy.float64(0.0), x))

            m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                (), dtype=numpy.int64
            )
            m = numpy.array((ax).view(numpy.int64))
            sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                (), dtype=numpy.int64
            )
            sgn = numpy.array(
                (((ix).view(numpy.uint64)).view(numpy.int64)) >> (numpy.int64(63))
            )
            iq: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
                (), dtype=numpy.uint64
            )
            iq = numpy.array(
                (
                    ((((m) ^ (sgn)) - (sgn)).view(numpy.uint64))
                    << ((s).astype(numpy.uint64, casting="unsafe"))
                )
                & (numpy.uint64(127))
            )
            if ((iq) & (numpy.uint64(31))) == (numpy.uint64(0)):
                jq: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                    (), dtype=numpy.int64
                )
                jq = numpy.array(((iq) >> (numpy.uint64(5))).view(numpy.int64))
                if ((jq) & (numpy.int64(1))) != (numpy.int64(0)):
                    if ((jq) & (numpy.int64(2))) != (numpy.int64(0)):
                        return numpy.array(numpy.float64(-numpy.inf))
                    else:
                        return numpy.array(numpy.float64(numpy.inf))

                else:
                    if (((jq) ^ (sgn)) & (numpy.int64(2))) != (numpy.int64(0)):
                        return numpy.array(numpy.float64(-0.0))
                    else:
                        return numpy.array(numpy.float64(0.0))

            else:
                nl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                nh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                if ((iq) & (numpy.uint64(32))) != (numpy.uint64(0)):
                    nl = numpy.array(
                        -(
                            (
                                (lut_0)[
                                    (
                                        (numpy.uint64(32)) - ((iq) & (numpy.uint64(31)))
                                    ).astype(numpy.uintp, casting="unsafe"),
                                    :,
                                ]
                            )[numpy.uintp(0)]
                        )
                    )
                    nh = numpy.array(
                        -(
                            (
                                (lut_0)[
                                    (
                                        (numpy.uint64(32)) - ((iq) & (numpy.uint64(31)))
                                    ).astype(numpy.uintp, casting="unsafe"),
                                    :,
                                ]
                            )[numpy.uintp(1)]
                        )
                    )
                else:
                    nl = numpy.array(
                        (
                            (lut_0)[
                                ((iq) & (numpy.uint64(31))).astype(
                                    numpy.uintp, casting="unsafe"
                                ),
                                :,
                            ]
                        )[numpy.uintp(0)]
                    )
                    nh = numpy.array(
                        (
                            (lut_0)[
                                ((iq) & (numpy.uint64(31))).astype(
                                    numpy.uintp, casting="unsafe"
                                ),
                                :,
                            ]
                        )[numpy.uintp(1)]
                    )

                return numpy.array((nh) + (nl))

        e_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        e_0 = numpy.array(
            ((ax) >> (numpy.uint64(52))).astype(numpy.int32, casting="unsafe")
        )
        s_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        s_0 = numpy.array((numpy.int32(1068)) - (e_0))
        s1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        s1 = numpy.array((e_0) - (numpy.int32(1011)))
        m_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        m_0 = numpy.array(
            (
                ((ax) & (numpy.uint64(4503599627370495)))
                | (numpy.uint64(4503599627370496))
            ).view(numpy.int64)
        )
        ms: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        ms = numpy.array(
            (
                (
                    ((m_0).view(numpy.uint64))
                    << ((s1).astype(numpy.uint64, casting="unsafe"))
                ).view(numpy.int64)
            )
            >> (numpy.int64(63))
        )
        sgn_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        sgn_0 = numpy.array(
            (((ix).view(numpy.uint64)).view(numpy.int64)) >> (numpy.int64(63))
        )
        iq_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        iq_0 = numpy.array(
            (
                (((m_0) ^ (ms)) >> ((s_0).astype(numpy.int64, casting="safe")))
                & (numpy.int64(63))
            ).view(numpy.uint64)
        )
        iq_0 = numpy.array(((iq_0) + (numpy.uint64(1))) >> (numpy.uint64(1)))
        ms = numpy.array((ms) ^ (sgn_0))
        sm: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        sm = numpy.array(((m_0) ^ (sgn_0)) - (sgn_0))
        k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        k = numpy.array(
            (
                ((sm).view(numpy.uint64))
                << (
                    ((e_0) - (numpy.int32(1005))).astype(numpy.uint64, casting="unsafe")
                )
            ).view(numpy.int64)
        )
        z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z = numpy.array((k).astype(numpy.float64, casting="unsafe"))
        if (((k).view(numpy.uint64)) << (numpy.uint64(1))) == (numpy.uint64(0)):
            if (k) == (numpy.int64(0)):
                if ((iq_0) & (numpy.uint64(31))) == (numpy.uint64(0)):
                    jq_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = (
                        numpy.zeros((), dtype=numpy.int64)
                    )
                    jq_0 = numpy.array(
                        (sm)
                        >> (
                            ((s_0) + (numpy.int32(6))).astype(
                                numpy.int64, casting="safe"
                            )
                        )
                    )
                    if ((jq_0) & (numpy.int64(1))) != (numpy.int64(0)):
                        if ((jq_0) & (numpy.int64(2))) != (numpy.int64(0)):
                            return numpy.array(numpy.float64(-numpy.inf))
                        else:
                            return numpy.array(numpy.float64(numpy.inf))

                    else:
                        if (((jq_0) ^ (sgn_0)) & (numpy.int64(2))) != (numpy.int64(0)):
                            return numpy.array(numpy.float64(-0.0))
                        else:
                            return numpy.array(numpy.float64(0.0))

                kq: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
                    (), dtype=numpy.uint64
                )
                kq = numpy.array(
                    (
                        ((m_0).view(numpy.uint64))
                        << ((s1).astype(numpy.uint64, casting="unsafe"))
                    )
                    >> (numpy.uint64(58))
                )
                if (kq) == (numpy.uint64(16)):
                    return numpy.array(numpy.copysign(numpy.float64(1.0), x))

                if (kq) == (numpy.uint64(48)):
                    return numpy.array(-(numpy.copysign(numpy.float64(1.0), x)))

            z = numpy.array((numpy.copysign(numpy.float64(1.0), x)) * (z))

        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2 = numpy.array((z) * (z))
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z4 = numpy.array((z2) * (z2))
        z3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z3 = numpy.array((z) * (z2))
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(
            (z3)
            * (
                (
                    (numpy.float64(6.281006949579927e-63))
                    + ((z2) * (numpy.float64(1.779055995675284e-104)))
                )
                + (
                    (z4)
                    * (
                        (numpy.float64(5.099053215602634e-146))
                        + ((z2) * (numpy.float64(1.4640479742404237e-187)))
                    )
                )
            )
        )
        eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        eps = numpy.array(
            ((z3) * (numpy.float64(8.636168555094445e-78)))
            + (numpy.copysign(numpy.float64(4.930380657631324e-32), z))
        )
        th = numpy.array(
            mulddd(
                numpy.array(numpy.float64(2.6610324844426207e-21)),
                numpy.array(numpy.float64(1.0373161876273278e-37)),
                z,
                tl,
            )
        )
        th = numpy.array(fastsumddd(th, tl, f, tl))
        if (iq_0) == (numpy.uint64(32)):
            ith: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ith = numpy.array((numpy.float64(-1.0)) / (th))
            tl = numpy.array(
                (
                    (
                        _utils.mul_add_float64(
                            numpy.array(ith),
                            numpy.array(th),
                            numpy.array(numpy.float64(1.0)),
                        )
                    )
                    + ((tl) * (ith))
                )
                * (ith)
            )
            th = numpy.array(ith)
        else:
            nl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            nl_0 = numpy.array(
                ((lut_0)[(iq_0).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            )
            nh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            nh_0 = numpy.array(
                ((lut_0)[(iq_0).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(1)
                ]
            )
            nh_0 = numpy.array(
                (nh_0)
                * (
                    (lut_0_1_2)[
                        ((ms) + (numpy.int64(1))).astype(numpy.uintp, casting="unsafe")
                    ]
                )
            )
            nl_0 = numpy.array(
                (nl_0)
                * (
                    (lut_0_1_2)[
                        ((ms) + (numpy.int64(1))).astype(numpy.uintp, casting="unsafe")
                    ]
                )
            )
            ml: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            mh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            mh = numpy.array(muldd_acc(th, tl, nh_0, nl_0, ml))
            dm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            dn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            mh = numpy.array(fasttwosub(numpy.array(numpy.float64(1.0)), mh, dm))
            ml = numpy.array((dm) - (ml))
            nh_0 = numpy.array(fasttwosum(nh_0, th, dn))
            nl_0 = numpy.array((nl_0) + ((dn) + (tl)))
            imh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            imh = numpy.array((numpy.float64(1.0)) / (mh))
            th = numpy.array((nh_0) * (imh))
            tl = numpy.array(
                (
                    _utils.mul_add_float64(
                        numpy.array(nh_0), numpy.array(imh), numpy.array(-(th))
                    )
                )
                + (
                    (
                        (nl_0)
                        + (
                            (nh_0)
                            * (
                                (
                                    _utils.mul_add_float64(
                                        numpy.array(-(mh)),
                                        numpy.array(imh),
                                        numpy.array(numpy.float64(1.0)),
                                    )
                                )
                                - ((ml) * (imh))
                            )
                        )
                    )
                    * (imh)
                )
            )

        eps = numpy.array((eps) + ((eps) * ((th) * (th))))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb = numpy.array((th) + ((tl) - (eps)))
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub = numpy.array((th) + ((tl) + (eps)))
        if (lb) == (ub):
            return numpy.array(lb)

        z = numpy.array((z) * (numpy.float64(1.0842021724855044e-19)))
        z2 = numpy.array((z) * (z))
        dz2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dz2 = numpy.array(
            _utils.mul_add_float64(numpy.array(z), numpy.array(z), numpy.array(-(z2)))
        )
        tl = numpy.array(
            (z2)
            * (
                (numpy.float64(1.7255646049060546e-20))
                + (
                    (z2)
                    * (
                        (numpy.float64(4.212795514202248e-24))
                        + ((z2) * (numpy.float64(1.0295197365311714e-27)))
                    )
                )
            )
        )
        th = numpy.array(polydd(z2, dz2, numpy.array(numpy.int32(5)), lut_0_1_2_3, tl))
        th = numpy.array(mulddd(th, tl, z, tl))
        if (iq_0) == (numpy.uint64(32)):
            ith_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ith_0 = numpy.array((numpy.float64(-1.0)) / (th))
            tl = numpy.array(
                (
                    (
                        _utils.mul_add_float64(
                            numpy.array(ith_0),
                            numpy.array(th),
                            numpy.array(numpy.float64(1.0)),
                        )
                    )
                    + ((tl) * (ith_0))
                )
                * (ith_0)
            )
            th = numpy.array(ith_0)
        else:
            nl_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            nl_0_1 = numpy.array(
                ((lut_0)[(iq_0).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            )
            nh_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            nh_0_1 = numpy.array(
                ((lut_0)[(iq_0).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(1)
                ]
            )
            nh_0_1 = numpy.array(
                (nh_0_1)
                * (
                    (lut_0_1_2)[
                        ((ms) + (numpy.int64(1))).astype(numpy.uintp, casting="unsafe")
                    ]
                )
            )
            nl_0_1 = numpy.array(
                (nl_0_1)
                * (
                    (lut_0_1_2)[
                        ((ms) + (numpy.int64(1))).astype(numpy.uintp, casting="unsafe")
                    ]
                )
            )
            ml_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            mh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            mh_0 = numpy.array(muldd_acc(th, tl, nh_0_1, nl_0_1, ml_0))
            dm_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            dn_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            mh_0 = numpy.array(fasttwosub(numpy.array(numpy.float64(1.0)), mh_0, dm_0))
            ml_0 = numpy.array((dm_0) - (ml_0))
            nh_0_1 = numpy.array(fasttwosum(nh_0_1, th, dn_0))
            nl_0_1 = numpy.array((nl_0_1) + ((dn_0) + (tl)))
            th = numpy.array(divdd(nh_0_1, nl_0_1, mh_0, ml_0, tl))

        th = numpy.array(fasttwosum(th, tl, tl))
        res = numpy.array(th)
    else:
        if (ax) == (numpy.uint64(0)):
            return numpy.array(x)

        if (ax) < (numpy.uint64(4368491638549381120)):
            if (ax) < (numpy.uint64(481885160128643072)):
                e_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                    (), dtype=numpy.int32
                )
                e_0_1 = numpy.array(
                    ((ax) >> (numpy.uint64(52))).astype(numpy.int32, casting="unsafe")
                )
                sc: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                sc = numpy.array(
                    (
                        (
                            (
                                (numpy.int64(2045))
                                - ((e_0_1).astype(numpy.int64, casting="safe"))
                            ).view(numpy.uint64)
                        )
                        << (numpy.uint64(52))
                    ).view(numpy.float64)
                )
                isc: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                isc = numpy.array(
                    (
                        (
                            (
                                (numpy.int64(1))
                                + ((e_0_1).astype(numpy.int64, casting="safe"))
                            ).view(numpy.uint64)
                        )
                        << (numpy.uint64(52))
                    ).view(numpy.float64)
                )
                z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                z_0 = numpy.array((x) * (sc))
                th = numpy.array(
                    mulddd(
                        numpy.array(numpy.float64(3.141592653589793)),
                        numpy.array(numpy.float64(1.2246467991473532e-16)),
                        z_0,
                        tl,
                    )
                )
                res = numpy.array((th) * (isc))
                if (numpy.abs(res)) < (numpy.float64(2.2250738585072014e-308)):
                    o: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    o = numpy.array(
                        numpy.copysign(numpy.float64(2.2250738585072014e-308), x)
                    )
                    v0b: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    v0b = numpy.array(((o) + (res)) * (sc))
                    v0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    v0h = numpy.array((res) * (sc))
                    tl = numpy.array((tl) + ((th) - (v0h)))
                    v0b = numpy.array((v0b) + (tl))
                    return numpy.array(((v0b) * (isc)) - (o))

            else:
                th = numpy.array(
                    mulddd(
                        numpy.array(numpy.float64(3.141592653589793)),
                        numpy.array(numpy.float64(1.2246467991473532e-16)),
                        x,
                        tl,
                    )
                )
                res = numpy.array(th)

        else:
            x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            x2 = numpy.array((x) * (x))
            x3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            x3 = numpy.array((x) * (x2))
            f_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            f_0 = numpy.array(
                (x3)
                * (
                    (numpy.float64(10.33542556009994))
                    + (
                        (x2)
                        * (
                            (numpy.float64(40.80262463803622))
                            + ((x2) * (numpy.float64(163.0000102605464)))
                        )
                    )
                )
            )
            px1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            px0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            px0 = numpy.array(
                mulddd(
                    numpy.array(numpy.float64(3.141592653589793)),
                    numpy.array(numpy.float64(1.2246467991473532e-16)),
                    x,
                    px1,
                )
            )
            th = numpy.array(fastsumddd(px0, px1, f_0, tl))
            eps_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            eps_0 = numpy.array(
                (x)
                * (
                    ((x2) * (numpy.float64(7.549516567451064e-15)))
                    + (numpy.float64(3.944304526105059e-31))
                )
            )
            lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            lb_0 = numpy.array((th) + ((tl) - (eps_0)))
            ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ub_0 = numpy.array((th) + ((tl) + (eps_0)))
            if (lb_0) == (ub_0):
                return numpy.array(lb_0)

            dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            dx2 = numpy.array(
                _utils.mul_add_float64(
                    numpy.array(x), numpy.array(x), numpy.array(-(x2))
                )
            )
            dx3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            dx3 = numpy.array(
                (
                    _utils.mul_add_float64(
                        numpy.array(x2), numpy.array(x), numpy.array(-(x3))
                    )
                )
                + ((dx2) * (x))
            )
            dv: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            tl = numpy.array(
                (x2)
                * (
                    (numpy.float64(651.9097561458326))
                    + ((x2) * (numpy.float64(2607.6010593946085)))
                )
            )
            th = numpy.array(
                polydd(x2, dx2, numpy.array(numpy.int32(3)), lut_0_1_2_3_4_5_6, tl)
            )
            th = numpy.array(muldd_acc(x3, dx3, th, tl, tl))
            th = numpy.array(fasttwosum(px0, th, dv))
            tl = numpy.array(((tl) + (px1)) + (dv))
            th = numpy.array(fasttwosum(th, tl, tl))
            res = numpy.array(th)

    ul: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ul = numpy.array(tl)
    uh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    uh = numpy.array(th)
    er: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    er = numpy.array(
        (((ul).view(numpy.uint64)) + (numpy.uint64(6)))
        & (numpy.uint64(4503599627370495))
    )
    de: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    de = numpy.array(
        ((((uh).view(numpy.uint64)) - ((ul).view(numpy.uint64))) >> (numpy.uint64(52)))
        & (numpy.uint64(2047))
    )
    if ((er) <= (numpy.uint64(12))) or ((de) > (numpy.uint64(102))):
        return numpy.array(as_tanpi_database(x, res))

    return numpy.array(res)


tanpi_vectorised = numpy.vectorize(
    tanpi_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
