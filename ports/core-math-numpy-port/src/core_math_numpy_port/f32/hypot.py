# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/a44b8b08c3e3feae8b51a9684b50464f9f24fb15/src/binary32/hypot/hypotf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_hypotf(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
    y: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    return cr_hypotf_vectorised(x, y)


def cr_hypotf_scalar(
    x: utils.Scalar[numpy.float32], y: utils.Scalar[numpy.float32]
) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    ax = numpy.array(numpy.abs(x))
    ay: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    ay = numpy.array(numpy.abs(y))
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    tx = numpy.array(ax)
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    ty = numpy.array(ay)
    if (((tx).view(numpy.uint32)) >= (numpy.uint32(2139095040))) or (
        ((ty).view(numpy.uint32)) >= (numpy.uint32(2139095040))
    ):
        snan_x: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        snan_x = numpy.array(
            numpy.uint32(
                (((tx).view(numpy.uint32)) > (numpy.uint32(2139095040)))
                and (
                    (
                        (((tx).view(numpy.uint32)) >> (numpy.uint32(22)))
                        & (numpy.uint32(1))
                    )
                    == (numpy.uint32(0))
                )
            )
        )
        snan_y: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        snan_y = numpy.array(
            numpy.uint32(
                (((ty).view(numpy.uint32)) > (numpy.uint32(2139095040)))
                and (
                    (
                        (((ty).view(numpy.uint32)) >> (numpy.uint32(22)))
                        & (numpy.uint32(1))
                    )
                    == (numpy.uint32(0))
                )
            )
        )
        if ((snan_x) != (numpy.int32(0))) or ((snan_y) != (numpy.int32(0))):
            return numpy.array((x) + (y))

        if ((tx).view(numpy.uint32)) == (numpy.uint32(2139095040)):
            return numpy.array(ax)

        if ((ty).view(numpy.uint32)) == (numpy.uint32(2139095040)):
            return numpy.array(ay)

        return numpy.array((ax) + (ay))

    at: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    at = numpy.array(numpy.fmax(ax, ay))
    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    ay = numpy.array(numpy.fmin(ax, ay))
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    xd = numpy.array((at).astype(numpy.float64, casting="safe"))
    yd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    yd = numpy.array((ay).astype(numpy.float64, casting="safe"))
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    x2 = numpy.array((xd) * (xd))
    y2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    y2 = numpy.array((yd) * (yd))
    r2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    r2 = numpy.array((x2) + (y2))
    if (yd) < ((xd) * (numpy.float64(0.00024414061044808477))):
        c = numpy.array(
            utils.mul_add_float32(
                numpy.array(numpy.float32(0.00012207031)),
                numpy.array(ay),
                numpy.array(at),
            )
        )
        return numpy.array(c)

    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    r = numpy.array(numpy.sqrt(r2))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array(r)
    c = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    if ((t).view(numpy.uint64)) > (numpy.uint64(5183643170566569984)):
        return numpy.array(c)

    if ((((t).view(numpy.uint64)) + (numpy.uint64(1))) & (numpy.uint64(268435455))) > (
        numpy.uint64(2)
    ):
        return numpy.array(c)

    cd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    cd = numpy.array((c).astype(numpy.float64, casting="safe"))
    if ((((cd) * (cd)) - (x2)) - (y2)) == (numpy.float64(0.0)):
        return numpy.array(c)

    ir2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ir2 = numpy.array((numpy.float64(0.5)) / (r2))
    dr2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dr2 = numpy.array(((x2) - (r2)) + (y2))
    rs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    rs = numpy.array((r) * (ir2))
    dz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dz = numpy.array(
        (dr2)
        - (utils.mul_add_float64(numpy.array(r), numpy.array(r), numpy.array(-(r2))))
    )
    dr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dr = numpy.array((rs) * (dz))
    rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    rh = numpy.array((r) + (dr))
    rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    rl = numpy.array((dr) + ((r) - (rh)))
    t = numpy.array(rh)
    if (((t).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
        if (rl) > (numpy.float64(0.0)):
            t = numpy.array(
                (
                    ((t).view(numpy.uint64))
                    + ((numpy.int32(1)).astype(numpy.uint64, casting="unsafe"))
                ).view(numpy.float64)
            )

        if (rl) < (numpy.float64(0.0)):
            t = numpy.array(
                (
                    ((t).view(numpy.uint64))
                    - ((numpy.int32(1)).astype(numpy.uint64, casting="unsafe"))
                ).view(numpy.float64)
            )

    return numpy.array((t).astype(numpy.float32, casting="unsafe"))


cr_hypotf_vectorised = numpy.vectorize(
    cr_hypotf_scalar, otypes=[numpy.dtype(numpy.float32)], signature="(),()->()"
)
