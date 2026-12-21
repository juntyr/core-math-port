# Correctly-rounded sine of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/sinpi/sinpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def sinpi(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded sine of binary32 value for angles in half-revolutions"""
    return sinpi_vectorised(x)


def sinpi_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    sn: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    sn = numpy.array(
        [
            numpy.float64(1.142904749427467e-11),
            numpy.float64(-2.488163196168101e-34),
            numpy.float64(1.625023320396236e-57),
        ]
    )
    cn: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    cn = numpy.array(
        [
            numpy.float64(-6.531156331319305e-23),
            numpy.float64(7.109333835435933e-46),
            numpy.float64(-3.0954114513195225e-69),
        ]
    )
    S: numpy.ndarray[tuple[typing.Literal[128]], numpy.dtype[numpy.float64]]
    S = numpy.array(
        [
            numpy.float64(0.0),
            numpy.float64(0.049067674327418015),
            numpy.float64(0.0980171403295606),
            numpy.float64(0.14673047445536175),
            numpy.float64(0.19509032201612828),
            numpy.float64(0.2429801799032639),
            numpy.float64(0.2902846772544624),
            numpy.float64(0.33688985339222005),
            numpy.float64(0.3826834323650898),
            numpy.float64(0.4275550934302821),
            numpy.float64(0.47139673682599764),
            numpy.float64(0.5141027441932218),
            numpy.float64(0.5555702330196022),
            numpy.float64(0.5956993044924334),
            numpy.float64(0.6343932841636455),
            numpy.float64(0.6715589548470184),
            numpy.float64(0.7071067811865476),
            numpy.float64(0.7409511253549591),
            numpy.float64(0.773010453362737),
            numpy.float64(0.8032075314806449),
            numpy.float64(0.8314696123025452),
            numpy.float64(0.8577286100002721),
            numpy.float64(0.881921264348355),
            numpy.float64(0.9039892931234433),
            numpy.float64(0.9238795325112867),
            numpy.float64(0.9415440651830208),
            numpy.float64(0.9569403357322088),
            numpy.float64(0.970031253194544),
            numpy.float64(0.9807852804032304),
            numpy.float64(0.989176509964781),
            numpy.float64(0.9951847266721969),
            numpy.float64(0.9987954562051724),
            numpy.float64(1.0),
            numpy.float64(0.9987954562051724),
            numpy.float64(0.9951847266721969),
            numpy.float64(0.989176509964781),
            numpy.float64(0.9807852804032304),
            numpy.float64(0.970031253194544),
            numpy.float64(0.9569403357322088),
            numpy.float64(0.9415440651830208),
            numpy.float64(0.9238795325112867),
            numpy.float64(0.9039892931234433),
            numpy.float64(0.881921264348355),
            numpy.float64(0.8577286100002721),
            numpy.float64(0.8314696123025452),
            numpy.float64(0.8032075314806449),
            numpy.float64(0.773010453362737),
            numpy.float64(0.7409511253549591),
            numpy.float64(0.7071067811865476),
            numpy.float64(0.6715589548470184),
            numpy.float64(0.6343932841636455),
            numpy.float64(0.5956993044924334),
            numpy.float64(0.5555702330196022),
            numpy.float64(0.5141027441932218),
            numpy.float64(0.47139673682599764),
            numpy.float64(0.4275550934302821),
            numpy.float64(0.3826834323650898),
            numpy.float64(0.33688985339222005),
            numpy.float64(0.2902846772544624),
            numpy.float64(0.2429801799032639),
            numpy.float64(0.19509032201612828),
            numpy.float64(0.14673047445536175),
            numpy.float64(0.0980171403295606),
            numpy.float64(0.049067674327418015),
            numpy.float64(0.0),
            numpy.float64(-0.049067674327418015),
            numpy.float64(-0.0980171403295606),
            numpy.float64(-0.14673047445536175),
            numpy.float64(-0.19509032201612828),
            numpy.float64(-0.2429801799032639),
            numpy.float64(-0.2902846772544624),
            numpy.float64(-0.33688985339222005),
            numpy.float64(-0.3826834323650898),
            numpy.float64(-0.4275550934302821),
            numpy.float64(-0.47139673682599764),
            numpy.float64(-0.5141027441932218),
            numpy.float64(-0.5555702330196022),
            numpy.float64(-0.5956993044924334),
            numpy.float64(-0.6343932841636455),
            numpy.float64(-0.6715589548470184),
            numpy.float64(-0.7071067811865476),
            numpy.float64(-0.7409511253549591),
            numpy.float64(-0.773010453362737),
            numpy.float64(-0.8032075314806449),
            numpy.float64(-0.8314696123025452),
            numpy.float64(-0.8577286100002721),
            numpy.float64(-0.881921264348355),
            numpy.float64(-0.9039892931234433),
            numpy.float64(-0.9238795325112867),
            numpy.float64(-0.9415440651830208),
            numpy.float64(-0.9569403357322088),
            numpy.float64(-0.970031253194544),
            numpy.float64(-0.9807852804032304),
            numpy.float64(-0.989176509964781),
            numpy.float64(-0.9951847266721969),
            numpy.float64(-0.9987954562051724),
            numpy.float64(-1.0),
            numpy.float64(-0.9987954562051724),
            numpy.float64(-0.9951847266721969),
            numpy.float64(-0.989176509964781),
            numpy.float64(-0.9807852804032304),
            numpy.float64(-0.970031253194544),
            numpy.float64(-0.9569403357322088),
            numpy.float64(-0.9415440651830208),
            numpy.float64(-0.9238795325112867),
            numpy.float64(-0.9039892931234433),
            numpy.float64(-0.881921264348355),
            numpy.float64(-0.8577286100002721),
            numpy.float64(-0.8314696123025452),
            numpy.float64(-0.8032075314806449),
            numpy.float64(-0.773010453362737),
            numpy.float64(-0.7409511253549591),
            numpy.float64(-0.7071067811865476),
            numpy.float64(-0.6715589548470184),
            numpy.float64(-0.6343932841636455),
            numpy.float64(-0.5956993044924334),
            numpy.float64(-0.5555702330196022),
            numpy.float64(-0.5141027441932218),
            numpy.float64(-0.47139673682599764),
            numpy.float64(-0.4275550934302821),
            numpy.float64(-0.3826834323650898),
            numpy.float64(-0.33688985339222005),
            numpy.float64(-0.2902846772544624),
            numpy.float64(-0.2429801799032639),
            numpy.float64(-0.19509032201612828),
            numpy.float64(-0.14673047445536175),
            numpy.float64(-0.0980171403295606),
            numpy.float64(-0.049067674327418015),
        ]
    )
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ix = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        ((((ix).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255))).view(
            numpy.int32
        )
    )
    if (e) == (numpy.int32(255)):
        if (((ix).view(numpy.uint32)) << (numpy.uint32(9))) == (numpy.uint32(0)):
            return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

        return numpy.array((x) + (x))

    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    m = numpy.array(
        (
            (((ix).view(numpy.uint32)) & (numpy.uint32(8388607)))
            | (numpy.uint32(8388608))
        ).view(numpy.int32)
    )
    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    sgn = numpy.array(((ix).view(numpy.uint32)).view(numpy.int32))
    sgn = numpy.array((sgn) >> (numpy.int32(31)))
    m = numpy.array(((m) ^ (sgn)) - (sgn))
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    s = numpy.array((numpy.int32(143)) - (e))
    if (s) < (numpy.int32(0)):
        if (s) < (numpy.int32(-6)):
            return numpy.array(numpy.copysign(numpy.float32(0.0), x))

        iq: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        iq = numpy.array(
            (
                ((m).view(numpy.uint32))
                << (((-(s)) - (numpy.int32(1))).view(numpy.uint32))
            ).view(numpy.int32)
        )
        iq = numpy.array((iq) & (numpy.int32(127)))
        if ((iq) == (numpy.int32(0))) or ((iq) == (numpy.int32(64))):
            return numpy.array(numpy.copysign(numpy.float32(0.0), x))

        return numpy.array(
            ((S)[(iq).astype(numpy.uintp, casting="unsafe")]).astype(
                numpy.float32, casting="unsafe"
            )
        )
    else:
        if (s) > (numpy.int32(30)):
            z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z = numpy.array((x).astype(numpy.float64, casting="safe"))
            z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z2 = numpy.array((z) * (z))
            return numpy.array(
                (
                    (z)
                    * (
                        (numpy.float64(3.141592653589793))
                        + ((z2) * (numpy.float64(-5.16771278004997)))
                    )
                ).astype(numpy.float32, casting="unsafe")
            )

    si: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    si = numpy.array((numpy.int32(25)) - (s))
    if ((si) >= (numpy.int32(0))) and (
        (((m).view(numpy.uint32)) << ((si).view(numpy.uint32))) == (numpy.uint32(0))
    ):
        return numpy.array(numpy.copysign(numpy.float32(0.0), x))

    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    k = numpy.array(
        (
            ((m).view(numpy.uint32)) << (((numpy.int32(31)) - (s)).view(numpy.uint32))
        ).view(numpy.int32)
    )
    z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z_0 = numpy.array((k).astype(numpy.float64, casting="safe"))
    z2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2_0 = numpy.array((z_0) * (z_0))
    fs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fs = numpy.array(
        ((sn)[numpy.uintp(0)])
        + ((z2_0) * (((sn)[numpy.uintp(1)]) + ((z2_0) * ((sn)[numpy.uintp(2)]))))
    )
    fc: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fc = numpy.array(
        ((cn)[numpy.uintp(0)])
        + ((z2_0) * (((cn)[numpy.uintp(1)]) + ((z2_0) * ((cn)[numpy.uintp(2)]))))
    )
    iq_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    iq_0 = numpy.array(((m) >> (s)).view(numpy.uint32))
    iq_0 = numpy.array(((iq_0) + (numpy.uint32(1))) >> (numpy.uint32(1)))
    r_is: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    r_is = numpy.array((iq_0) & (numpy.uint32(127)))
    ic: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ic = numpy.array(((iq_0) + (numpy.uint32(32))) & (numpy.uint32(127)))
    ts: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ts = numpy.array((S)[(r_is).astype(numpy.uintp, casting="safe")])
    tc: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tc = numpy.array((S)[(ic).astype(numpy.uintp, casting="safe")])
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(((ts) + (((ts) * (z2_0)) * (fc))) + (((tc) * (z_0)) * (fs)))
    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


sinpi_vectorised = numpy.vectorize(
    sinpi_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
