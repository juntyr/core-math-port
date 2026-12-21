# Correctly-rounded arc-cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/50864ddfb13a26e08ae7a963671e7420023023b2/src/binary32/acos/acosf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def as_special(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    pih: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    pih = numpy.array(numpy.float32(3.1415927))
    pil: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    pil = numpy.array(numpy.float32(-5.9604645e-8))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    if ((t).view(numpy.uint32)) == (numpy.uint32(1065353216)):
        return numpy.array(numpy.float32(0.0))

    if ((t).view(numpy.uint32)) == (numpy.uint32(3212836864)):
        return numpy.array((pih) + (pil))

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
def acos(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded arc-cosine function for binary32 value."""
    return acos_vectorised(x)


def acos_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    pi2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pi2 = numpy.array(numpy.float64(1.5707963267948966))
    o: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
    o = numpy.array([numpy.float64(0.0), numpy.float64(3.141592653589793)])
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
    if (ax) >= (numpy.uint32(2130706432)):
        return numpy.array(as_special(x))

    if (ax) < (numpy.uint32(2126684636)):
        b: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
        b = numpy.array(
            [
                numpy.float64(0.9999999997220561),
                numpy.float64(0.1666675305523315),
                numpy.float64(0.07491953938381704),
                numpy.float64(0.047534405138862854),
                numpy.float64(-0.024905344107261872),
                numpy.float64(0.6698889818036169),
                numpy.float64(-5.003757071019054),
                numpy.float64(27.02642690834356),
                numpy.float64(-103.66551324982036),
                numpy.float64(288.04495822181497),
                numpy.float64(-580.9121849063603),
                numpy.float64(842.6925540871983),
                numpy.float64(-857.2868238883075),
                numpy.float64(581.0567760763246),
                numpy.float64(-235.92908248702702),
                numpy.float64(43.51567221246845),
            ]
        )
        if (ax) < (numpy.uint32(1073741824)):
            pi2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            pi2h = numpy.array(numpy.float32(1.5707964))
            pi2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            pi2l = numpy.array(numpy.float32(-4.371139e-8))
            return numpy.array((pi2h) + (pi2l))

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
        ub = numpy.array(
            ((numpy.float64(1.5707963270725467)) - (r)).astype(
                numpy.float32, casting="unsafe"
            )
        )
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        lb = numpy.array(
            ((numpy.float64(1.5707963265172467)) - (r)).astype(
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
        if ((t).view(numpy.uint32)) == (numpy.uint32(847807907)):
            return numpy.array(numpy.float32(1.5707964))

        if ((t).view(numpy.uint32)) == (numpy.uint32(964846114)):
            return numpy.array(numpy.float32(1.5705477))

        x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2 = numpy.array((xs) * (xs))
        r = numpy.array(((pi2) - (xs)) - (((xs) * (x2)) * (poly12(x2, c))))
    else:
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
        bx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        bx = numpy.array(numpy.abs(xs))
        z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z_0 = numpy.array((numpy.float64(1.0)) - (bx))
        s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        s = numpy.array(numpy.copysign(numpy.sqrt(z_0), xs))
        r = numpy.array(
            (
                (o)[
                    (((t).view(numpy.uint32)) >> (numpy.uint32(31))).astype(
                        numpy.uintp, casting="safe"
                    )
                ]
            )
            + ((s) * (poly12(z_0, c_0)))
        )

    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


acos_vectorised = numpy.vectorize(
    acos_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
