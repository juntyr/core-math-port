# Correctly-rounded exponential function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/expm1/expm1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["expm1"]

import typing

import numpy

from .. import _utils

lut_0_1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[32]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0),
        numpy.float64(1.0218971486541166),
        numpy.float64(1.0442737824274138),
        numpy.float64(1.0671404006768237),
        numpy.float64(1.0905077326652577),
        numpy.float64(1.1143867425958924),
        numpy.float64(1.1387886347566916),
        numpy.float64(1.1637248587775775),
        numpy.float64(1.189207115002721),
        numpy.float64(1.215247359980469),
        numpy.float64(1.241857812073484),
        numpy.float64(1.2690509571917332),
        numpy.float64(1.2968395546510096),
        numpy.float64(1.3252366431597413),
        numpy.float64(1.3542555469368927),
        numpy.float64(1.383909881963832),
        numpy.float64(1.4142135623730951),
        numpy.float64(1.4451808069770467),
        numpy.float64(1.4768261459394993),
        numpy.float64(1.5091644275934228),
        numpy.float64(1.5422108254079407),
        numpy.float64(1.5759808451078865),
        numpy.float64(1.6104903319492543),
        numpy.float64(1.645755478153965),
        numpy.float64(1.681792830507429),
        numpy.float64(1.718619298122478),
        numpy.float64(1.7562521603732995),
        numpy.float64(1.7947090750031072),
        numpy.float64(1.8340080864093424),
        numpy.float64(1.8741676341103),
        numpy.float64(1.9152065613971474),
        numpy.float64(1.9571441241754002),
    ],
    shape=(32,),
    dtype=numpy.float64,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def expm1(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded exponential function biased by 1 for binary32 value."""
    return expm1_vectorised(x)  # type: ignore[return-value]


def expm1_scalar(x: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array((ux) << (numpy.uint32(1)))
    if (ax) < (numpy.uint32(2084569088)):
        if (ax) < (numpy.uint32(1735002600)):
            if (ax) == (numpy.uint32(0)):
                return numpy.array(x)

            res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            res = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(numpy.abs(x)),
                    numpy.array(numpy.float32(2.9802322e-8)),
                    numpy.array(x),
                )
            )
            return numpy.array(res)

        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2 = numpy.array((z) * (z))
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z4 = numpy.array((z2) * (z2))
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        r = numpy.array(
            (z)
            + (
                (z2)
                * (
                    (
                        (
                            (numpy.float64(0.49999999999999656))
                            + ((z) * (numpy.float64(0.16666666666667135)))
                        )
                        + (
                            (z2)
                            * (
                                (numpy.float64(0.041666666668544565))
                                + ((z) * (numpy.float64(0.008333333332479211)))
                            )
                        )
                    )
                    + (
                        (z4)
                        * (
                            (
                                (numpy.float64(0.0013888886118215516))
                                + ((z) * (numpy.float64(0.00019841274040338812)))
                            )
                            + (
                                (z2)
                                * (
                                    (numpy.float64(2.4816724201894197e-5))
                                    + ((z) * (numpy.float64(2.755731951095977e-6)))
                                )
                            )
                        )
                    )
                )
            )
        )
        return numpy.array((r).astype(numpy.float32, casting="unsafe"))

    if (ax) >= (numpy.uint32(2237850672)):
        if (ax) > (numpy.uint32(4278190080)):
            return numpy.array((x) + (x))

        if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            if (ax) == (numpy.uint32(4278190080)):
                return numpy.array(numpy.float32(-1.0))

            return numpy.array(numpy.float32(-1.0))

        if (ax) == (numpy.uint32(4278190080)):
            return numpy.array((x) * (x))

        return numpy.array((numpy.float32(3.4028235e38)) * (x))

    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a = numpy.array((numpy.float64(46.16624130844683)) * (z))
    ia: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ia = numpy.array(numpy.rint(a))
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((a) - (ia))
    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2 = numpy.array((h) * (h))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    u = numpy.array((ia) + (numpy.float64(6755399441055744.0)))
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2 = numpy.array(
        (numpy.float64(0.0002345984913513542))
        + ((h) * (numpy.float64(1.6938658699950235e-6)))
    )
    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c0 = numpy.array(
        (numpy.float64(1.0)) + ((h) * (numpy.float64(0.021660849391257477)))
    )
    sv: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sv = numpy.array(
        (
            (
                (
                    (lut_0_1)[
                        (((u).view(numpy.uint64)) & (numpy.uint64(31))).astype(
                            numpy.uintp, casting="unsafe"
                        )
                    ]
                ).view(numpy.uint64)
            )
            + ((((u).view(numpy.uint64)) >> (numpy.uint64(5))) << (numpy.uint64(52)))
        ).view(numpy.float64)
    )
    r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r_0 = numpy.array((((c0) + ((h2) * (c2))) * (sv)) - (numpy.float64(1.0)))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r_0).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(
        ((r_0) - ((sv) * (numpy.float64(1.433306806575274e-10)))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) != (lb):
        if (ux) > (numpy.uint32(3247087907)):
            return numpy.array(numpy.float32(-1.0))

        s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        s = numpy.array(sv)
        h = numpy.array(
            (((numpy.float64(46.16624128818512)) * (z)) - (ia))
            + ((numpy.float64(2.026170940661134e-8)) * (z))
        )
        h2 = numpy.array((h) * (h))
        w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        w = numpy.array((s) * (h))
        r_0 = numpy.array(
            ((s) - (numpy.float64(1.0)))
            + (
                (w)
                * (
                    (
                        (numpy.float64(0.02166084939249829))
                        + ((h) * (numpy.float64(0.0002345961982022468)))
                    )
                    + (
                        (h2)
                        * (
                            (
                                (numpy.float64(1.6938509724129055e-6))
                                + ((h) * (numpy.float64(9.172562701702629e-9)))
                            )
                            + (
                                (h2)
                                * (
                                    (numpy.float64(3.973729405780548e-11))
                                    + ((h) * (numpy.float64(1.4345723178374038e-13)))
                                )
                            )
                        )
                    )
                )
            )
        )
        ub = numpy.array((r_0).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


expm1_vectorised = numpy.vectorize(
    expm1_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
