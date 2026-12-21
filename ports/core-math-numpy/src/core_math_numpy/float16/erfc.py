# Correctly-rounded complementary error function for the binary16 format
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/erfc/erfcf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

E: typing.Final[
    numpy.ndarray[tuple[typing.Literal[128]], numpy.dtype[numpy.float64]]
] = numpy.array(
    [
        numpy.float64(1.0),
        numpy.float64(1.0054299011128027),
        numpy.float64(1.0108892860517005),
        numpy.float64(1.016378314910953),
        numpy.float64(1.0218971486541166),
        numpy.float64(1.0274459491187637),
        numpy.float64(1.0330248790212284),
        numpy.float64(1.0386341019613787),
        numpy.float64(1.0442737824274138),
        numpy.float64(1.0499440858006872),
        numpy.float64(1.0556451783605572),
        numpy.float64(1.061377227289262),
        numpy.float64(1.0671404006768237),
        numpy.float64(1.0729348675259756),
        numpy.float64(1.0787607977571199),
        numpy.float64(1.0846183622133092),
        numpy.float64(1.0905077326652577),
        numpy.float64(1.0964290818163769),
        numpy.float64(1.102382583307841),
        numpy.float64(1.1083684117236787),
        numpy.float64(1.1143867425958924),
        numpy.float64(1.1204377524096067),
        numpy.float64(1.1265216186082418),
        numpy.float64(1.1326385195987192),
        numpy.float64(1.1387886347566916),
        numpy.float64(1.1449721444318042),
        numpy.float64(1.1511892299529827),
        numpy.float64(1.1574400736337511),
        numpy.float64(1.1637248587775775),
        numpy.float64(1.1700437696832502),
        numpy.float64(1.1763969916502812),
        numpy.float64(1.182784710984341),
        numpy.float64(1.189207115002721),
        numpy.float64(1.1956643920398273),
        numpy.float64(1.202156731452703),
        numpy.float64(1.2086843236265816),
        numpy.float64(1.215247359980469),
        numpy.float64(1.2218460329727576),
        numpy.float64(1.22848053610687),
        numpy.float64(1.2351510639369334),
        numpy.float64(1.241857812073484),
        numpy.float64(1.2486009771892048),
        numpy.float64(1.255380757024691),
        numpy.float64(1.2621973503942507),
        numpy.float64(1.2690509571917332),
        numpy.float64(1.275941778396392),
        numpy.float64(1.2828700160787783),
        numpy.float64(1.2898358734066657),
        numpy.float64(1.2968395546510096),
        numpy.float64(1.3038812651919358),
        numpy.float64(1.3109612115247644),
        numpy.float64(1.318079601266064),
        numpy.float64(1.3252366431597413),
        numpy.float64(1.3324325470831615),
        numpy.float64(1.339667524053303),
        numpy.float64(1.3469417862329458),
        numpy.float64(1.3542555469368927),
        numpy.float64(1.3616090206382248),
        numpy.float64(1.3690024229745905),
        numpy.float64(1.3764359707545302),
        numpy.float64(1.383909881963832),
        numpy.float64(1.3914243757719262),
        numpy.float64(1.3989796725383112),
        numpy.float64(1.4065759938190154),
        numpy.float64(1.4142135623730951),
        numpy.float64(1.4218926021691656),
        numpy.float64(1.42961333839197),
        numpy.float64(1.4373759974489824),
        numpy.float64(1.4451808069770467),
        numpy.float64(1.4530279958490526),
        numpy.float64(1.460917794180647),
        numpy.float64(1.4688504333369818),
        numpy.float64(1.4768261459394993),
        numpy.float64(1.4848451658727524),
        numpy.float64(1.4929077282912648),
        numpy.float64(1.5010140696264256),
        numpy.float64(1.5091644275934228),
        numpy.float64(1.5173590411982147),
        numpy.float64(1.5255981507445384),
        numpy.float64(1.533881997840956),
        numpy.float64(1.5422108254079407),
        numpy.float64(1.550584877685),
        numpy.float64(1.559004400237837),
        numpy.float64(1.567469639965553),
        numpy.float64(1.5759808451078865),
        numpy.float64(1.5845382652524937),
        numpy.float64(1.593142151342267),
        numpy.float64(1.6017927556826934),
        numpy.float64(1.6104903319492543),
        numpy.float64(1.6192351351948637),
        numpy.float64(1.6280274218573478),
        numpy.float64(1.6368674497669644),
        numpy.float64(1.645755478153965),
        numpy.float64(1.6546917676561943),
        numpy.float64(1.6636765803267364),
        numpy.float64(1.6727101796415966),
        numpy.float64(1.681792830507429),
        numpy.float64(1.6909247992693053),
        numpy.float64(1.7001063537185235),
        numpy.float64(1.709337763100463),
        numpy.float64(1.718619298122478),
        numpy.float64(1.7279512309618377),
        numpy.float64(1.7373338352737062),
        numpy.float64(1.746767386199169),
        numpy.float64(1.7562521603732995),
        numpy.float64(1.7657884359332727),
        numpy.float64(1.7753764925265212),
        numpy.float64(1.785016611318935),
        numpy.float64(1.7947090750031072),
        numpy.float64(1.804454167806624),
        numpy.float64(1.8142521755003989),
        numpy.float64(1.8241033854070534),
        numpy.float64(1.8340080864093424),
        numpy.float64(1.843966568958626),
        numpy.float64(1.8539791250833855),
        numpy.float64(1.864046048397789),
        numpy.float64(1.8741676341103),
        numpy.float64(1.8843441790323345),
        numpy.float64(1.8945759815869656),
        numpy.float64(1.9048633418176741),
        numpy.float64(1.9152065613971474),
        numpy.float64(1.925605943636125),
        numpy.float64(1.9360617934922943),
        numpy.float64(1.9465744175792332),
        numpy.float64(1.9571441241754002),
        numpy.float64(1.9677712232331759),
        numpy.float64(1.978456026387951),
        numpy.float64(1.9891988469672663),
    ]
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def erfc(
    xf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded complementary error function for the binary16 format"""
    return erfc_vectorised(xf16)


def erfc_scalar(xf16: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    xf16 = numpy.array(xf16, copy=True)
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ax = numpy.array(numpy.abs(x))
    axd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    axd = numpy.array((ax).astype(numpy.float64, casting="safe"))
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((axd) * (axd))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    at: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    at = numpy.array(((t).view(numpy.uint32)) & (numpy.uint32(2147483647)))
    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    sgn = numpy.array(((t).view(numpy.uint32)) >> (numpy.uint32(31)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i = numpy.array(numpy.int64((at) > (numpy.uint32(1074073600))))
    if ((t).view(numpy.uint32)) > (numpy.uint32(3228911562)):
        if ((t).view(numpy.uint32)) >= (numpy.uint32(4286578688)):
            if ((t).view(numpy.uint32)) == (numpy.uint32(4286578688)):
                return numpy.array(numpy.float16(2.0))

            return numpy.array(((x) + (x)).astype(numpy.float16, casting="unsafe"))

        return numpy.array(numpy.float16(2.0))

    if (at) >= (numpy.uint32(1092673020)):
        if (at) >= (numpy.uint32(2139095040)):
            if (at) == (numpy.uint32(2139095040)):
                return numpy.array(numpy.float16(0.0))

            return numpy.array(((x) + (x)).astype(numpy.float16, casting="unsafe"))

        return numpy.array(numpy.float16(0.0))

    if (at) <= (numpy.uint32(1035468800)):
        if ((t).view(numpy.uint32)) == (numpy.uint32(3077349218)):
            return numpy.array(numpy.float16(1.0))

        if (at) <= (numpy.uint32(853729220)):
            if (at) == (numpy.uint32(0)):
                return numpy.array(numpy.float16(1.0))

            d: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
            d = numpy.array([numpy.float32(-1.4901161e-8), numpy.float32(2.9802322e-8)])
            return numpy.array(
                (
                    (numpy.float32(1.0))
                    + ((d)[(sgn).astype(numpy.uintp, casting="safe")])
                ).astype(numpy.float16, casting="unsafe")
            )

        c: numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float64]]
        c = numpy.array(
            [
                numpy.float64(1.1283791670955126),
                numpy.float64(-0.37612638903148427),
                numpy.float64(0.11283791635934358),
                numpy.float64(-0.02686604912025618),
                numpy.float64(0.005206760160490499),
            ]
        )
        f0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f0 = numpy.array(
            ((x).astype(numpy.float64, casting="safe"))
            * (
                ((c)[numpy.uintp(0)])
                + (
                    (x2)
                    * (
                        ((c)[numpy.uintp(1)])
                        + (
                            (x2)
                            * (
                                ((c)[numpy.uintp(2)])
                                + (
                                    (x2)
                                    * (
                                        ((c)[numpy.uintp(3)])
                                        + ((x2) * ((c)[numpy.uintp(4)]))
                                    )
                                )
                            )
                        )
                    )
                )
            )
        )
        return numpy.array(
            ((numpy.float64(1.0)) - (f0)).astype(numpy.float16, casting="unsafe")
        )

    iln2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln2 = numpy.array(numpy.float64(1.4426950408889634))
    ln2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln2h = numpy.array(numpy.float64(0.005415212348111709))
    ln2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln2l = numpy.array(numpy.float64(1.2864023133262396e-14))
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    jt = numpy.array(
        utils.mul_add_float64(
            numpy.array(x2),
            numpy.array(iln2),
            numpy.array(numpy.float64(-1024.00390625)),
        )
    )
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j = numpy.array(
        ((((jt).view(numpy.uint64)) << (numpy.uint64(12))).view(numpy.int64))
        >> (numpy.int64(48))
    )
    S: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    S = numpy.array(
        (
            (
                (
                    ((j) >> (numpy.int64(7)))
                    + (
                        ((numpy.uint32(1023)) | ((sgn) << (numpy.uint32(11)))).astype(
                            numpy.int64, casting="safe"
                        )
                    )
                ).view(numpy.uint64)
            )
            << (numpy.uint64(52))
        ).view(numpy.float64)
    )
    ch: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    ch = numpy.array(
        [
            numpy.float64(-0.4999999999998181),
            numpy.float64(0.16666666666681407),
            numpy.float64(-0.04166669845578799),
            numpy.float64(0.008333328785338493),
        ]
    )
    d_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d_0 = numpy.array(
        ((x2) + ((ln2h) * ((j).astype(numpy.float64, casting="unsafe"))))
        + ((ln2l) * ((j).astype(numpy.float64, casting="unsafe")))
    )
    d2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d2 = numpy.array((d_0) * (d_0))
    e0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    e0 = numpy.array(
        (E)[((j) & (numpy.int64(127))).astype(numpy.uintp, casting="unsafe")]
    )
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f = numpy.array(
        (d_0)
        + (
            (d2)
            * (
                (((ch)[numpy.uintp(0)]) + ((d_0) * ((ch)[numpy.uintp(1)])))
                + ((d2) * (((ch)[numpy.uintp(2)]) + ((d_0) * ((ch)[numpy.uintp(3)]))))
            )
        )
    )
    ct: numpy.ndarray[
        tuple[typing.Literal[2], typing.Literal[16]], numpy.dtype[numpy.float64]
    ]
    ct = numpy.array(
        [
            numpy.array(
                [
                    numpy.float64(0.8777023949849978),
                    numpy.float64(3.7),
                    numpy.float64(0.4634594459136497),
                    numpy.float64(-1.4411533473283251),
                    numpy.float64(2.4804529237471646),
                    numpy.float64(-3.2268872806885516),
                    numpy.float64(3.1822789433641323),
                    numpy.float64(-2.3097311555393483),
                    numpy.float64(1.120893497742982),
                    numpy.float64(-0.24054063081368343),
                    numpy.float64(-0.0923431569772441),
                    numpy.float64(0.07445755843308839),
                    numpy.float64(0.001303398643906896),
                    numpy.float64(-0.016107485379421634),
                    numpy.float64(0.0011106794945719596),
                    numpy.float64(0.003590883161041724),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(4.304476145626969),
                    numpy.float64(2.95),
                    numpy.float64(0.1277870732084466),
                    numpy.float64(-0.2050575647371633),
                    numpy.float64(0.11677187850253941),
                    numpy.float64(-0.05604779654508989),
                    numpy.float64(0.021876078119428374),
                    numpy.float64(-0.006440300708301159),
                    numpy.float64(0.0011412012141349293),
                    numpy.float64(3.8348710612507015e-5),
                    numpy.float64(-8.722199940010998e-5),
                    numpy.float64(1.5843323715748103e-5),
                    numpy.float64(4.583168277792045e-6),
                    numpy.float64(-2.13078125377227e-6),
                    numpy.float64(-2.1255636530549933e-7),
                    numpy.float64(2.2754647679221864e-7),
                ]
            ),
        ]
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        ((axd) - (((ct)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]))
        / ((axd) + (((ct)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]))
    )
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    z8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z8 = numpy.array((z4) * (z4))
    c_0: numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]]
    c_0 = ((ct)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(3) :]
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array(
        (
            (
                (((c_0)[numpy.uintp(0)]) + ((z) * ((c_0)[numpy.uintp(1)])))
                + ((z2) * (((c_0)[numpy.uintp(2)]) + ((z) * ((c_0)[numpy.uintp(3)]))))
            )
            + (
                (z4)
                * (
                    (((c_0)[numpy.uintp(4)]) + ((z) * ((c_0)[numpy.uintp(5)])))
                    + (
                        (z2)
                        * (((c_0)[numpy.uintp(6)]) + ((z) * ((c_0)[numpy.uintp(7)])))
                    )
                )
            )
        )
        + (
            (z8)
            * (
                (
                    (((c_0)[numpy.uintp(8)]) + ((z) * ((c_0)[numpy.uintp(9)])))
                    + (
                        (z2)
                        * (((c_0)[numpy.uintp(10)]) + ((z) * ((c_0)[numpy.uintp(11)])))
                    )
                )
                + ((z4) * ((c_0)[numpy.uintp(12)]))
            )
        )
    )
    s = numpy.array(
        (((ct)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(2)])
        + ((z) * (s))
    )
    off: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
    off = numpy.array([numpy.float64(0.0), numpy.float64(2.0)])
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(((S) * ((e0) - ((f) * (e0)))) * (s))
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y = numpy.array(((off)[(sgn).astype(numpy.uintp, casting="safe")]) + (r))
    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


erfc_vectorised = numpy.vectorize(
    erfc_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
