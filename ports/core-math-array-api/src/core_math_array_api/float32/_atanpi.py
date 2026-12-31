# Correctly-rounded half-revolution arc-tangent of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanpi/atanpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atanpi"]

from .. import _utils


def atanpi[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded half-revolution arc-tangent of binary32 value."""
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
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (_utils._view_float32_as_uint32(xp, t))
            >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
        )
        & (xp.full(shape, 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    gt: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    gt = xp.astype(
        _utils._cast_bool(
            xp, (e) >= (xp.full(shape, 127, dtype=xp.int32, device=device))
        ),
        xp.int32,
    )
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
            lambda shape, e: _utils._cast_bool(
                xp, (e) > (xp.full(shape, 151, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond):
            f: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: xp.copysign(
                    xp.full(shape, 0.5, dtype=xp.float32, device=device), x
                ),
                f,
                ...,
                shape=shape,
                x=x,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, e: _utils._cast_bool(
                    xp, (e) == (xp.full(shape, 255, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                e=e,
            )
            if xp.any(cond_0):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, t: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, t))
                            << (xp.full(shape, 9, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp, cond_0, lambda shape, f: f, out, ..., shape=shape, f=f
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
                lambda shape, x: _utils._cast_bool(
                    xp,
                    (xp.abs(x))
                    >= (xp.full(shape, 2.707881e37, dtype=xp.float32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, f, x: (
                        (f)
                        - (
                            xp.copysign(
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    f=f,
                    x=x,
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

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, f, x: (
                        (f)
                        - (
                            (
                                xp.full(
                                    shape, 0.31830987, dtype=xp.float32, device=device
                                )
                            )
                            / (x)
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    f=f,
                    x=x,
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

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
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
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            z,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: _utils._cast_bool(
                xp, (e) < (xp.full(shape, 114, dtype=xp.int32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond_0_1_2):
            sx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sx = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, z: (
                    (z)
                    * (
                        xp.full(
                            shape, 0.3183098861837907, dtype=xp.float64, device=device
                        )
                    )
                ),
                sx,
                ...,
                shape=shape,
                z=z,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, e: _utils._cast_bool(
                    xp, (e) < (xp.full(shape, 102, dtype=xp.int32, device=device))
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                e=e,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, sx: xp.astype(sx, xp.float32),
                    out,
                    ...,
                    shape=shape,
                    sx=sx,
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, sx, z: xp.astype(
                    (sx)
                    - (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.3333333333333333,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (sx)
                        )
                        * ((z) * (z))
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                sx=sx,
                z=z,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
        ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ax = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: (
                (_utils._view_float32_as_uint32(xp, t))
                & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            shape=shape,
            t=t,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) == (xp.full(shape, 1067608029, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2_3):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x: (
                    (
                        xp.copysign(
                            xp.full(shape, 0.28753668, dtype=xp.float32, device=device),
                            x,
                        )
                    )
                    - (
                        xp.copysign(
                            xp.full(
                                shape, 2.7755576e-17, dtype=xp.float32, device=device
                            ),
                            x,
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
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
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) == (xp.full(shape, 1063859505, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2_3_4):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, x: (
                    (
                        xp.copysign(
                            xp.full(shape, 0.23518063, dtype=xp.float32, device=device),
                            x,
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full(
                                shape, 3.7252903e-9, dtype=xp.float32, device=device
                            ),
                            x,
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) == (xp.full(shape, 1065353216, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2_3_4_5):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x: xp.copysign(
                    xp.full(shape, 0.25, dtype=xp.float32, device=device), x
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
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
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, gt: _utils._cast_bool(
                xp, (gt) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            gt=gt,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            z = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, z: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (z)
                ),
                z,
                ...,
                shape=shape,
                z=z,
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
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4,
            ...,
            shape=shape,
            z2=z2,
        )
        z8: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z4: (z4) * (z4),
            z8,
            ...,
            shape=shape,
            z4=z4,
        )
        cn0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cn0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 0.31830988618379064, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.7250620755086127, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cn0,
            ...,
            shape=shape,
            z2=z2,
        )
        cn2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cn2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 0.5797844040060893, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.193473170705847, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cn2,
            ...,
            shape=shape,
            z2=z2,
        )
        cn4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cn4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 0.02469825010811925, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            0.0008063015432615248,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            cn4,
            ...,
            shape=shape,
            z2=z2,
        )
        cn0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
            cn0,
            ...,
            shape=shape,
            cn0=cn0,
            z4=z4,
            cn2=cn2,
        )
        cn0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
            cn0,
            ...,
            shape=shape,
            cn0=cn0,
            z8=z8,
            cn4=cn4,
        )
        cn0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cn0, z: (cn0) * (z),
            cn0,
            ...,
            shape=shape,
            cn0=cn0,
            z=z,
        )
        cd0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 2.6111830231477096, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cd0,
            ...,
            shape=shape,
            z2=z2,
        )
        cd2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 2.4918407653440666, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 1.0590480183430666, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cd2,
            ...,
            shape=shape,
            z2=z2,
        )
        cd4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 0.19415473041607811, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.012196596718179518, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cd4,
            ...,
            shape=shape,
            z2=z2,
        )
        cd0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
            cd0,
            ...,
            shape=shape,
            cd0=cd0,
            z4=z4,
            cd2=cd2,
        )
        cd4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cd4, z4: (
                (cd4)
                + (
                    (z4)
                    * (
                        xp.full(
                            shape,
                            0.00011321825378267113,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            cd4,
            ...,
            shape=shape,
            cd4=cd4,
            z4=z4,
        )
        cd0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
            cd0,
            ...,
            shape=shape,
            cd0=cd0,
            z8=z8,
            cd4=cd4,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cn0, cd0: (cn0) / (cd0),
            r,
            ...,
            shape=shape,
            cn0=cn0,
            cd0=cd0,
        )
        cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, gt: _utils._cast_bool(
                xp, (gt) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            gt=gt,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            r = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, z, r: (
                    (
                        xp.copysign(
                            xp.full(shape, 0.5, dtype=xp.float64, device=device), z
                        )
                    )
                    - (r)
                ),
                r,
                ...,
                shape=shape,
                z=z,
                r=r,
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
            lambda shape, r: xp.astype(r, xp.float32),
            out,
            ...,
            shape=shape,
            r=r,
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
