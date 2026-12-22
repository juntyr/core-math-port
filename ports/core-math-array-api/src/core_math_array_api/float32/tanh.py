# Correctly-rounded hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanh/tanhf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def tanh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded hyperbolic tangent function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = tanh_impl(xp, device, x)
    return out


def tanh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, utils.float64)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        ((ux) >> (xp.full((), 23, dtype=xp.uint32, device=device)))
        & (xp.full((), 255, dtype=xp.uint32, device=device)),
        utils.int32,
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (e) == (xp.full((), 255, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ux: utils._cast_bool(
                        xp,
                        ((ux) << (xp.full((), 9, dtype=xp.uint32, device=device)))
                        != (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0,
                    ...,
                    ux=ux,
                )
                if xp.any(cond_0):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0, lambda x: (x) + (x), out, ..., x=x
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0 = utils._apply_where_with_out(
                                xp,
                                cond_0,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0,
                                ...,
                            )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

            ir: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float32]
            ir = xp.stack(
                [
                    xp.full((), 1, dtype=xp.float32, device=device),
                    xp.full((), -1, dtype=xp.float32, device=device),
                ],
                axis=0,
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ir, ux: (ir)[
                        xp.astype(
                            (ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    ],
                    out,
                    ...,
                    ir=ir,
                    ux=ux,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond,
                        ...,
                    )

    if True:  # scope
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp, (e) < (xp.full((), 115, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1):
            if True:  # scope
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda e: utils._cast_bool(
                        xp, (e) < (xp.full((), 102, dtype=xp.int32, device=device))
                    ),
                    cond_0_0,
                    ...,
                    e=e,
                )
                if xp.any(cond_0_0):
                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda ux: utils._cast_bool(
                                xp,
                                (
                                    (ux)
                                    << (xp.full((), 1, dtype=xp.uint32, device=device))
                                )
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            ),
                            cond_0_1_0,
                            ...,
                            ux=ux,
                        )
                        if xp.any(cond_0_1_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_0, lambda x: x, out, ..., x=x
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0,
                                        ...,
                                    )

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                            cond_0_0,
                            ...,
                            cond_0_0=cond_0_0,
                            r_return=r_return,
                        )

                    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    res = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: utils.mul_add_float32(xp, -(x), xp.abs(x), x),
                        res,
                        ...,
                        x=x,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_0, lambda res: res, out, ..., res=res
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0,
                                ...,
                            )

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                    cond_0_1,
                    ...,
                    cond_0_1=cond_0_1,
                    r_return=r_return,
                )

            x2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            x2 = utils._apply_where_with_out(
                xp, cond_0_1, lambda x: (x) * (x), x2, ..., x=x
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda x, x2: utils.mul_add_float32(
                        xp,
                        x,
                        (xp.full((), -0.33333334, dtype=xp.float32, device=device))
                        * (x2),
                        x,
                    ),
                    out,
                    ...,
                    x=x,
                    x2=x2,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1,
                        ...,
                    )

    if True:  # scope
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(
            xp,
            ((ux) << (xp.full((), 1, dtype=xp.uint32, device=device)))
            > (xp.full((), 2183158118, dtype=xp.uint32, device=device)),
        )
        if xp.any(cond_0_1_2):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda x: (
                        (
                            xp.copysign(
                                xp.full((), 1, dtype=xp.float32, device=device), x
                            )
                        )
                        - (
                            xp.copysign(
                                xp.full(
                                    (),
                                    0.000000029802322,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                                x,
                            )
                        )
                    ),
                    out,
                    ...,
                    x=x,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2,
                        ...,
                    )

    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z8 = (z4) * (z4)
    cn: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    cn = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.14869591254532963, dtype=xp.float64, device=device),
            xp.full((), 0.00551287098907202, dtype=xp.float64, device=device),
            xp.full((), 0.00007653349704714027, dtype=xp.float64, device=device),
            xp.full((), 0.00000044724281332217524, dtype=xp.float64, device=device),
            xp.full((), 0.0000000010666590627970085, dtype=xp.float64, device=device),
            xp.full(
                (), 0.0000000000008352093632538344, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000009376645859884988, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
    cd: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    cd = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.4820292458786627, dtype=xp.float64, device=device),
            xp.full((), 0.03285595294862704, dtype=xp.float64, device=device),
            xp.full((), 0.0007262056643542124, dtype=xp.float64, device=device),
            xp.full((), 0.000006510296665448557, dtype=xp.float64, device=device),
            xp.full((), 0.000000024619801106746077, dtype=xp.float64, device=device),
            xp.full((), 0.000000000035204157099784045, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000012726168760182741, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
    n0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    n0 = ((cn)[0]) + ((z2) * ((cn)[1]))
    n2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    n2 = ((cn)[2]) + ((z2) * ((cn)[3]))
    n4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    n4 = ((cn)[4]) + ((z2) * ((cn)[5]))
    n6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    n6 = ((cn)[6]) + ((z2) * ((cn)[7]))
    n0 = (n0) + ((z4) * (n2))
    n4 = (n4) + ((z4) * (n6))
    n0 = (n0) + ((z8) * (n4))
    d0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d0 = ((cd)[0]) + ((z2) * ((cd)[1]))
    d2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d2 = ((cd)[2]) + ((z2) * ((cd)[3]))
    d4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d4 = ((cd)[4]) + ((z2) * ((cd)[5]))
    d6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d6 = ((cd)[6]) + ((z2) * ((cd)[7]))
    d0 = (d0) + ((z4) * (d2))
    d4 = (d4) + ((z4) * (d6))
    d0 = (d0) + ((z8) * (d4))
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = ((z) * (n0)) / (d0)
    if True:  # scope
        out = xp.astype(r, utils.float32)
        return out

    return out
