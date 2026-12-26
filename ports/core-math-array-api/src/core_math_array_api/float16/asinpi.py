# Correctly-rounded half-revolution arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinpi/asinpif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def asinpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded half-revolution arc-sine for binary16 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = asinpi_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def asinpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda au: utils._cast_bool(
                xp, (au) >= (xp.full((), 1065353216, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            au=au,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda u: xp.astype(
                        xp.where(
                            utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1065353216, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            xp.full((), 0.5, dtype=xp.float32, device=device),
                            xp.full((), -0.5, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    u=u,
                )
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

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda au: (
                    (
                        utils._cast_bool(
                            xp,
                            ((au) >> (xp.full((), 23, dtype=xp.uint32, device=device)))
                            == (xp.full((), 1023, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (au)
                                & (xp.full((), 8388607, dtype=xp.uint32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda x: (x) + (x), out, ..., x=x
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full(
                    (), float("nan"), dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
            )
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        t = utils._apply_where_with_out(xp, cond_0, lambda v: v, t, ..., v=v)
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        reduce: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        reduce = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda au: xp.astype(
                utils._cast_bool(
                    xp,
                    (au) >= (xp.full((), 1056964608, dtype=xp.uint32, device=device)),
                ),
                xp.uint32,
            ),
            reduce,
            ...,
            au=au,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda reduce: utils._cast_bool(
                xp, (reduce) != (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            reduce=reduce,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1058054144, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full((), 0.19110124, dtype=xp.float32, device=device),
                            xp.full((), -0.19110124, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0,
                    ...,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1059094528, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full((), 0.21569826, dtype=xp.float32, device=device),
                            xp.full((), -0.21569826, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4,
                    ...,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1060937728, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_5,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_4_5):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full((), 0.2636718, dtype=xp.float32, device=device),
                            xp.full((), -0.2636718, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5,
                    ...,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda u: utils._cast_bool(
                    xp,
                    ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_5_6,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6):
                t = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6, lambda t: -(t), t, ..., t=t
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda t: xp.sqrt(
                    ((xp.full((), 1.0, dtype=xp.float32, device=device)) - (t))
                    * (xp.full((), 0.5, dtype=xp.float32, device=device))
                ),
                t,
                ...,
                t=t,
            )
            w: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            w = utils._apply_where_with_out(xp, cond_0_1_2_0, lambda t: t, w, ..., t=t)
            au = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda w: (
                    (utils._view_float32_as_uint32(xp, w))
                    & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
                ),
                au,
                ...,
                w=w,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        tt = utils._apply_where_with_out(xp, cond_0, lambda t: (t) * (t), tt, ..., t=t)
        cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda au: utils._cast_bool(
                xp, (au) < (xp.full((), 1048576000, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_0_1,
            ...,
            au=au,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_1_2_3_0_1: cond_0_1_2_3_0_1,
            cond,
            ...,
            cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
        )
        if xp.any(cond):
            cond_0_1_2_3_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp, (au) <= (xp.full((), 961085440, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_0_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda t: xp.astype(
                        utils.mul_add_float32(
                            xp,
                            t,
                            xp.full((), 0.31830987, dtype=xp.float32, device=device),
                            (xp.full((), 2.9802322e-8, dtype=xp.float32, device=device))
                            * (t),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    t=t,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0_0,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1040195584, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full((), 0.039932255, dtype=xp.float32, device=device),
                            xp.full((), -0.039932255, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            c5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tt: utils.mul_add_float32(
                    xp,
                    xp.full((), 0.04830135, dtype=xp.float32, device=device),
                    tt,
                    xp.full((), 0.074875385, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                tt=tt,
            )
            c3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda c5, tt: utils.mul_add_float32(
                    xp, c5, tt, xp.full((), 0.16666782, dtype=xp.float32, device=device)
                ),
                c3,
                ...,
                c5=c5,
                tt=tt,
            )
            y = utils._apply_where_with_out(
                xp,
                cond,
                lambda c3, tt, t: utils.mul_add_float32(xp, c3, (tt) * (t), t),
                y,
                ...,
                c3=c3,
                tt=tt,
                t=t,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda cond: ~(cond), cond_0_1_2_3_0_0_1, ..., cond=cond
        )
        if xp.any(cond_0_1_2_3_0_0_1):
            cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1052221440, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_0_1,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_4_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full((), 0.116760306, dtype=xp.float32, device=device),
                            xp.full((), -0.116760306, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0_1,
                    ...,
                )

            cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1053081600, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_5_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full((), 0.12554936, dtype=xp.float32, device=device),
                            xp.full((), -0.12554936, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_0,
                    ...,
                )

            cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0_1,
                ...,
                r_return=r_return,
            )
            c5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda tt: utils.mul_add_float32(
                    xp,
                    xp.full((), 0.0646708, dtype=xp.float32, device=device),
                    tt,
                    xp.full((), 0.07166894, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                tt=tt,
            )
            c1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda tt: utils.mul_add_float32(
                    xp,
                    xp.full((), 0.1668241, dtype=xp.float32, device=device),
                    tt,
                    xp.full((), 1.0000001, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                tt=tt,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda c5, tt, c1: utils.mul_add_float32(xp, c5, (tt) * (tt), c1),
                y,
                ...,
                c5=c5,
                tt=tt,
                c1=c1,
            )
            y = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0_0_1, lambda t, y: (t) * (y), y, ..., t=t, y=y
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda reduce: utils._cast_bool(
                xp, (reduce) != (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_0_1_2,
            ...,
            reduce=reduce,
        )
        if xp.any(cond_0_1_2_3_4_0_1_2):
            y = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda y: (
                    (xp.full((), 1.5707963, dtype=xp.float32, device=device))
                    - ((xp.full((), 2.0, dtype=xp.float32, device=device)) * (y))
                ),
                y,
                ...,
                y=y,
            )
            cond_0_1_2_3_4_5_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda u: utils._cast_bool(
                    xp,
                    ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_5_0_1,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1):
                y = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_0_1, lambda y: -(y), y, ..., y=y
                )

            cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_0_1_2,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda y: xp.astype(
                (y) * (xp.full((), 0.31830987, dtype=xp.float32, device=device)),
                utils._float16(xp),
            ),
            out,
            ...,
            y=y,
        )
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
            lambda: xp.full((), False, dtype=xp.bool, device=device),
            cond_0,
            ...,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
