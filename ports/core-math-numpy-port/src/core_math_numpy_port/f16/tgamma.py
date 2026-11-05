# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/tgamma/tgammaf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_tgammaf16(
    xf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_tgammaf16_vectorised(xf16)


def cr_tgammaf16_scalar(
    xf16: utils.Scalar[numpy.float16],
) -> utils.Scalar[numpy.float16]:
    xf16 = numpy.array(xf16, copy=True)
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    t = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) >= (numpy.uint32(4278190080)):
        if (ax) == (numpy.uint32(4278190080)):
            if (((t).view(numpy.uint32)) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(((x) / (x)).astype(numpy.float16, casting="unsafe"))

            return numpy.array((x).astype(numpy.float16, casting="unsafe"))

        return numpy.array(((x) + (x)).astype(numpy.float16, casting="unsafe"))

    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    if (ax) <= (numpy.uint32(1862270976)):
        d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        d = numpy.array(
            (
                (
                    (numpy.float64(0.9890559953279725))
                    - ((numpy.float64(0.9074790760808863)) * (z))
                )
                * (z)
            )
            - (numpy.float64(0.5772156649015329))
        )
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        f = numpy.array(((numpy.float64(1)) / (z)) + (d))
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
            numpy.float16(0)
        )
        r = numpy.array((f).astype(numpy.float16, casting="unsafe"))
        return numpy.array(r)

    fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    fx = numpy.array(numpy.floor(x))
    if (x) >= (numpy.float32(9.2265625)):
        return numpy.array(numpy.float16(numpy.inf))

    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    k = numpy.array((fx).astype(numpy.int32, casting="unsafe"))
    if (fx) == (x):
        if (x) == (numpy.float32(0)):
            return numpy.array(
                ((numpy.float32(1)) / (x)).astype(numpy.float16, casting="unsafe")
            )

        if (x) < (numpy.float32(0)):
            return numpy.array(
                ((numpy.float32(0)) / (numpy.float32(0))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        t0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        t0 = numpy.array(numpy.float64(1))
        x0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        x0 = numpy.array(numpy.float64(1))
        if True:  # scope
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
                numpy.int32(0)
            )
            i = numpy.array(numpy.int32(1))
            while (i) < (k):
                t0 = numpy.array((t0) * (x0))
                i = numpy.array((i) + (numpy.int32(1)))
                x0 = numpy.array((x0) + (numpy.float64(1)))

        return numpy.array((t0).astype(numpy.float16, casting="unsafe"))

    if (x) < (numpy.float32(-16)):
        sgn: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
        sgn = numpy.array(
            [
                numpy.float32(0.000000000000000000000000000000000000005877472),
                numpy.float32(-0.000000000000000000000000000000000000005877472),
            ]
        )
        return numpy.array(
            (
                (numpy.float32(0.000000000000000000000000000000000000005877472))
                * (
                    (sgn)[
                        ((k) & (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")
                    ]
                )
            ).astype(numpy.float16, casting="unsafe")
        )

    c: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(1.7877108988969403),
            numpy.float64(1.5591939012079508),
            numpy.float64(1.0510493266811867),
            numpy.float64(0.47065801829337245),
            numpy.float64(0.18881863831977497),
            numpy.float64(0.058831548411746724),
            numpy.float64(0.017825943652294146),
            numpy.float64(0.004228758148929772),
            numpy.float64(0.001097917853717287),
            numpy.float64(0.00019456568933897892),
            numpy.float64(0.00005197131759674315),
            numpy.float64(0.000004914144140610218),
            numpy.float64(0.000002437173471710669),
            numpy.float64(-0.00000014461519623063317),
            numpy.float64(0.00000018260131876052383),
            numpy.float64(-0.00000004919948895618967),
        ]
    )
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    m = numpy.array((z) - (numpy.float64(2.875)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    i = numpy.array(numpy.rint(m))
    step: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    step = numpy.array(numpy.copysign(numpy.float64(1), i))
    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    d = numpy.array((m) - (i))
    d2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    d2 = numpy.array((d) * (d))
    d4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    d4 = numpy.array((d2) * (d2))
    d8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    d8 = numpy.array((d4) * (d4))
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    f = numpy.array(
        (
            (
                (((c)[numpy.uintp(0)]) + ((d) * ((c)[numpy.uintp(1)])))
                + ((d2) * (((c)[numpy.uintp(2)]) + ((d) * ((c)[numpy.uintp(3)]))))
            )
            + (
                (d4)
                * (
                    (((c)[numpy.uintp(4)]) + ((d) * ((c)[numpy.uintp(5)])))
                    + ((d2) * (((c)[numpy.uintp(6)]) + ((d) * ((c)[numpy.uintp(7)]))))
                )
            )
        )
        + (
            (d8)
            * (
                (
                    (((c)[numpy.uintp(8)]) + ((d) * ((c)[numpy.uintp(9)])))
                    + ((d2) * (((c)[numpy.uintp(10)]) + ((d) * ((c)[numpy.uintp(11)]))))
                )
                + (
                    (d4)
                    * (
                        (((c)[numpy.uintp(12)]) + ((d) * ((c)[numpy.uintp(13)])))
                        + (
                            (d2)
                            * (((c)[numpy.uintp(14)]) + ((d) * ((c)[numpy.uintp(15)])))
                        )
                    )
                )
            )
        )
    )
    jm: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    jm = numpy.array((numpy.abs(i)).astype(numpy.int32, casting="unsafe"))
    w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    w = numpy.array(numpy.float64(1))
    if (jm) != (numpy.int32(0)):
        z = numpy.array((z) - ((numpy.float64(0.5)) + ((step) * (numpy.float64(0.5)))))
        w = numpy.array(z)
        if True:  # scope
            j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
                numpy.int32(0)
            )
            j = numpy.array((jm) - (numpy.int32(1)))
            while (j) != (numpy.int32(0)):
                if True:  # scope
                    z = numpy.array((z) - (step))
                    w = numpy.array((w) * (z))

                j = numpy.array((j) - (numpy.int32(1)))

    if (i) <= (numpy.float64(-0.5)):
        w = numpy.array((numpy.float64(1)) / (w))

    f = numpy.array((f) * (w))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0)
    )
    r = numpy.array((f).astype(numpy.float16, casting="unsafe"))
    return numpy.array(r)


cr_tgammaf16_vectorised = numpy.vectorize(
    cr_tgammaf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
