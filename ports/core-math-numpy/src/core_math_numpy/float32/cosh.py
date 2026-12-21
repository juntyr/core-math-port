# Correctly-rounded hyperbolic cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/cosh/coshf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cosh(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded hyperbolic cosine function for binary32 value."""
    return cosh_vectorised(x)


def cosh_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    c: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.021660849391257477),
            numpy.float64(0.0002345984913513542),
            numpy.float64(1.6938658699950235e-6),
        ]
    )
    ch: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    ch = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.02166084939249829),
            numpy.float64(0.0002345961982022468),
            numpy.float64(1.6938509724129055e-6),
            numpy.float64(9.172562701702629e-9),
            numpy.float64(3.973729405780548e-11),
            numpy.float64(1.4345723178374038e-13),
        ]
    )
    tb: numpy.ndarray[tuple[typing.Literal[32]], numpy.dtype[numpy.uint64]]
    tb = numpy.array(
        [
            numpy.uint64(4602678819172646912),
            numpy.uint64(4602777435163166068),
            numpy.uint64(4602878210562689295),
            numpy.uint64(4602981192656116561),
            numpy.uint64(4603086429763752315),
            numpy.uint64(4603193971263977898),
            numpy.uint64(4603303867616420408),
            numpy.uint64(4603416170385628897),
            numpy.uint64(4603530932265269013),
            numpy.uint64(4603648207102847435),
            numpy.uint64(4603768049924977698),
            numpy.uint64(4603890516963199277),
            numpy.uint64(4604015665680362023),
            numpy.uint64(4604143554797588354),
            numpy.uint64(4604274244321825833),
            numpy.uint64(4604407795574003077),
            numpy.uint64(4604544271217802189),
            numpy.uint64(4604683735289061236),
            numpy.uint64(4604826253225820551),
            numpy.uint64(4604971891899026963),
            numpy.uint64(4605120719643910363),
            numpy.uint64(4605272806292047333),
            numpy.uint64(4605428223204126864),
            numpy.uint64(4605587043303433565),
            numpy.uint64(4605749341110064045),
            numpy.uint64(4605915192775892551),
            numpy.uint64(4606084676120302236),
            numpy.uint64(4606257870666698857),
            numpy.uint64(4606434857679824007),
            numpy.uint64(4606615720203885407),
            numpy.uint64(4606800543101522138),
            numpy.uint64(4606989413093623104),
        ]
    )
    iln2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln2 = numpy.array(numpy.float64(46.16624130844683))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) > (numpy.uint32(2238032376)):
        if (ax) >= (numpy.uint32(4278190080)):
            return numpy.array((x) * (x))

        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        r = numpy.array(numpy.float32(numpy.inf))
        return numpy.array(r)

    if (ax) < (numpy.uint32(2080374784)):
        if (ax) < (numpy.uint32(1946157056)):
            if (ax) < (numpy.uint32(1711276032)):
                return numpy.array(
                    utils.mul_add_float32(
                        numpy.array(numpy.abs(x)),
                        numpy.array(numpy.float32(2.9802322e-8)),
                        numpy.array(numpy.float32(1.0)),
                    )
                )

            return numpy.array(
                (((numpy.float32(0.5)) * (x)) * (x)) + (numpy.float32(1.0))
            )

        cp: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
        cp = numpy.array(
            [
                numpy.float64(0.4999999999999984),
                numpy.float64(0.04166666666748819),
                numpy.float64(0.0013888887416776143),
                numpy.float64(2.4812354013894482e-5),
            ]
        )
        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2 = numpy.array((z) * (z))
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z4 = numpy.array((z2) * (z2))
        return numpy.array(
            (
                (numpy.float64(1.0))
                + (
                    (z2)
                    * (
                        (((cp)[numpy.uintp(0)]) + ((z2) * ((cp)[numpy.uintp(1)])))
                        + (
                            (z4)
                            * (((cp)[numpy.uintp(2)]) + ((z2) * ((cp)[numpy.uintp(3)])))
                        )
                    )
                )
            ).astype(numpy.float32, casting="unsafe")
        )

    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a = numpy.array((iln2) * (z))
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
    ja: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ja = numpy.array((ia) + (numpy.float64(6755399441055744.0)))
    jp: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    jp = numpy.array(((ja).view(numpy.uint64)).view(numpy.int64))
    jm: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    jm = numpy.array(-(jp))
    sp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sp = numpy.array(
        (
            ((tb)[((jp) & (numpy.int64(31))).astype(numpy.uintp, casting="unsafe")])
            + ((((jp) >> (numpy.int64(5))).view(numpy.uint64)) << (numpy.uint64(52)))
        ).view(numpy.float64)
    )
    sm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sm = numpy.array(
        (
            ((tb)[((jm) & (numpy.int64(31))).astype(numpy.uintp, casting="unsafe")])
            + ((((jm) >> (numpy.int64(5))).view(numpy.uint64)) << (numpy.uint64(52)))
        ).view(numpy.float64)
    )
    te: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    te = numpy.array(((c)[numpy.uintp(0)]) + ((h2) * ((c)[numpy.uintp(2)])))
    to: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    to = numpy.array(((c)[numpy.uintp(1)]) + ((h2) * ((c)[numpy.uintp(3)])))
    rp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rp = numpy.array((sp) * ((te) + ((h) * (to))))
    rm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rm = numpy.array((sm) * ((te) - ((h) * (to))))
    r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r_0 = numpy.array((rp) + (rm))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r_0).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(
        ((r_0) - ((numpy.float64(1.45e-10)) * (r_0))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) != (lb):
        iln2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        iln2h = numpy.array(numpy.float64(46.16624128818512))
        iln2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        iln2l = numpy.array(numpy.float64(2.026170940661134e-8))
        h = numpy.array((((iln2h) * (z)) - (ia)) + ((iln2l) * (z)))
        h2 = numpy.array((h) * (h))
        te = numpy.array(
            (((ch)[numpy.uintp(0)]) + ((h2) * ((ch)[numpy.uintp(2)])))
            + (
                ((h2) * (h2))
                * (((ch)[numpy.uintp(4)]) + ((h2) * ((ch)[numpy.uintp(6)])))
            )
        )
        to = numpy.array(
            ((ch)[numpy.uintp(1)])
            + ((h2) * (((ch)[numpy.uintp(3)]) + ((h2) * ((ch)[numpy.uintp(5)]))))
        )
        r_0 = numpy.array(
            ((sp) * ((te) + ((h) * (to)))) + ((sm) * ((te) - ((h) * (to))))
        )
        ub = numpy.array((r_0).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


cosh_vectorised = numpy.vectorize(
    cosh_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
