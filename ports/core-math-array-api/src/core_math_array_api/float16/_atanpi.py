# Correctly-rounded half-revolution arc-tangent for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atanpi/atanpif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atanpi"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[21]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.9999999, dtype=xp.float32, device=device),
                xp.full(shape, -0.33332986, dtype=xp.float32, device=device),
                xp.full(shape, 0.19961715, dtype=xp.float32, device=device),
                xp.full(shape, -0.13109651, dtype=xp.float32, device=device),
                xp.full(shape, 7.655292e-5, dtype=xp.float32, device=device),
                xp.full(shape, 0.99810356, dtype=xp.float32, device=device),
                xp.full(shape, 0.017510962, dtype=xp.float32, device=device),
                xp.full(shape, -0.4130729, dtype=xp.float32, device=device),
                xp.full(shape, 0.18841027, dtype=xp.float32, device=device),
                xp.full(shape, -0.006188768, dtype=xp.float32, device=device),
                xp.full(shape, 1.0456154, dtype=xp.float32, device=device),
                xp.full(shape, -0.11873139, dtype=xp.float32, device=device),
                xp.full(shape, -0.23781338, dtype=xp.float32, device=device),
                xp.full(shape, 0.10300782, dtype=xp.float32, device=device),
                xp.full(shape, -0.030722415, dtype=xp.float32, device=device),
                xp.full(shape, 1.1767137, dtype=xp.float32, device=device),
                xp.full(shape, -0.38294777, dtype=xp.float32, device=device),
                xp.full(shape, 0.00022199101, dtype=xp.float32, device=device),
                xp.full(shape, 0.02213344, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def atanpi[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded half-revolution arc-tangent for binary16 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = atanpi_impl(xp, shape, device, x)
    return out


def atanpi_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
                xp, (au) >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device))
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
                    == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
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
                                        2139095040,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            ),
                            xp.full(shape, 0.5, dtype=xp.float32, device=device),
                            xp.full(shape, -0.5, dtype=xp.float32, device=device),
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
            out = _utils._apply_where_with_out(
                xp, cond, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
        neg: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        neg = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: xp.astype(
                (u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)), xp.int32
            ),
            neg,
            ...,
            shape=shape,
            u=u,
        )
        s: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, neg: _utils._index_array(
                xp, _utils.Constant.eval(xp, device, clut), xp.astype(neg, xp.uint64)
            ),
            s,
            ...,
            shape=shape,
            neg=neg,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t, s: (t) * (s),
            t,
            ...,
            shape=shape,
            t=t,
            s=s,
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
                    (au) > (xp.full(shape, 1065353216, dtype=xp.uint32, device=device)),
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
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1070743552, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, s: xp.astype(
                        (s)
                        * (xp.full(shape, 0.3259277, dtype=xp.float32, device=device)),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1119502336, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, s: xp.astype(
                        (s)
                        * (xp.full(shape, 0.49658206, dtype=xp.float32, device=device)),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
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
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1093443584, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, s: xp.astype(
                        (s)
                        * (xp.full(shape, 0.47058102, dtype=xp.float32, device=device)),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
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
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1106984960, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, s: xp.astype(
                        (s)
                        * (xp.full(shape, 0.4898682, dtype=xp.float32, device=device)),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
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
                lambda shape, t: (
                    (xp.full(shape, 1.0, dtype=xp.float32, device=device)) / (t)
                ),
                t,
                ...,
                shape=shape,
                t=t,
            )
            v = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, t: t, v, ..., shape=shape, t=t
            )
            au = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, v: _utils._view_float32_as_uint32(xp, v),
                au,
                ...,
                shape=shape,
                v=v,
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
        p: _utils.ShapedArray[Shape, Device, _utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        y: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c1: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c2: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c3: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c5: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        tt: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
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
        cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1_2_3_4,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3_4):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, reduce, au: (
                    (
                        _utils._cast_bool(
                            xp,
                            (reduce)
                            == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (au)
                            < (
                                xp.full(
                                    shape, 981467136, dtype=xp.uint32, device=device
                                )
                            ),
                        )
                    )
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                reduce=reduce,
                au=au,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 973414400, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, s: xp.astype(
                            (s)
                            * (
                                xp.full(
                                    shape,
                                    0.00016164756,
                                    dtype=xp.float32,
                                    device=device,
                                )
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        s=s,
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
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 976322560, dtype=xp.uint32, device=device)),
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
                        lambda shape, s: xp.astype(
                            (s)
                            * (
                                xp.full(
                                    shape,
                                    0.00021553038,
                                    dtype=xp.float32,
                                    device=device,
                                )
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        s=s,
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
                    lambda shape, s, t: xp.astype(
                        ((s) * (t))
                        * (
                            _utils.mul_add_float32(
                                xp,
                                xp.full(
                                    shape,
                                    -0.00010950473,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                                t,
                                xp.full(
                                    shape, 0.31830993, dtype=xp.float32, device=device
                                ),
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
                    t=t,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au) == (xp.full(shape, 989118464, dtype=xp.uint32, device=device)),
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
                    lambda shape, s: xp.astype(
                        (s)
                        * (
                            xp.full(
                                shape, 0.0005943776, dtype=xp.float32, device=device
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1005027328, dtype=xp.uint32, device=device)),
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
                    lambda shape, s: xp.astype(
                        (s)
                        * (
                            xp.full(
                                shape, 0.0022487645, dtype=xp.float32, device=device
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au) == (xp.full(shape, 999464960, dtype=xp.uint32, device=device)),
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
                    lambda shape, s: xp.astype(
                        (s)
                        * (
                            xp.full(
                                shape, 0.0014243127, dtype=xp.float32, device=device
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1042194432, dtype=xp.uint32, device=device)),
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
                    lambda shape, s: xp.astype(
                        (s)
                        * (xp.full(shape, 0.04891968, dtype=xp.float32, device=device)),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1045110784, dtype=xp.uint32, device=device)),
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
                    lambda shape, s: xp.astype(
                        (s)
                        * (
                            xp.full(shape, 0.062332157, dtype=xp.float32, device=device)
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    s=s,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            p = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape: xp.full(shape, 2, dtype=xp.uint64, device=device),
                p,
                ...,
                shape=shape,
            )
            c5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.13109651, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.19961715, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                shape=shape,
                tt=tt,
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.33332986, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.9999999, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                shape=shape,
                tt=tt,
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, c5, tt, c1: _utils.mul_add_float32(
                    xp, c5, (tt) * (tt), c1
                ),
                c1,
                ...,
                shape=shape,
                c5=c5,
                tt=tt,
                c1=c1,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, t, c1: (t) * (c1),
                y,
                ...,
                shape=shape,
                t=t,
                c1=c1,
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
        cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2_3_4_5,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3_4_5):
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    <= (xp.full(shape, 1056964608, dtype=xp.uint32, device=device)),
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
                cond_0_0_1_2_3_4_5,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                p = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, 6, dtype=xp.uint64, device=device),
                    p,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        <= (xp.full(shape, 1061158912, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    au=au,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    p = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, 11, dtype=xp.uint64, device=device
                        ),
                        p,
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
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    p = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, 16, dtype=xp.uint64, device=device
                        ),
                        p,
                        ...,
                        shape=shape,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, au: _utils._cast_bool(
                            xp,
                            (au)
                            == (
                                xp.full(
                                    shape, 1065353216, dtype=xp.uint32, device=device
                                )
                            ),
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        au=au,
                    )
                    if xp.any(cond_0_1_2_3):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, s: xp.astype(
                                (s)
                                * (
                                    xp.full(
                                        shape, 0.25, dtype=xp.float32, device=device
                                    )
                                ),
                                _utils._float16(xp),
                            ),
                            out,
                            ...,
                            shape=shape,
                            s=s,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, au: _utils._cast_bool(
                            xp,
                            (au)
                            == (
                                xp.full(
                                    shape, 1064378368, dtype=xp.uint32, device=device
                                )
                            ),
                        ),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        au=au,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, s: xp.astype(
                                (s)
                                * (
                                    xp.full(
                                        shape,
                                        0.24047835,
                                        dtype=xp.float32,
                                        device=device,
                                    )
                                ),
                                _utils._float16(xp),
                            ),
                            out,
                            ...,
                            shape=shape,
                            s=s,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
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

            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            c3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, p, t: _utils.mul_add_float32(
                    xp,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                    ),
                ),
                c3,
                ...,
                shape=shape,
                p=p,
                t=t,
            )
            c2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, c3, t, p: _utils.mul_add_float32(
                    xp,
                    c3,
                    t,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                    ),
                ),
                c2,
                ...,
                shape=shape,
                c3=c3,
                t=t,
                p=p,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, p, t: _utils.mul_add_float32(
                    xp,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    _utils._index_array(xp, _utils.Constant.eval(xp, device, clut), p),
                ),
                y,
                ...,
                shape=shape,
                p=p,
                t=t,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, c2, tt, y: _utils.mul_add_float32(xp, c2, tt, y),
                y,
                ...,
                shape=shape,
                c2=c2,
                tt=tt,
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
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, reduce: _utils._cast_bool(
                xp, (reduce) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            reduce=reduce,
        )
        if xp.any(cond_0_1_2_3_4):
            y = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, y: (
                    (xp.full(shape, 1.5707964, dtype=xp.float32, device=device)) - (y)
                ),
                y,
                ...,
                shape=shape,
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
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, neg: _utils._cast_bool(
                xp, (neg) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            neg=neg,
        )
        if xp.any(cond_0_1_2_3_4_5):
            y = _utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5, lambda shape, y: -(y), y, ..., shape=shape, y=y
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
            lambda shape, y: xp.astype(
                (y) * (xp.full(shape, 0.31830987, dtype=xp.float32, device=device)),
                _utils._float16(xp),
            ),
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
