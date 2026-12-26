# Correctly-rounded arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acos/acosf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def acos[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded arc-cosine for binary16 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acos_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def acos_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                            xp.full((), 0.0, dtype=xp.float32, device=device),
                            xp.full((), 3.1415927, dtype=xp.float32, device=device),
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
                    xp, cond_0_1_2_3, lambda x: x, out, ..., x=x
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
        tt = utils._apply_where_with_out(xp, cond_0, lambda t: (t) * (t), tt, ..., t=t)
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda u: utils._cast_bool(
                xp,
                ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                != (xp.full((), 0, dtype=xp.uint32, device=device)),
            ),
            cond_0_1_2_0,
            ...,
            u=u,
        )
        if xp.any(cond_0_1_2_0):
            t = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda t: -(t), t, ..., t=t
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda au: utils._cast_bool(
                xp, (au) < (xp.full((), 1048576000, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_0,
            ...,
            au=au,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_1_2_3_0: cond_0_1_2_3_0,
            cond,
            ...,
            cond_0_1_2_3_0=cond_0_1_2_3_0,
        )
        if xp.any(cond):
            c1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils.mul_add_float32(
                    xp,
                    xp.full((), -0.0011211443, dtype=xp.float32, device=device),
                    t,
                    xp.full((), -0.9999639, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                t=t,
            )
            c3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils.mul_add_float32(
                    xp,
                    xp.full((), -0.051801268, dtype=xp.float32, device=device),
                    t,
                    xp.full((), -0.15466514, dtype=xp.float32, device=device),
                ),
                c3,
                ...,
                t=t,
            )
            y = utils._apply_where_with_out(
                xp,
                cond,
                lambda c3, tt, c1: utils.mul_add_float32(xp, c3, tt, c1),
                y,
                ...,
                c3=c3,
                tt=tt,
                c1=c1,
            )
            y = utils._apply_where_with_out(
                xp,
                cond,
                lambda y, t: utils.mul_add_float32(
                    xp, y, t, xp.full((), 1.5707963, dtype=xp.float32, device=device)
                ),
                y,
                ...,
                y=y,
                t=t,
            )
            cond_0_1_2_3_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: utils._cast_bool(
                    xp,
                    ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_0_0,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_0_0):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda y: (
                        (xp.full((), 3.1415925, dtype=xp.float32, device=device)) - (y)
                    ),
                    y,
                    ...,
                    y=y,
                )
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda au: (
                        (
                            utils._cast_bool(
                                xp,
                                (xp.full((), 915800064, dtype=xp.uint32, device=device))
                                <= (au),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (au)
                                <= (
                                    xp.full(
                                        (), 916062208, dtype=xp.uint32, device=device
                                    )
                                ),
                            )
                        )
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_1_2_3_4):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), 1.5708009, dtype=xp.float32, device=device),
                        y,
                        ...,
                    )

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0_0,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda u: utils._cast_bool(
                        xp,
                        (u)
                        == (xp.full((), 3170369536, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5,
                    ...,
                    u=u,
                )
                if xp.any(cond_0_1_2_3_4_5):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda: xp.full((), 1.6010743, dtype=xp.float32, device=device),
                        y,
                        ...,
                    )

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0_0,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda u: utils._cast_bool(
                        xp,
                        (u)
                        == (xp.full((), 3170631680, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    u=u,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), 1.6015629, dtype=xp.float32, device=device),
                        y,
                        ...,
                    )

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0_0,
                    ...,
                    r_return=r_return,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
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
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda au: utils._cast_bool(
                    xp, (au) < (xp.full((), 1056964608, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                au=au,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda cond_0_0: cond_0_0,
                cond_0_1_2_3_4_0,
                ...,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_2_3_4_0):
                c1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda t: utils.mul_add_float32(
                        xp,
                        xp.full((), -0.10864661, dtype=xp.float32, device=device),
                        t,
                        xp.full((), -0.97868186, dtype=xp.float32, device=device),
                    ),
                    c1,
                    ...,
                    t=t,
                )
                c3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda t: utils.mul_add_float32(
                        xp,
                        xp.full((), -0.27444467, dtype=xp.float32, device=device),
                        t,
                        xp.full((), 0.09330497, dtype=xp.float32, device=device),
                    ),
                    c3,
                    ...,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda c3, tt, c1: utils.mul_add_float32(xp, c3, tt, c1),
                    y,
                    ...,
                    c3=c3,
                    tt=tt,
                    c1=c1,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda y, t: utils.mul_add_float32(
                        xp,
                        y,
                        t,
                        xp.full((), 1.5691905, dtype=xp.float32, device=device),
                    ),
                    y,
                    ...,
                    y=y,
                    t=t,
                )
                cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda u: utils._cast_bool(
                        xp,
                        ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        != (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    u=u,
                )
                if xp.any(cond_0_1_2_3_4_5_0):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0,
                        lambda y: (
                            (xp.full((), 3.1415925, dtype=xp.float32, device=device))
                            - (y)
                        ),
                        y,
                        ...,
                        y=y,
                    )

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_0,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda cond_0_0: ~(cond_0_0),
                cond_0_1_2_3_4_5_0_1,
                ...,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1):
                c1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda t: utils.mul_add_float32(
                        xp,
                        xp.full((), 0.0745583, dtype=xp.float32, device=device),
                        t,
                        xp.full((), -0.21013711, dtype=xp.float32, device=device),
                    ),
                    c1,
                    ...,
                    t=t,
                )
                c3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda t: utils.mul_add_float32(
                        xp,
                        xp.full((), 0.004472453, dtype=xp.float32, device=device),
                        t,
                        xp.full((), -0.024903178, dtype=xp.float32, device=device),
                    ),
                    c3,
                    ...,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda c3, tt, c1: utils.mul_add_float32(xp, c3, tt, c1),
                    y,
                    ...,
                    c3=c3,
                    tt=tt,
                    c1=c1,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda y, t: utils.mul_add_float32(
                        xp,
                        y,
                        t,
                        xp.full((), 1.5702226, dtype=xp.float32, device=device),
                    ),
                    y,
                    ...,
                    y=y,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda t, y: (
                        (
                            xp.sqrt(
                                (xp.full((), 1.0, dtype=xp.float32, device=device))
                                - (t)
                            )
                        )
                        * (y)
                    ),
                    y,
                    ...,
                    t=t,
                    y=y,
                )
                cond_0_1_2_3_4_5_6_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda u: utils._cast_bool(
                        xp,
                        ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        != (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_0,
                    ...,
                    u=u,
                )
                if xp.any(cond_0_1_2_3_4_5_6_0):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0,
                        lambda y: (
                            (xp.full((), 3.1415925, dtype=xp.float32, device=device))
                            - (y)
                        ),
                        y,
                        ...,
                        y=y,
                    )

                cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0_1,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0_1,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda y: xp.astype(y, utils._float16(xp)), out, ..., y=y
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
