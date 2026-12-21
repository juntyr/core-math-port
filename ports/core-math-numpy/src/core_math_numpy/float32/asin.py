# Correctly-rounded arc-sine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/asin/asinf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def as_special(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) > (numpy.uint32(4278190080)):
        return numpy.array((x) + (x))

    return numpy.array(numpy.uint32(2143289344).view(numpy.float32))


def poly12(
    z: utils.Scalar[numpy.float64],
    c: numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]],
) -> utils.Scalar[numpy.float64]:
    z = numpy.array(z, copy=True)
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c0 = numpy.array(((c)[numpy.uintp(0)]) + ((z) * ((c)[numpy.uintp(1)])))
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2 = numpy.array(((c)[numpy.uintp(2)]) + ((z) * ((c)[numpy.uintp(3)])))
    c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c4 = numpy.array(((c)[numpy.uintp(4)]) + ((z) * ((c)[numpy.uintp(5)])))
    c6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c6 = numpy.array(((c)[numpy.uintp(6)]) + ((z) * ((c)[numpy.uintp(7)])))
    c8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c8 = numpy.array(((c)[numpy.uintp(8)]) + ((z) * ((c)[numpy.uintp(9)])))
    c10: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c10 = numpy.array(((c)[numpy.uintp(10)]) + ((z) * ((c)[numpy.uintp(11)])))
    c0 = numpy.array((c0) + ((c2) * (z2)))
    c4 = numpy.array((c4) + ((c6) * (z2)))
    c8 = numpy.array((c8) + ((z2) * (c10)))
    c0 = numpy.array((c0) + ((z4) * ((c4) + ((z4) * (c8)))))
    return numpy.array(c0)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def asin(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded arc-sine function for binary32 value."""
    return asin_vectorised(x)


def asin_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    pi2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pi2 = numpy.array(numpy.float64(1.5707963267948966))
    xs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xs = numpy.array((x).astype(numpy.float64, casting="safe"))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) > (numpy.uint32(2130706432)):
        return numpy.array(as_special(x))

    if (ax) < (numpy.uint32(2126680064)):
        if (ax) < (numpy.uint32(1929379840)):
            return numpy.array(
                utils.mul_add_float32(
                    numpy.array(x),
                    numpy.array(numpy.float32(2.9802322e-8)),
                    numpy.array(x),
                )
            )

        b: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
        b = numpy.array(
            [
                numpy.float64(1.000000000000001),
                numpy.float64(0.16666694674143204),
                numpy.float64(0.07497112542795417),
                numpy.float64(0.0458179575336707),
                numpy.float64(0.005331008900413985),
                numpy.float64(0.34410258152367046),
                numpy.float64(-2.680930042099564),
                numpy.float64(15.541270760972983),
                numpy.float64(-63.17329833405016),
                numpy.float64(184.79515144873312),
                numpy.float64(-390.0198166803775),
                numpy.float64(589.2790780950768),
                numpy.float64(-621.89777643639),
                numpy.float64(435.8403729646551),
                numpy.float64(-182.48552714860514),
                numpy.float64(34.63705332873756),
            ]
        )
        z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z = numpy.array(xs)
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
        z16: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z16 = numpy.array((z8) * (z8))
        r = numpy.array(
            (z)
            * (
                (
                    (
                        (((b)[numpy.uintp(0)]) + ((z2) * ((b)[numpy.uintp(1)])))
                        + (
                            (z4)
                            * (((b)[numpy.uintp(2)]) + ((z2) * ((b)[numpy.uintp(3)])))
                        )
                    )
                    + (
                        (z8)
                        * (
                            (((b)[numpy.uintp(4)]) + ((z2) * ((b)[numpy.uintp(5)])))
                            + (
                                (z4)
                                * (
                                    ((b)[numpy.uintp(6)])
                                    + ((z2) * ((b)[numpy.uintp(7)]))
                                )
                            )
                        )
                    )
                )
                + (
                    (z16)
                    * (
                        (
                            (((b)[numpy.uintp(8)]) + ((z2) * ((b)[numpy.uintp(9)])))
                            + (
                                (z4)
                                * (
                                    ((b)[numpy.uintp(10)])
                                    + ((z2) * ((b)[numpy.uintp(11)]))
                                )
                            )
                        )
                        + (
                            (z8)
                            * (
                                (
                                    ((b)[numpy.uintp(12)])
                                    + ((z2) * ((b)[numpy.uintp(13)]))
                                )
                                + (
                                    (z4)
                                    * (
                                        ((b)[numpy.uintp(14)])
                                        + ((z2) * ((b)[numpy.uintp(15)]))
                                    )
                                )
                            )
                        )
                    )
                )
            )
        )
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        lb = numpy.array(
            ((r) - ((z) * (numpy.float64(9.015999891115456e-10)))).astype(
                numpy.float32, casting="unsafe"
            )
        )
        if (ub) == (lb):
            return numpy.array(ub)

    if (ax) < (numpy.uint32(2113929216)):
        c: numpy.ndarray[tuple[typing.Literal[12]], numpy.dtype[numpy.float64]]
        c = numpy.array(
            [
                numpy.float64(0.1666666666666473),
                numpy.float64(0.07500000000425495),
                numpy.float64(0.044642856775806136),
                numpy.float64(0.030381960865898193),
                numpy.float64(0.022371723076598973),
                numpy.float64(0.01736016508415668),
                numpy.float64(0.01388117521087077),
                numpy.float64(0.012193412697105537),
                numpy.float64(0.0064317722535114155),
                numpy.float64(0.019772599269663224),
                numpy.float64(-0.016582844751635805),
                numpy.float64(0.03214361520381252),
            ]
        )
        z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z_0 = numpy.array(xs)
        z2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2_0 = numpy.array((z_0) * (z_0))
        c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c0 = numpy.array(poly12(z2_0, c))
        r = numpy.array((z_0) + (((z_0) * (z2_0)) * (c0)))
    else:
        if (ax) == (numpy.uint32(2119526538)):
            return numpy.array(
                (numpy.copysign(numpy.float32(0.72992426), x))
                + (numpy.copysign(numpy.float32(1.4901161e-8), x))
            )

        if (ax) == (numpy.uint32(2115007540)):
            return numpy.array(
                (numpy.copysign(numpy.float32(0.56112206), x))
                + (numpy.copysign(numpy.float32(1.4901161e-8), x))
            )

        bx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        bx = numpy.array(numpy.abs(xs))
        z_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z_0_1 = numpy.array((numpy.float64(1.0)) - (bx))
        s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        s = numpy.array(numpy.sqrt(z_0_1))
        c_0: numpy.ndarray[tuple[typing.Literal[12]], numpy.dtype[numpy.float64]]
        c_0 = numpy.array(
            [
                numpy.float64(1.4142135623730947),
                numpy.float64(0.11785113019794026),
                numpy.float64(0.026516504277464867),
                numpy.float64(0.007891817376506467),
                numpy.float64(0.0026853981502991025),
                numpy.float64(0.000988848836905083),
                numpy.float64(0.00038253952347123667),
                numpy.float64(0.00015842231966484147),
                numpy.float64(5.141249514992934e-5),
                numpy.float64(5.100236375743145e-5),
                numpy.float64(-1.66352623873716e-5),
                numpy.float64(2.1931983490736225e-5),
            ]
        )
        r = numpy.array((pi2) - ((s) * (poly12(z_0_1, c_0))))
        r = numpy.array(numpy.copysign(r, xs))

    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


asin_vectorised = numpy.vectorize(
    asin_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
