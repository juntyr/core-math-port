# Correctly-rounded half-revolution arc-tangent for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atanpi/atanpif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atanpi"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [numpy.float32(1.0), numpy.float32(-1.0)], shape=(2,), dtype=numpy.float32
)
p0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(0.9999999),
        numpy.float32(-0.33332986),
        numpy.float32(0.19961715),
        numpy.float32(-0.13109651),
    ],
    shape=(4,),
    dtype=numpy.float32,
)
p1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(7.655292e-5),
        numpy.float32(0.99810356),
        numpy.float32(0.017510962),
        numpy.float32(-0.4130729),
        numpy.float32(0.18841027),
    ],
    shape=(5,),
    dtype=numpy.float32,
)
p2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(-0.006188768),
        numpy.float32(1.0456154),
        numpy.float32(-0.11873139),
        numpy.float32(-0.23781338),
        numpy.float32(0.10300782),
    ],
    shape=(5,),
    dtype=numpy.float32,
)
p3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(-0.030722415),
        numpy.float32(1.1767137),
        numpy.float32(-0.38294777),
        numpy.float32(0.00022199101),
        numpy.float32(0.02213344),
    ],
    shape=(5,),
    dtype=numpy.float32,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atanpi(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded half-revolution arc-tangent for binary16 value."""
    return atanpi_vectorised(x)  # type: ignore[return-value]


def atanpi_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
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
        if (au) == (numpy.uint32(2139095040)):
            return numpy.array(
                (
                    (numpy.float32(0.5))
                    if ((u) == (numpy.uint32(2139095040)))
                    else (numpy.float32(-0.5))
                ).astype(numpy.float16, casting="unsafe")
            )

        return numpy.array((x) + (x))

    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    neg: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    neg = numpy.array(((u) >> (numpy.uint32(31))).view(numpy.int32))
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    s = numpy.array((lut)[(neg).astype(numpy.uintp, casting="unsafe")])
    t = numpy.array((t) * (s))
    reduce: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    reduce = numpy.array(
        ((au) > (numpy.uint32(1065353216))).astype(numpy.int32, casting="safe")
    )
    if (reduce) != (numpy.int32(0)):
        if (au) == (numpy.uint32(1070743552)):
            return numpy.array(
                ((s) * (numpy.float32(0.3259277))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(1119502336)):
            return numpy.array(
                ((s) * (numpy.float32(0.49658206))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(1093443584)):
            return numpy.array(
                ((s) * (numpy.float32(0.47058102))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(1106984960)):
            return numpy.array(
                ((s) * (numpy.float32(0.4898682))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        t = numpy.array((numpy.float32(1.0)) / (t))
        v = numpy.array(t)
        au = numpy.array((v).view(numpy.uint32))

    p: numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]]
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt = numpy.array((t) * (t))
    if (au) < (numpy.uint32(1048576000)):
        if ((reduce) == (numpy.int32(0))) and ((au) < (numpy.uint32(981467136))):
            if (au) == (numpy.uint32(973414400)):
                return numpy.array(
                    ((s) * (numpy.float32(0.00016164756))).astype(
                        numpy.float16, casting="unsafe"
                    )
                )

            if (au) == (numpy.uint32(976322560)):
                return numpy.array(
                    ((s) * (numpy.float32(0.00021553038))).astype(
                        numpy.float16, casting="unsafe"
                    )
                )

            return numpy.array(
                (
                    ((s) * (t))
                    * (
                        _utils.mul_add_float32(
                            numpy.array(numpy.float32(-0.00010950473)),
                            numpy.array(t),
                            numpy.array(numpy.float32(0.31830993)),
                        )
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(989118464)):
            return numpy.array(
                ((s) * (numpy.float32(0.0005943776))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(1005027328)):
            return numpy.array(
                ((s) * (numpy.float32(0.0022487645))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(999464960)):
            return numpy.array(
                ((s) * (numpy.float32(0.0014243127))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(1042194432)):
            return numpy.array(
                ((s) * (numpy.float32(0.04891968))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if (au) == (numpy.uint32(1045110784)):
            return numpy.array(
                ((s) * (numpy.float32(0.062332157))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        p = p0
        c5 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.13109651)),
                numpy.array(tt),
                numpy.array(numpy.float32(0.19961715)),
            )
        )
        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.33332986)),
                numpy.array(tt),
                numpy.array(numpy.float32(0.9999999)),
            )
        )
        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(c5), numpy.array((tt) * (tt)), numpy.array(c1)
            )
        )
        y = numpy.array((t) * (c1))
    else:
        if (au) <= (numpy.uint32(1056964608)):
            p = p1
        else:
            if (au) <= (numpy.uint32(1061158912)):
                p = p2
            else:
                p = p3
                if (au) == (numpy.uint32(1065353216)):
                    return numpy.array(
                        ((s) * (numpy.float32(0.25))).astype(
                            numpy.float16, casting="unsafe"
                        )
                    )

                if (au) == (numpy.uint32(1064378368)):
                    return numpy.array(
                        ((s) * (numpy.float32(0.24047835))).astype(
                            numpy.float16, casting="unsafe"
                        )
                    )

        c3 = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(4)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(3)]),
            )
        )
        c2 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(c3), numpy.array(t), numpy.array((p)[numpy.uintp(2)])
            )
        )
        y = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(1)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(0)]),
            )
        )
        y = numpy.array(
            _utils.mul_add_float32(numpy.array(c2), numpy.array(tt), numpy.array(y))
        )

    if (reduce) != (numpy.int32(0)):
        y = numpy.array((numpy.float32(1.5707964)) - (y))

    if (neg) != (numpy.int32(0)):
        y = numpy.array(-(y))

    return numpy.array(
        ((y) * (numpy.float32(0.31830987))).astype(numpy.float16, casting="unsafe")
    )


atanpi_vectorised = numpy.vectorize(
    atanpi_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
