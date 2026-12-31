# Correctly-rounded Euclidean distance function (hypot) for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/hypot/hypotf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["hypot"]

import numpy

from .. import _utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def hypot(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
    y: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded Euclidean distance function (hypot) for binary32 values."""
    return hypot_vectorised(x, y)  # type: ignore[return-value]


def hypot_scalar(
    x: _utils.Scalar[numpy.float32], y: _utils.Scalar[numpy.float32]
) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ax = numpy.array(numpy.abs(x))
    ay: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ay = numpy.array(numpy.abs(y))
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tx = numpy.array(ax)
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ty = numpy.array(ay)
    if (((tx).view(numpy.uint32)) >= (numpy.uint32(2139095040))) or (
        ((ty).view(numpy.uint32)) >= (numpy.uint32(2139095040))
    ):
        snan_x: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        snan_x = numpy.array(
            (
                (((tx).view(numpy.uint32)) > (numpy.uint32(2139095040)))
                and (
                    (
                        (((tx).view(numpy.uint32)) >> (numpy.uint32(22)))
                        & (numpy.uint32(1))
                    )
                    == (numpy.uint32(0))
                )
            ).astype(numpy.int32, casting="safe")
        )
        snan_y: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        snan_y = numpy.array(
            (
                (((ty).view(numpy.uint32)) > (numpy.uint32(2139095040)))
                and (
                    (
                        (((ty).view(numpy.uint32)) >> (numpy.uint32(22)))
                        & (numpy.uint32(1))
                    )
                    == (numpy.uint32(0))
                )
            ).astype(numpy.int32, casting="safe")
        )
        if ((snan_x) != (numpy.int32(0))) or ((snan_y) != (numpy.int32(0))):
            return numpy.array((x) + (y))

        if ((tx).view(numpy.uint32)) == (numpy.uint32(2139095040)):
            return numpy.array(ax)

        if ((ty).view(numpy.uint32)) == (numpy.uint32(2139095040)):
            return numpy.array(ay)

        return numpy.array((ax) + (ay))

    at: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    at = numpy.array(numpy.fmax(ax, ay))
    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ay = numpy.array(numpy.fmin(ax, ay))
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xd = numpy.array((at).astype(numpy.float64, casting="safe"))
    yd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yd = numpy.array((ay).astype(numpy.float64, casting="safe"))
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((xd) * (xd))
    y2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y2 = numpy.array((yd) * (yd))
    r2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r2 = numpy.array((x2) + (y2))
    if (yd) < ((xd) * (numpy.float64(0.00024414061044808477))):
        c = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(0.00012207031)),
                numpy.array(ay),
                numpy.array(at),
            )
        )
        return numpy.array(c)

    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(numpy.sqrt(r2))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(r)
    c = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    if ((t).view(numpy.uint64)) > (numpy.uint64(5183643170566569984)):
        return numpy.array(c)

    if ((((t).view(numpy.uint64)) + (numpy.uint64(1))) & (numpy.uint64(268435455))) > (
        numpy.uint64(2)
    ):
        return numpy.array(c)

    cd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cd = numpy.array((c).astype(numpy.float64, casting="safe"))
    if ((((cd) * (cd)) - (x2)) - (y2)) == (numpy.float64(0.0)):
        return numpy.array(c)

    ir2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ir2 = numpy.array((numpy.float64(0.5)) / (r2))
    dr2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dr2 = numpy.array(((x2) - (r2)) + (y2))
    rs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rs = numpy.array((r) * (ir2))
    dz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dz = numpy.array(
        (dr2)
        - (_utils.mul_add_float64(numpy.array(r), numpy.array(r), numpy.array(-(r2))))
    )
    dr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dr = numpy.array((rs) * (dz))
    rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rh = numpy.array((r) + (dr))
    rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rl = numpy.array((dr) + ((r) - (rh)))
    t = numpy.array(rh)
    if (((t).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
        if (rl) > (numpy.float64(0.0)):
            t = numpy.array(
                (((t).view(numpy.uint64)) + (numpy.uint64(1))).view(numpy.float64)
            )

        if (rl) < (numpy.float64(0.0)):
            t = numpy.array(
                (((t).view(numpy.uint64)) - (numpy.uint64(1))).view(numpy.float64)
            )

    return numpy.array((t).astype(numpy.float32, casting="unsafe"))


hypot_vectorised = numpy.vectorize(
    hypot_scalar, otypes=[numpy.dtype(numpy.float32)], signature="(),()->()"
)
