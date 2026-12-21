# Correctly-rounded natural exponential function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp/expf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded natural exponential function for binary32 value."""
    return exp_vectorised(x)


def exp_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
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
            numpy.float64(0.6931471805202393),
            numpy.float64(0.2402288551437867),
            numpy.float64(0.05550459682799693),
        ]
    )
    tb: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.uint64]]
    tb = numpy.array(
        [
            numpy.uint64(4607182418800017408),
            numpy.uint64(4607231459784622177),
            numpy.uint64(4607281034790536564),
            numpy.uint64(4607331149632871368),
            numpy.uint64(4607381810190059791),
            numpy.uint64(4607433022404546978),
            numpy.uint64(4607484792283487057),
            numpy.uint64(4607537125899447776),
            numpy.uint64(4607590029391122811),
            numpy.uint64(4607643508964051829),
            numpy.uint64(4607697570891348394),
            numpy.uint64(4607752221514435798),
            numpy.uint64(4607807467243790904),
            numpy.uint64(4607863314559696093),
            numpy.uint64(4607919770012999393),
            numpy.uint64(4607976840225882891),
            numpy.uint64(4608034531892639509),
            numpy.uint64(4608092851780458239),
            numpy.uint64(4608151806730217931),
            numpy.uint64(4608211403657289719),
            numpy.uint64(4608271649552348194),
            numpy.uint64(4608332551482191402),
            numpy.uint64(4608394116590569773),
            numpy.uint64(4608456352099024080),
            numpy.uint64(4608519265307732519),
            numpy.uint64(4608582863596367015),
            numpy.uint64(4608647154424958850),
            numpy.uint64(4608712145334773722),
            numpy.uint64(4608777843949196329),
            numpy.uint64(4608844257974624584),
            numpy.uint64(4608911395201373573),
            numpy.uint64(4608979263504589349),
            numpy.uint64(4609047870845172685),
            numpy.uint64(4609117225270712879),
            numpy.uint64(4609187334916431732),
            numpy.uint64(4609258208006137801),
            numpy.uint64(4609329852853191047),
            numpy.uint64(4609402277861477986),
            numpy.uint64(4609475491526397459),
            numpy.uint64(4609549502435857133),
            numpy.uint64(4609624319271280859),
            numpy.uint64(4609699950808626998),
            numpy.uint64(4609776405919417829),
            numpy.uint64(4609853693571780176),
            numpy.uint64(4609931822831497360),
            numpy.uint64(4610010802863072613),
            numpy.uint64(4610090642930804061),
            numpy.uint64(4610171352399871423),
            numpy.uint64(4610252940737434541),
            numpy.uint64(4610335417513743867),
            numpy.uint64(4610418792403263047),
            numpy.uint64(4610503075185803730),
            numpy.uint64(4610588275747672732),
            numpy.uint64(4610674404082831691),
            numpy.uint64(4610761470294069353),
            numpy.uint64(4610849484594186620),
            numpy.uint64(4610938457307194503),
            numpy.uint64(4611028398869525125),
            numpy.uint64(4611119319831255903),
            numpy.uint64(4611211230857347062),
            numpy.uint64(4611304142728892634),
            numpy.uint64(4611398066344385063),
            numpy.uint64(4611493012720993600),
            numpy.uint64(4611588992995856600),
        ]
    )
    iln2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln2 = numpy.array(numpy.float64(1.4426950408889634))
    big: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    big = numpy.array(numpy.float64(105553116266496.0))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a = numpy.array((iln2) * (z))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    u = numpy.array((a) + (big))
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if ((ux) > (numpy.uint32(2237850670))) or ((ux) < (numpy.uint32(1871937854))):
        if (ux) < (numpy.uint32(1871937854)):
            return numpy.array(
                (
                    (numpy.float64(1.0))
                    + ((z) * ((numpy.float64(1.0)) + ((z) * (numpy.float64(0.5)))))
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

        if ((t).view(numpy.uint32)) > (numpy.uint32(3268316864)):
            y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            y = numpy.array(
                (numpy.float64(1.401298464324817e-45))
                + (
                    ((z) + (numpy.float64(103.27892990343184)))
                    * (numpy.float64(1.0108231726433641e-45))
                )
            )
            y = numpy.array(numpy.fmax(y, numpy.float64(3.503246160812043e-46)))
            r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            r = numpy.array((y).astype(numpy.float32, casting="unsafe"))
            return numpy.array(r)

        if ((((t).view(numpy.uint32)) >> (numpy.uint32(31))) == (numpy.uint32(0))) and (
            ((t).view(numpy.uint32)) > (numpy.uint32(1118925335))
        ):
            r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            r_0 = numpy.array(numpy.float32(numpy.inf))
            return numpy.array(r_0)

    ia: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ia = numpy.array((big) - (u))
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((a) + (ia))
    sv: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sv = numpy.array(
        (
            (
                (tb)[
                    (((u).view(numpy.uint64)) & (numpy.uint64(63))).astype(
                        numpy.uintp, casting="unsafe"
                    )
                ]
            )
            + ((((u).view(numpy.uint64)) >> (numpy.uint64(6))) << (numpy.uint64(52)))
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
        iln2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        iln2h = numpy.array(numpy.float64(1.442695040255785))
        iln2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        iln2l = numpy.array(numpy.float64(6.331784189566044e-10))
        h = numpy.array((((iln2h) * (z)) + (ia)) + ((iln2l) * (z)))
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


exp_vectorised = numpy.vectorize(
    exp_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
