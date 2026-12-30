# Correctly-rounded half-revolution arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acospi/acospif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acospi"]

from .. import utils


def acospi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded half-revolution arc-cosine for binary16 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acospi_impl(xp, shape, device, x)
    return out


def acospi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        shape, dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: utils._cast_bool(
                xp, (au) >= (xp.full(shape, 1065353216, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1065353216, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, u: xp.astype(
                        xp.where(
                            utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        shape,
                                        1065353216,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            ),
                            xp.full(shape, 0.0, dtype=xp.float32, device=device),
                            xp.full(shape, 1.0, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: (
                    (
                        utils._cast_bool(
                            xp,
                            (
                                (au)
                                >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
                            )
                            == (xp.full(shape, 1023, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (au)
                                & (
                                    xp.full(
                                        shape, 8388607, dtype=xp.uint32, device=device
                                    )
                                )
                            )
                            != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: x, out, ..., shape=shape, x=x
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        t = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v: v, t, ..., shape=shape, v=v
        )
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), tt, ..., shape=shape, t=t
        )
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: utils._cast_bool(
                xp,
                ((u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond_0_1):
            t = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, t: -(t), t, ..., shape=shape, t=t
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: utils._cast_bool(
                xp, (au) < (xp.full(shape, 1048576000, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            au=au,
        )
        cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1):
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, au: utils._cast_bool(
                    xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(
                        shape, 0.5, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1012244480, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.49584955, dtype=xp.float32, device=device),
                            xp.full(shape, 0.50415045, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1032462336, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.47851565, dtype=xp.float32, device=device),
                            xp.full(shape, 0.5214843, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1025622016, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_1_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(
                        shape, 0.4873, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1035182080, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(
                        shape, 0.4722, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            c1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t: utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.0011211443, dtype=xp.float32, device=device),
                    t,
                    xp.full(shape, -0.9999639, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                shape=shape,
                t=t,
            )
            c3 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t: utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.051801268, dtype=xp.float32, device=device),
                    t,
                    xp.full(shape, -0.15466514, dtype=xp.float32, device=device),
                ),
                c3,
                ...,
                shape=shape,
                t=t,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, c3, tt, c1: utils.mul_add_float32(xp, c3, tt, c1),
                y,
                ...,
                shape=shape,
                c3=c3,
                tt=tt,
                c1=c1,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, y, t: utils.mul_add_float32(
                    xp, y, t, xp.full(shape, 1.5707963, dtype=xp.float32, device=device)
                ),
                y,
                ...,
                shape=shape,
                y=y,
                t=t,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, y: (
                    (y) * (xp.full(shape, 0.31830987, dtype=xp.float32, device=device))
                ),
                y,
                ...,
                shape=shape,
                y=y,
            )
            cond_0_1_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, u: utils._cast_bool(
                    xp,
                    ((u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, y: (
                        (xp.full(shape, 1.0, dtype=xp.float32, device=device)) - (y)
                    ),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2):
            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au) < (xp.full(shape, 1056964608, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                au=au,
            )
            cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                c1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, t: utils.mul_add_float32(
                        xp,
                        xp.full(shape, -0.10864661, dtype=xp.float32, device=device),
                        t,
                        xp.full(shape, -0.97868186, dtype=xp.float32, device=device),
                    ),
                    c1,
                    ...,
                    shape=shape,
                    t=t,
                )
                c3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, t: utils.mul_add_float32(
                        xp,
                        xp.full(shape, -0.27444467, dtype=xp.float32, device=device),
                        t,
                        xp.full(shape, 0.09330497, dtype=xp.float32, device=device),
                    ),
                    c3,
                    ...,
                    shape=shape,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, c3, tt, c1: utils.mul_add_float32(xp, c3, tt, c1),
                    y,
                    ...,
                    shape=shape,
                    c3=c3,
                    tt=tt,
                    c1=c1,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, y, t: utils.mul_add_float32(
                        xp,
                        y,
                        t,
                        xp.full(shape, 1.56919, dtype=xp.float32, device=device),
                    ),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, y: (
                        (y)
                        * (xp.full(shape, 0.31830987, dtype=xp.float32, device=device))
                    ),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                )
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, u: utils._cast_bool(
                        xp,
                        ((u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    u=u,
                )
                if xp.any(cond_0_1_2_0):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, y: (
                            (xp.full(shape, 1.0, dtype=xp.float32, device=device)) - (y)
                        ),
                        y,
                        ...,
                        shape=shape,
                        y=y,
                    )

                cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, au: utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 1060937728, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0_1):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, au, u: xp.astype(
                            xp.where(
                                utils._cast_bool(xp, (au) == (u)),
                                xp.full(
                                    shape, 0.2363282, dtype=xp.float32, device=device
                                ),
                                xp.full(
                                    shape, 0.7636718, dtype=xp.float32, device=device
                                ),
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        au=au,
                        u=u,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                c1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, t: utils.mul_add_float32(
                        xp,
                        xp.full(shape, 0.0745583, dtype=xp.float32, device=device),
                        t,
                        xp.full(shape, -0.21013711, dtype=xp.float32, device=device),
                    ),
                    c1,
                    ...,
                    shape=shape,
                    t=t,
                )
                c3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, t: utils.mul_add_float32(
                        xp,
                        xp.full(shape, 0.004472453, dtype=xp.float32, device=device),
                        t,
                        xp.full(shape, -0.024903178, dtype=xp.float32, device=device),
                    ),
                    c3,
                    ...,
                    shape=shape,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, c3, tt, c1: utils.mul_add_float32(xp, c3, tt, c1),
                    y,
                    ...,
                    shape=shape,
                    c3=c3,
                    tt=tt,
                    c1=c1,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, y, t: utils.mul_add_float32(
                        xp,
                        y,
                        t,
                        xp.full(shape, 1.5702226, dtype=xp.float32, device=device),
                    ),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                    t=t,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, t, y: (
                        (
                            xp.sqrt(
                                (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                                - (t)
                            )
                        )
                        * (y)
                    ),
                    y,
                    ...,
                    shape=shape,
                    t=t,
                    y=y,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, y: (
                        (y)
                        * (xp.full(shape, 0.31830987, dtype=xp.float32, device=device))
                    ),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                )
                cond_0_1_2_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, u: utils._cast_bool(
                        xp,
                        ((u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    u=u,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, y: (
                            (xp.full(shape, 1.0, dtype=xp.float32, device=device)) - (y)
                        ),
                        y,
                        ...,
                        shape=shape,
                        y=y,
                    )

                cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, utils._float16(xp)),
            out,
            ...,
            shape=shape,
            y=y,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_acospif16\n", end="")
    raise RuntimeError()
