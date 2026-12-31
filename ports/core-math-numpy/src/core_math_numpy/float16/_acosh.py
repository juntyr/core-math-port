# Correctly-rounded hyperbolic arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acosh/acoshf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acosh"]

import typing

import numpy

from .. import _utils

P: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[6]], numpy.dtype[numpy.float32]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float32(1.5686651),
                numpy.float32(-0.20406784),
                numpy.float32(0.06586293),
                numpy.float32(-0.019848116),
                numpy.float32(0.0039678975),
                numpy.float32(-0.0003663957),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(1.5574642),
                numpy.float32(-0.17789198),
                numpy.float32(0.040755153),
                numpy.float32(-0.007475457),
                numpy.float32(0.0008365489),
                numpy.float32(-4.1387022e-5),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(1.520742),
                numpy.float32(-0.13373023),
                numpy.float32(0.018929964),
                numpy.float32(-0.0019345833),
                numpy.float32(0.000115111645),
                numpy.float32(-2.9588675e-6),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(1.443163),
                numpy.float32(-0.0860724),
                numpy.float32(0.006894034),
                numpy.float32(-0.00037417497),
                numpy.float32(1.1520231e-5),
                numpy.float32(-1.5130117e-7),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(1.323024),
                numpy.float32(-0.04863008),
                numpy.float32(0.002097279),
                numpy.float32(-5.8952905e-5),
                numpy.float32(9.258334e-7),
                numpy.float32(-6.157236e-9),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(2.2129352),
                numpy.float32(0.11073285),
                numpy.float32(-0.002420697),
                numpy.float32(3.4845594e-5),
                numpy.float32(-2.787925e-7),
                numpy.float32(9.407374e-10),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(2.9083622),
                numpy.float32(0.055276874),
                numpy.float32(-0.0006036198),
                numpy.float32(4.341555e-6),
                numpy.float32(-1.735847e-8),
                numpy.float32(2.927299e-11),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(3.6022618),
                numpy.float32(0.027622402),
                numpy.float32(-0.0001507548),
                numpy.float32(5.419646e-7),
                numpy.float32(-1.0831095e-9),
                numpy.float32(9.130078e-13),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(4.295682),
                numpy.float32(0.013807999),
                numpy.float32(-3.767286e-5),
                numpy.float32(6.770567e-8),
                numpy.float32(-6.7643925e-11),
                numpy.float32(2.8506104e-14),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(4.9890437),
                numpy.float32(0.0069025666),
                numpy.float32(-9.414391e-6),
                numpy.float32(8.458124e-9),
                numpy.float32(-4.224395e-12),
                numpy.float32(8.899422e-16),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(5.68227),
                numpy.float32(0.0034510333),
                numpy.float32(-2.3532639e-6),
                numpy.float32(1.0570521e-9),
                numpy.float32(-2.6395745e-13),
                numpy.float32(2.7802083e-17),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(6.3755193),
                numpy.float32(0.0017253407),
                numpy.float32(-5.881976e-7),
                numpy.float32(1.3209145e-10),
                numpy.float32(-1.6490656e-14),
                numpy.float32(8.683833e-19),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(7.0687494),
                numpy.float32(0.0008625986),
                numpy.float32(-1.4702493e-7),
                numpy.float32(1.6507322e-11),
                numpy.float32(-1.030326e-15),
                numpy.float32(2.712589e-20),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(7.762014),
                numpy.float32(0.00043124807),
                numpy.float32(-3.6747412e-8),
                numpy.float32(2.0626662e-12),
                numpy.float32(-6.4364015e-17),
                numpy.float32(8.471657e-22),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(8.455221),
                numpy.float32(0.00021561106),
                numpy.float32(-9.185749e-9),
                numpy.float32(2.5778706e-13),
                numpy.float32(-4.0217985e-18),
                numpy.float32(2.6466192e-23),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(9.148413),
                numpy.float32(0.00010780076),
                numpy.float32(-2.2962388e-9),
                numpy.float32(3.2219226e-14),
                numpy.float32(-2.5131986e-19),
                numpy.float32(8.2689613e-25),
            ],
            shape=(6,),
            dtype=numpy.float32,
        ),
    ],
    shape=(
        16,
        6,
    ),
    dtype=numpy.float32,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def acosh(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded hyperbolic arc-cosine for binary16 value."""
    return acosh_vectorised(x)  # type: ignore[return-value]


def acosh_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    v = numpy.array((x).astype(numpy.float32, casting="safe"))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    u = numpy.array((v).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    au = numpy.array((u) & (numpy.uint32(2147483647)))
    if (au) >= (numpy.uint32(2139095040)):
        if ((u) == (numpy.uint32(2139095040))) or (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return numpy.array((x) + (x))

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    if ((u) >= (numpy.uint32(2147483648))) or ((au) <= (numpy.uint32(1065353216))):
        if (u) == (numpy.uint32(1065353216)):
            return numpy.array(numpy.float16(0.0))

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (((au) >> (numpy.uint32(23))) - (numpy.uint32(127))).view(numpy.int32)
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt = numpy.array((t) * (t))
    p: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float32]]
    p = (P)[(i).astype(numpy.uintp, casting="unsafe"), :]
    c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c4 = numpy.array(
        _utils.mul_add_float32(
            numpy.array((p)[numpy.uintp(5)]),
            numpy.array(t),
            numpy.array((p)[numpy.uintp(4)]),
        )
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c2 = numpy.array(
        _utils.mul_add_float32(
            numpy.array((p)[numpy.uintp(3)]),
            numpy.array(t),
            numpy.array((p)[numpy.uintp(2)]),
        )
    )
    c2 = numpy.array(
        _utils.mul_add_float32(numpy.array(c4), numpy.array(tt), numpy.array(c2))
    )
    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c0 = numpy.array(
        _utils.mul_add_float32(
            numpy.array((p)[numpy.uintp(1)]),
            numpy.array(t),
            numpy.array((p)[numpy.uintp(0)]),
        )
    )
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    y = numpy.array(
        _utils.mul_add_float32(numpy.array(c2), numpy.array(tt), numpy.array(c0))
    )
    if (i) < (numpy.int32(5)):
        y = numpy.array((numpy.sqrt((t) - (numpy.float32(1.0)))) * (y))

    match i:
        case 1:
            if (u) == (numpy.uint32(1078075392)):
                y = numpy.array(numpy.float32(1.7744138))

        case 3:
            if (u) == (numpy.uint32(1092354048)):
                y = numpy.array(numpy.float32(2.9677742))

            if (u) == (numpy.uint32(1096769536)):
                y = numpy.array(numpy.float32(3.3281252))

        case 4:
            if (u) == (numpy.uint32(1103093760)):
                y = numpy.array(numpy.float32(3.8701148))

            if (u) == (numpy.uint32(1103118336)):
                y = numpy.array(numpy.float32(3.8720691))

            if (u) == (numpy.uint32(1104920576)):
                y = numpy.array(numpy.float32(4.0058646))

            if (u) == (numpy.uint32(1104396288)):
                y = numpy.array(numpy.float32(3.968755))

        case 5:
            if (u) == (numpy.uint32(1110917120)):
                y = numpy.array(numpy.float32(4.517585))

            if (u) == (numpy.uint32(1111867392)):
                y = numpy.array(numpy.float32(4.5937543))

        case 6:
            if (u) == (numpy.uint32(1116274688)):
                y = numpy.array(numpy.float32(4.9199276))

            if (u) == (numpy.uint32(1117609984)):
                y = numpy.array(numpy.float32(5.058591))

        case 7:
            if (u) == (numpy.uint32(1128079360)):
                y = numpy.array(numpy.float32(5.9355483))

        case 8:
            if (u) == (numpy.uint32(1133002752)):
                y = numpy.array(numpy.float32(6.300782))

            if (u) == (numpy.uint32(1140432896)):
                y = numpy.array(numpy.float32(6.9062533))

        case 9:
            if (u) == (numpy.uint32(1144717312)):
                y = numpy.array(numpy.float32(7.3105497))

        case 12:
            if (u) == (numpy.uint32(1169653760)):
                y = numpy.array(numpy.float32(9.371098))

        case 13:
            if (u) == (numpy.uint32(1181982720)):
                y = numpy.array(numpy.float32(10.34766))

        case _:
            pass

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


acosh_vectorised = numpy.vectorize(
    acosh_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
