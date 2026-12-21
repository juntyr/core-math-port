# Correctly-rounded 10^x function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/exp10/exp10f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp10(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded 10^x function for binary32 value."""
    return exp10_vectorised(x)


def exp10_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    c: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(0.6931471805599453),
            numpy.float64(0.24022650695910072),
            numpy.float64(0.05550410866402609),
            numpy.float64(0.009618129107500536),
            numpy.float64(0.001333362331326638),
            numpy.float64(0.00015403602972146417),
        ]
    )
    b: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    b = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.021660849391257477),
            numpy.float64(0.0002345984913513542),
            numpy.float64(1.6938658699950235e-6),
        ]
    )
    tb: numpy.ndarray[tuple[typing.Literal[32]], numpy.dtype[numpy.uint64]]
    tb = numpy.array(
        [
            numpy.uint64(4607182418800017408),
            numpy.uint64(4607281034790536564),
            numpy.uint64(4607381810190059791),
            numpy.uint64(4607484792283487057),
            numpy.uint64(4607590029391122811),
            numpy.uint64(4607697570891348394),
            numpy.uint64(4607807467243790904),
            numpy.uint64(4607919770012999393),
            numpy.uint64(4608034531892639509),
            numpy.uint64(4608151806730217931),
            numpy.uint64(4608271649552348194),
            numpy.uint64(4608394116590569773),
            numpy.uint64(4608519265307732519),
            numpy.uint64(4608647154424958850),
            numpy.uint64(4608777843949196329),
            numpy.uint64(4608911395201373573),
            numpy.uint64(4609047870845172685),
            numpy.uint64(4609187334916431732),
            numpy.uint64(4609329852853191047),
            numpy.uint64(4609475491526397459),
            numpy.uint64(4609624319271280859),
            numpy.uint64(4609776405919417829),
            numpy.uint64(4609931822831497360),
            numpy.uint64(4610090642930804061),
            numpy.uint64(4610252940737434541),
            numpy.uint64(4610418792403263047),
            numpy.uint64(4610588275747672732),
            numpy.uint64(4610761470294069353),
            numpy.uint64(4610938457307194503),
            numpy.uint64(4611119319831255903),
            numpy.uint64(4611304142728892634),
            numpy.uint64(4611493012720993600),
        ]
    )
    ex: numpy.ndarray[tuple[typing.Literal[10]], numpy.dtype[numpy.float32]]
    ex = numpy.array(
        [
            numpy.float32(10.0),
            numpy.float32(100.0),
            numpy.float32(1000.0),
            numpy.float32(10000.0),
            numpy.float32(100000.0),
            numpy.float32(1000000.0),
            numpy.float32(10000000.0),
            numpy.float32(100000000.0),
            numpy.float32(1000000000.0),
            numpy.float32(10000000000.0),
        ]
    )
    iln102: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln102 = numpy.array(numpy.float64(106.30169903639559))
    iln102h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln102h = numpy.array(numpy.float64(3.3219280913472176))
    iln102l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln102l = numpy.array(numpy.float64(3.5401447880558664e-9))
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
    ux = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if ((ux) > (numpy.uint32(2218017076))) or ((ux) < (numpy.uint32(1924002246))):
        if (ux) < (numpy.uint32(1924002246)):
            return numpy.array(
                (
                    (numpy.float64(1.0))
                    + (
                        (z)
                        * (
                            (numpy.float64(2.302585092994046))
                            + (
                                (z)
                                * (
                                    (numpy.float64(2.650949055239199))
                                    + ((z) * (numpy.float64(2.034678592293476)))
                                )
                            )
                        )
                    )
                ).astype(numpy.float32, casting="unsafe")
            )

        if (ux) >= (numpy.uint32(4278190080)):
            if (ux) > (numpy.uint32(4278190080)):
                return numpy.array((x) + (x))

            ir: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
            ir = numpy.array([numpy.float32(numpy.inf), numpy.float32(0.0)])
            return numpy.array(
                (ir)[
                    (((t).view(numpy.uint32)) >> (numpy.uint32(31))).astype(
                        numpy.uintp, casting="safe"
                    )
                ]
            )

        if ((t).view(numpy.uint32)) > (numpy.uint32(3258149364)):
            y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            y = numpy.array(
                (numpy.float64(1.401298464324817e-45))
                + (
                    ((z) + (numpy.float64(44.8534693539332)))
                    * (numpy.float64(2.3275063689815626e-45))
                )
            )
            y = numpy.array(numpy.fmax(y, numpy.float64(3.503246160812043e-46)))
            r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            r = numpy.array((y).astype(numpy.float32, casting="unsafe"))
            return numpy.array(r)

        if ((t).view(numpy.uint32)) < (numpy.uint32(2147483648)):
            r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            r_0 = numpy.array(numpy.float32(numpy.inf))
            return numpy.array(r_0)

    if (((t).view(numpy.uint32)) << (numpy.uint32(12))) == (numpy.uint32(0)):
        k: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
            (), dtype=numpy.uint32
        )
        k = numpy.array(
            (((t).view(numpy.uint32)) >> (numpy.uint32(20))) - (numpy.uint32(1016))
        )
        if (k) <= (numpy.uint32(26)):
            bt: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
                (), dtype=numpy.uint32
            )
            bt = numpy.array((numpy.uint32(1)) << (k))
            msk: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
                (), dtype=numpy.uint32
            )
            msk = numpy.array(numpy.uint32(123015425))
            if ((bt) & (msk)) != (numpy.uint32(0)):
                return numpy.array(
                    (ex)[
                        (
                            (
                                numpy.bitwise_count(
                                    (msk) & ((bt) - (numpy.uint32(1)))
                                ).astype(numpy.uint32, casting="safe")
                            ).view(numpy.int32)
                        ).astype(numpy.uintp, casting="unsafe")
                    ]
                )

    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a = numpy.array((iln102) * (z))
    ia: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ia = numpy.array(numpy.rint(a))
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((a) - (ia))
    ja: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    ja = numpy.array((ia).astype(numpy.int64, casting="unsafe"))
    sv: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sv = numpy.array(
        (
            ((tb)[((ja) & (numpy.int64(31))).astype(numpy.uintp, casting="unsafe")])
            + ((((ja) >> (numpy.int64(5))).view(numpy.uint64)) << (numpy.uint64(52)))
        ).view(numpy.float64)
    )
    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2 = numpy.array((h) * (h))
    r_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r_0_1 = numpy.array(
        (
            (((b)[numpy.uintp(0)]) + ((h) * ((b)[numpy.uintp(1)])))
            + ((h2) * (((b)[numpy.uintp(2)]) + ((h) * ((b)[numpy.uintp(3)]))))
        )
        * (sv)
    )
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r_0_1).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(
        ((r_0_1) - ((r_0_1) * (numpy.float64(1.45e-10)))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) != (lb):
        h = numpy.array(
            (((iln102h) * (z)) - ((ia) * (numpy.float64(0.03125)))) + ((iln102l) * (z))
        )
        s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        s = numpy.array(sv)
        h2 = numpy.array((h) * (h))
        w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        w = numpy.array((s) * (h))
        r_0_1 = numpy.array(
            (s)
            + (
                (w)
                * (
                    (((c)[numpy.uintp(0)]) + ((h) * ((c)[numpy.uintp(1)])))
                    + (
                        (h2)
                        * (
                            (((c)[numpy.uintp(2)]) + ((h) * ((c)[numpy.uintp(3)])))
                            + (
                                (h2)
                                * (
                                    ((c)[numpy.uintp(4)])
                                    + ((h) * ((c)[numpy.uintp(5)]))
                                )
                            )
                        )
                    )
                )
            )
        )
        ub = numpy.array((r_0_1).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


exp10_vectorised = numpy.vectorize(
    exp10_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
