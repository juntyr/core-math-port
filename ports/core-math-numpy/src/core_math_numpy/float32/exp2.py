# Correctly-rounded 2^x function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2/exp2f.c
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
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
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

    if ((t).view(numpy.uint32)) >= (numpy.uint32(3272933376)):
        z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z = numpy.array((x).astype(numpy.float64, casting="safe"))
        y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        y = numpy.array(
            (numpy.float64(1.401298464324817e-45))
            + (((z) + (numpy.float64(149.0))) * (numpy.float64(7.006492321624085e-46)))
        )
        y = numpy.array(numpy.fmax(y, numpy.float64(3.503246160812043e-46)))
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        r = numpy.array((y).astype(numpy.float32, casting="unsafe"))
        return numpy.array(r)

    r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    r_0 = numpy.array(numpy.float32(numpy.inf))
    return numpy.array(r_0)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp2(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded 2^x function for binary32 value."""
    return exp2_vectorised(x)


def exp2_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    tb: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
    tb = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(1.0108892860517005),
            numpy.float64(1.0218971486541166),
            numpy.float64(1.0330248790212284),
            numpy.float64(1.0442737824274138),
            numpy.float64(1.0556451783605572),
            numpy.float64(1.0671404006768237),
            numpy.float64(1.0787607977571199),
            numpy.float64(1.0905077326652577),
            numpy.float64(1.102382583307841),
            numpy.float64(1.1143867425958924),
            numpy.float64(1.1265216186082418),
            numpy.float64(1.1387886347566916),
            numpy.float64(1.1511892299529827),
            numpy.float64(1.1637248587775775),
            numpy.float64(1.1763969916502812),
            numpy.float64(1.189207115002721),
            numpy.float64(1.202156731452703),
            numpy.float64(1.215247359980469),
            numpy.float64(1.22848053610687),
            numpy.float64(1.241857812073484),
            numpy.float64(1.255380757024691),
            numpy.float64(1.2690509571917332),
            numpy.float64(1.2828700160787783),
            numpy.float64(1.2968395546510096),
            numpy.float64(1.3109612115247644),
            numpy.float64(1.3252366431597413),
            numpy.float64(1.339667524053303),
            numpy.float64(1.3542555469368927),
            numpy.float64(1.3690024229745905),
            numpy.float64(1.383909881963832),
            numpy.float64(1.3989796725383112),
            numpy.float64(1.4142135623730951),
            numpy.float64(1.42961333839197),
            numpy.float64(1.4451808069770467),
            numpy.float64(1.460917794180647),
            numpy.float64(1.4768261459394993),
            numpy.float64(1.4929077282912648),
            numpy.float64(1.5091644275934228),
            numpy.float64(1.5255981507445384),
            numpy.float64(1.5422108254079407),
            numpy.float64(1.559004400237837),
            numpy.float64(1.5759808451078865),
            numpy.float64(1.593142151342267),
            numpy.float64(1.6104903319492543),
            numpy.float64(1.6280274218573478),
            numpy.float64(1.645755478153965),
            numpy.float64(1.6636765803267364),
            numpy.float64(1.681792830507429),
            numpy.float64(1.7001063537185235),
            numpy.float64(1.718619298122478),
            numpy.float64(1.7373338352737062),
            numpy.float64(1.7562521603732995),
            numpy.float64(1.7753764925265212),
            numpy.float64(1.7947090750031072),
            numpy.float64(1.8142521755003989),
            numpy.float64(1.8340080864093424),
            numpy.float64(1.8539791250833855),
            numpy.float64(1.8741676341103),
            numpy.float64(1.8945759815869656),
            numpy.float64(1.9152065613971474),
            numpy.float64(1.9360617934922943),
            numpy.float64(1.9571441241754002),
            numpy.float64(1.978456026387951),
        ]
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    if (((t).view(numpy.uint32)) & (numpy.uint32(65535))) == (numpy.uint32(0)):
        k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        k = numpy.array(
            (
                ((((t).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255)))
                - (numpy.uint32(127))
            ).view(numpy.int32)
        )
        if (((k) >= (numpy.int32(0))) and ((k) < (numpy.int32(9)))) and (
            (((t).view(numpy.uint32)) << (((numpy.int32(9)) + (k)).view(numpy.uint32)))
            == (numpy.uint32(0))
        ):
            msk: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            msk = numpy.array(
                (((t).view(numpy.uint32)).view(numpy.int32)) >> (numpy.int32(31))
            )
            m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            m = numpy.array(
                (
                    (
                        (((t).view(numpy.uint32)) & (numpy.uint32(8388607)))
                        | (numpy.uint32(8388608))
                    )
                    >> (((numpy.int32(23)) - (k)).view(numpy.uint32))
                ).view(numpy.int32)
            )
            m = numpy.array((((m) ^ (msk)) - (msk)) + (numpy.int32(127)))
            if ((m) > (numpy.int32(0))) and ((m) < (numpy.int32(255))):
                t = numpy.array(
                    (((m) << (numpy.int32(23))).view(numpy.uint32)).view(numpy.float32)
                )
                return numpy.array(t)
            else:
                if ((m) <= (numpy.int32(0))) and ((m) > (numpy.int32(-23))):
                    t = numpy.array(
                        (
                            ((numpy.int32(1)) << ((numpy.int32(22)) + (m))).view(
                                numpy.uint32
                            )
                        ).view(numpy.float32)
                    )
                    return numpy.array(t)

    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if ((ux) >= (numpy.uint32(2248146944))) or ((ux) < (numpy.uint32(1694498816))):
        if (ux) < (numpy.uint32(1694498816)):
            return numpy.array((numpy.float32(1.0)) + (x))

        if not (
            (((t).view(numpy.uint32)) >= (numpy.uint32(3271557120)))
            and (((t).view(numpy.uint32)) < (numpy.uint32(3272933376)))
        ):
            return numpy.array(as_special(x))

    offd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    offd = numpy.array(numpy.float64(105553116266496.0))
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xd = numpy.array((x).astype(numpy.float64, casting="safe"))
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((xd) - (((xd) + (offd)) - (offd)))
    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2 = numpy.array((h) * (h))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    u = numpy.array((x) + (numpy.float32(196608.0)))
    sv: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sv = numpy.array(
        (tb)[
            (((u).view(numpy.uint32)) & (numpy.uint32(63))).astype(
                numpy.uintp, casting="safe"
            )
        ]
    )
    sv = numpy.array(
        (
            ((sv).view(numpy.uint64))
            + (
                (
                    (((u).view(numpy.uint32)) >> (numpy.uint32(6))).astype(
                        numpy.uint64, casting="safe"
                    )
                )
                << (numpy.uint64(52))
            )
        ).view(numpy.float64)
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
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(
        (sv)
        * (
            (((b)[numpy.uintp(0)]) + ((h) * ((b)[numpy.uintp(1)])))
            + ((h2) * (((b)[numpy.uintp(2)]) + ((h) * ((b)[numpy.uintp(3)]))))
        )
    )
    eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    eps = numpy.array(numpy.float64(1.4438228390645236e-10))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(((r) - ((r) * (eps))).astype(numpy.float32, casting="unsafe"))
    if (ub) != (lb):
        if (ux) <= (numpy.uint32(2045203054)):
            if ((t).view(numpy.uint32)) == (numpy.uint32(994221367)):
                return numpy.array(numpy.float32(1.0020605))

            if ((t).view(numpy.uint32)) == (numpy.uint32(3170085175)):
                return numpy.array(numpy.float32(0.9795943))

            if ((t).view(numpy.uint32)) == (numpy.uint32(3100889126)):
                return numpy.array(numpy.float32(0.99992996))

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
        r = numpy.array(
            (sv)
            + (
                ((sv) * (h))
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
        ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


exp2_vectorised = numpy.vectorize(
    exp2_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
