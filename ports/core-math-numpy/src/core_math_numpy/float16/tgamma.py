# Correctly-rounded true gamma function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary16/tgamma/tgammaf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def tgamma(
    xf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded true gamma function for binary16 value."""
    return tgamma_vectorised(xf16)


def tgamma_scalar(xf16: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    xf16 = numpy.array(xf16, copy=True)
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) >= (numpy.uint32(4278190080)):
        if (ax) == (numpy.uint32(4278190080)):
            if (((t).view(numpy.uint32)) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(((x) / (x)).astype(numpy.float16, casting="unsafe"))

            return numpy.array((x).astype(numpy.float16, casting="unsafe"))

        return numpy.array(((x) + (x)).astype(numpy.float16, casting="unsafe"))

    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    if (ax) <= (numpy.uint32(1862270976)):
        d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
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
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(((numpy.float64(1.0)) / (z)) + (d))
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
            (), dtype=numpy.float16
        )
        r = numpy.array((f).astype(numpy.float16, casting="unsafe"))
        return numpy.array(r)

    fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    fx = numpy.array(numpy.floor(x))
    if (x) >= (numpy.float32(9.2265625)):
        return numpy.array(numpy.float16(numpy.inf))

    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    k = numpy.array((fx).astype(numpy.int32, casting="unsafe"))
    if (fx) == (x):
        if (x) == (numpy.float32(0.0)):
            return numpy.array(
                ((numpy.float32(1.0)) / (x)).astype(numpy.float16, casting="unsafe")
            )

        if (x) < (numpy.float32(0.0)):
            return numpy.array(numpy.uint16(32256).view(numpy.float16))

        t0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t0 = numpy.array(numpy.float64(1.0))
        x0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x0 = numpy.array(numpy.float64(1.0))
        if True:  # scope
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            i = numpy.array(numpy.int32(1))
            while True:
                if (i) >= (k):
                    break

                t0 = numpy.array((t0) * (x0))
                i = numpy.array((i) + (numpy.int32(1)))
                x0 = numpy.array((x0) + (numpy.float64(1.0)))

        return numpy.array((t0).astype(numpy.float16, casting="unsafe"))

    if (x) < (numpy.float32(-16.0)):
        sgn: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
        sgn = numpy.array([numpy.float32(5.877472e-39), numpy.float32(-5.877472e-39)])
        return numpy.array(
            (
                (numpy.float32(5.877472e-39))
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
            numpy.float64(5.197131759674315e-5),
            numpy.float64(4.914144140610218e-6),
            numpy.float64(2.437173471710669e-6),
            numpy.float64(-1.4461519623063317e-7),
            numpy.float64(1.8260131876052383e-7),
            numpy.float64(-4.919948895618967e-8),
        ]
    )
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    m = numpy.array((z) - (numpy.float64(2.875)))
    i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    i_0 = numpy.array(numpy.rint(m))
    step: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    step = numpy.array(numpy.copysign(numpy.float64(1.0), i_0))
    d_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d_0 = numpy.array((m) - (i_0))
    d2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d2 = numpy.array((d_0) * (d_0))
    d4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d4 = numpy.array((d2) * (d2))
    d8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d8 = numpy.array((d4) * (d4))
    f_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f_0 = numpy.array(
        (
            (
                (((c)[numpy.uintp(0)]) + ((d_0) * ((c)[numpy.uintp(1)])))
                + ((d2) * (((c)[numpy.uintp(2)]) + ((d_0) * ((c)[numpy.uintp(3)]))))
            )
            + (
                (d4)
                * (
                    (((c)[numpy.uintp(4)]) + ((d_0) * ((c)[numpy.uintp(5)])))
                    + ((d2) * (((c)[numpy.uintp(6)]) + ((d_0) * ((c)[numpy.uintp(7)]))))
                )
            )
        )
        + (
            (d8)
            * (
                (
                    (((c)[numpy.uintp(8)]) + ((d_0) * ((c)[numpy.uintp(9)])))
                    + (
                        (d2)
                        * (((c)[numpy.uintp(10)]) + ((d_0) * ((c)[numpy.uintp(11)])))
                    )
                )
                + (
                    (d4)
                    * (
                        (((c)[numpy.uintp(12)]) + ((d_0) * ((c)[numpy.uintp(13)])))
                        + (
                            (d2)
                            * (
                                ((c)[numpy.uintp(14)])
                                + ((d_0) * ((c)[numpy.uintp(15)]))
                            )
                        )
                    )
                )
            )
        )
    )
    jm: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    jm = numpy.array((numpy.abs(i_0)).astype(numpy.int32, casting="unsafe"))
    w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    w = numpy.array(numpy.float64(1.0))
    if (jm) != (numpy.int32(0)):
        z = numpy.array((z) - ((numpy.float64(0.5)) + ((step) * (numpy.float64(0.5)))))
        w = numpy.array(z)
        if True:  # scope
            j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            j = numpy.array((jm) - (numpy.int32(1)))
            while True:
                if (j) == (numpy.int32(0)):
                    break

                if True:  # scope
                    z = numpy.array((z) - (step))
                    w = numpy.array((w) * (z))

                j = numpy.array((j) - (numpy.int32(1)))

    if (i_0) <= (numpy.float64(-0.5)):
        w = numpy.array((numpy.float64(1.0)) / (w))

    f_0 = numpy.array((f_0) * (w))
    r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    r_0 = numpy.array((f_0).astype(numpy.float16, casting="unsafe"))
    return numpy.array(r_0)


tgamma_vectorised = numpy.vectorize(
    tgamma_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
