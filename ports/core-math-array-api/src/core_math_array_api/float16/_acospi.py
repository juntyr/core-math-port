# Correctly-rounded half-revolution arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acospi/acospif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acospi"]

from .. import _utils


def acospi[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded half-revolution arc-cosine for binary16 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acospi_impl(xp, shape, device, x)
    return out


def acospi_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    v: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = _utils._view_float32_as_uint32(xp, v)
    au: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: _utils._cast_bool(
                xp, (au) >= (xp.full(shape, 1065353216, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: _utils._cast_bool(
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(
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
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    u=u,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (au)
                                >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
                            )
                            == (xp.full(shape, 1023, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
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
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: x, out, ..., shape=shape, x=x
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        t = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v: v, t, ..., shape=shape, v=v
        )
        tt: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        tt = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), tt, ..., shape=shape, t=t
        )
        c1: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c3: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        y: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: _utils._cast_bool(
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
            t = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, t: -(t), t, ..., shape=shape, t=t
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: _utils._cast_bool(
                xp, (au) < (xp.full(shape, 1048576000, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            au=au,
        )
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, au: _utils._cast_bool(
                    xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(
                        shape, 0.5, dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, au: _utils._cast_bool(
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.49584955, dtype=xp.float32, device=device),
                            xp.full(shape, 0.50415045, dtype=xp.float32, device=device),
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, au: _utils._cast_bool(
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.47851565, dtype=xp.float32, device=device),
                            xp.full(shape, 0.5214843, dtype=xp.float32, device=device),
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1025622016, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_1_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(
                        shape, 0.4873, dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1035182080, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(
                        shape, 0.4722, dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t: _utils.mul_add_float32(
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
            c3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t: _utils.mul_add_float32(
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
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, c3, tt, c1: _utils.mul_add_float32(xp, c3, tt, c1),
                y,
                ...,
                shape=shape,
                c3=c3,
                tt=tt,
                c1=c1,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, y, t: _utils.mul_add_float32(
                    xp, y, t, xp.full(shape, 1.5707963, dtype=xp.float32, device=device)
                ),
                y,
                ...,
                shape=shape,
                y=y,
                t=t,
            )
            y = _utils._apply_where_with_out(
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
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, u: _utils._cast_bool(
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
                y = _utils._apply_where_with_out(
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

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2):
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au) < (xp.full(shape, 1056964608, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                au=au,
            )
            cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                c1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, t: _utils.mul_add_float32(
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
                c3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, t: _utils.mul_add_float32(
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
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, c3, tt, c1: _utils.mul_add_float32(xp, c3, tt, c1),
                    y,
                    ...,
                    shape=shape,
                    c3=c3,
                    tt=tt,
                    c1=c1,
                )
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, y, t: _utils.mul_add_float32(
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
                y = _utils._apply_where_with_out(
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
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, u: _utils._cast_bool(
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
                    y = _utils._apply_where_with_out(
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

                cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, au: _utils._cast_bool(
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
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, au, u: xp.astype(
                            xp.where(
                                _utils._cast_bool(xp, (au) == (u)),
                                xp.full(
                                    shape, 0.2363282, dtype=xp.float32, device=device
                                ),
                                xp.full(
                                    shape, 0.7636718, dtype=xp.float32, device=device
                                ),
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        au=au,
                        u=u,
                    )
                    r_return = _utils._apply_where_with_out(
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

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                c1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, t: _utils.mul_add_float32(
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
                c3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, t: _utils.mul_add_float32(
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
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, c3, tt, c1: _utils.mul_add_float32(xp, c3, tt, c1),
                    y,
                    ...,
                    shape=shape,
                    c3=c3,
                    tt=tt,
                    c1=c1,
                )
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, y, t: _utils.mul_add_float32(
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
                y = _utils._apply_where_with_out(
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
                y = _utils._apply_where_with_out(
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
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, u: _utils._cast_bool(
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
                    y = _utils._apply_where_with_out(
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

                cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, _utils._float16(xp)),
            out,
            ...,
            shape=shape,
            y=y,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
