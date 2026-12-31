# Correctly-rounded half-revolution arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acospi/acospif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acospi"]

import numpy

from .. import _utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def acospi(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded half-revolution arc-cosine for binary16 value."""
    return acospi_vectorised(x)  # type: ignore[return-value]


def acospi_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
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
    if (au) >= (numpy.uint32(1065353216)):
        if (au) == (numpy.uint32(1065353216)):
            return numpy.array(
                (
                    (numpy.float32(0.0))
                    if ((u) == (numpy.uint32(1065353216)))
                    else (numpy.float32(1.0))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (((au) >> (numpy.uint32(23))) == (numpy.uint32(1023))) and (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return numpy.array(x)

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt = numpy.array((t) * (t))
    c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
        t = numpy.array(-(t))

    if (au) < (numpy.uint32(1048576000)):
        if (au) == (numpy.uint32(0)):
            return numpy.array(numpy.float16(0.5))

        if (au) == (numpy.uint32(1012244480)):
            return numpy.array(
                (
                    (numpy.float32(0.49584955))
                    if ((au) == (u))
                    else (numpy.float32(0.50415045))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1032462336)):
            return numpy.array(
                (
                    (numpy.float32(0.47851565))
                    if ((au) == (u))
                    else (numpy.float32(0.5214843))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (u) == (numpy.uint32(1025622016)):
            return numpy.array(numpy.float16(0.4873))

        if (u) == (numpy.uint32(1035182080)):
            return numpy.array(numpy.float16(0.4722))

        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.0011211443)),
                numpy.array(t),
                numpy.array(numpy.float32(-0.9999639)),
            )
        )
        c3 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.051801268)),
                numpy.array(t),
                numpy.array(numpy.float32(-0.15466514)),
            )
        )
        y = numpy.array(
            _utils.mul_add_float32(numpy.array(c3), numpy.array(tt), numpy.array(c1))
        )
        y = numpy.array(
            _utils.mul_add_float32(
                numpy.array(y), numpy.array(t), numpy.array(numpy.float32(1.5707963))
            )
        )
        y = numpy.array((y) * (numpy.float32(0.31830987)))
        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            y = numpy.array((numpy.float32(1.0)) - (y))

    else:
        if (au) < (numpy.uint32(1056964608)):
            c1 = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(numpy.float32(-0.10864661)),
                    numpy.array(t),
                    numpy.array(numpy.float32(-0.97868186)),
                )
            )
            c3 = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(numpy.float32(-0.27444467)),
                    numpy.array(t),
                    numpy.array(numpy.float32(0.09330497)),
                )
            )
            y = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(c3), numpy.array(tt), numpy.array(c1)
                )
            )
            y = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(y), numpy.array(t), numpy.array(numpy.float32(1.56919))
                )
            )
            y = numpy.array((y) * (numpy.float32(0.31830987)))
            if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                y = numpy.array((numpy.float32(1.0)) - (y))

        else:
            if (au) == (numpy.uint32(1060937728)):
                return numpy.array(
                    (
                        (numpy.float32(0.2363282))
                        if ((au) == (u))
                        else (numpy.float32(0.7636718))
                    ).astype(numpy.float16, casting="unsafe")
                )

            c1 = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(numpy.float32(0.0745583)),
                    numpy.array(t),
                    numpy.array(numpy.float32(-0.21013711)),
                )
            )
            c3 = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(numpy.float32(0.004472453)),
                    numpy.array(t),
                    numpy.array(numpy.float32(-0.024903178)),
                )
            )
            y = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(c3), numpy.array(tt), numpy.array(c1)
                )
            )
            y = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(y),
                    numpy.array(t),
                    numpy.array(numpy.float32(1.5702226)),
                )
            )
            y = numpy.array((numpy.sqrt((numpy.float32(1.0)) - (t))) * (y))
            y = numpy.array((y) * (numpy.float32(0.31830987)))
            if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                y = numpy.array((numpy.float32(1.0)) - (y))

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


acospi_vectorised = numpy.vectorize(
    acospi_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
