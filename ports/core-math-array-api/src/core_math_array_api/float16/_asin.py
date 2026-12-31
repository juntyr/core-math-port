# Correctly-rounded arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asin/asinf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["asin"]

from .. import _utils


def asin[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded arc-sine for binary16 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = asin_impl(xp, shape, device, x)
    return out


def asin_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
                            xp.full(shape, 1.5707964, dtype=xp.float32, device=device),
                            xp.full(shape, -1.5707964, dtype=xp.float32, device=device),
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
                    xp, cond_0_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
        c1: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c5: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        y: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        reduce: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        reduce = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: xp.astype(
                _utils._cast_bool(
                    xp,
                    (au)
                    >= (xp.full(shape, 1056964608, dtype=xp.uint32, device=device)),
                ),
                xp.int32,
            ),
            reduce,
            ...,
            shape=shape,
            au=au,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, reduce: _utils._cast_bool(
                xp, (reduce) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            reduce=reduce,
        )
        if xp.any(cond_0_1):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    ((u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1):
                t = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, t: -(t), t, ..., shape=shape, t=t
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t: xp.sqrt(
                    ((xp.full(shape, 1.0, dtype=xp.float32, device=device)) - (t))
                    * (xp.full(shape, 0.5, dtype=xp.float32, device=device))
                ),
                t,
                ...,
                shape=shape,
                t=t,
            )
            w: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            w = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, t: t, w, ..., shape=shape, t=t
            )
            au = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, w: (
                    (_utils._view_float32_as_uint32(xp, w))
                    & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
                ),
                au,
                ...,
                shape=shape,
                w=w,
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
        tt = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), tt, ..., shape=shape, t=t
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
        cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, au, reduce: (
                    (
                        _utils._cast_bool(
                            xp,
                            (au)
                            <= (
                                xp.full(
                                    shape, 1027112960, dtype=xp.uint32, device=device
                                )
                            ),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (reduce)
                            == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                au=au,
                reduce=reduce,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au: _utils._cast_bool(
                        xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2_0, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au, u, v: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            (v)
                            + (
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                )
                            ),
                            (v)
                            - (
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                )
                            ),
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                    v=v,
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

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1037238272, dtype=xp.uint32, device=device)),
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
                            xp.full(shape, 0.10321049, dtype=xp.float32, device=device),
                            xp.full(
                                shape, -0.10321049, dtype=xp.float32, device=device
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

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1030258688, dtype=xp.uint32, device=device)),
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
                            xp.full(shape, 0.05679322, dtype=xp.float32, device=device),
                            xp.full(
                                shape, -0.05679322, dtype=xp.float32, device=device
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

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1039794176, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            xp.full(
                                shape, 0.122375526, dtype=xp.float32, device=device
                            ),
                            xp.full(
                                shape, -0.122375526, dtype=xp.float32, device=device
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

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, 0.07895797, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.1665927, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                shape=shape,
                tt=tt,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c1, tt, t: _utils.mul_add_float32(xp, c1, (tt) * (t), t),
                y,
                ...,
                shape=shape,
                c1=c1,
                tt=tt,
                t=t,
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
        cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3):
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1051869184, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.3555911, dtype=xp.float32, device=device),
                            xp.full(shape, -0.3555911, dtype=xp.float32, device=device),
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

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1054433280, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.43847647, dtype=xp.float32, device=device),
                            xp.full(
                                shape, -0.43847647, dtype=xp.float32, device=device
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
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1055956992, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.48925757, dtype=xp.float32, device=device),
                            xp.full(
                                shape, -0.48925757, dtype=xp.float32, device=device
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
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            c5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, 0.0646708, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.07166894, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                shape=shape,
                tt=tt,
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, 0.1668241, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 1.0, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                shape=shape,
                tt=tt,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c5, tt, c1: _utils.mul_add_float32(
                    xp, c5, (tt) * (tt), c1
                ),
                y,
                ...,
                shape=shape,
                c5=c5,
                tt=tt,
                c1=c1,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, t, y: (t) * (y),
                y,
                ...,
                shape=shape,
                t=t,
                y=y,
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
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, reduce: _utils._cast_bool(
                xp, (reduce) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            reduce=reduce,
        )
        if xp.any(cond_0_1_2_3):
            y = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: (
                    (xp.full(shape, 1.5707964, dtype=xp.float32, device=device))
                    - ((xp.full(shape, 2.0, dtype=xp.float32, device=device)) * (y))
                ),
                y,
                ...,
                shape=shape,
                y=y,
            )
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    ((u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, y: -(y),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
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
