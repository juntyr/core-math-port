# Correctly-rounded tangent of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanpi/tanpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tanpi"]

from .. import _utils


def tanpi[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded tangent of binary32 value for angles in half-revolutions"""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = tanpi_impl(xp, shape, device, x)
    return out


def tanpi_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ix = x
    e: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    e = (_utils._view_float32_as_uint32(xp, ix)) & (
        xp.full(shape, 2139095040, dtype=xp.uint32, device=device)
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
                xp, (e) > (xp.full(shape, 1258291200, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, e: _utils._cast_bool(
                    xp,
                    (e) == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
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
                    lambda shape, ix: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, ix))
                            << (xp.full(shape, 9, dtype=xp.uint32, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                if xp.any(cond_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, float("nan"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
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
                    xp, cond_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
                xp,
                cond,
                lambda shape, x: xp.astype(
                    xp.copysign(
                        xp.full(shape, 0.0, dtype=xp.float64, device=device),
                        xp.astype(x, xp.float64),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                x=x,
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
        x4: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        x4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: (
                (xp.full(shape, 4.0, dtype=xp.float32, device=device)) * (x)
            ),
            x4,
            ...,
            shape=shape,
            x=x,
        )
        nx4: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        nx4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x4: xp.round(x4),
            nx4,
            ...,
            shape=shape,
            x4=x4,
        )
        dx4: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        dx4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x4, nx4: (x4) - (nx4),
            dx4,
            ...,
            shape=shape,
            x4=x4,
            nx4=nx4,
        )
        ni: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ni = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, x: xp.round(x), ni, ..., shape=shape, x=x
        )
        zf: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        zf = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, ni: (x) - (ni),
            zf,
            ...,
            shape=shape,
            x=x,
            ni=ni,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, dx4: _utils._cast_bool(
                xp, (dx4) == (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            dx4=dx4,
        )
        if xp.any(cond_0_1_2):
            k: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            k = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, x4: xp.astype(x4, xp.int32),
                k,
                ...,
                shape=shape,
                x4=x4,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, k: _utils._cast_bool(
                    xp,
                    ((k) & (xp.full(shape, 1, dtype=xp.int32, device=device)))
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                k=k,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, zf: xp.copysign(
                        xp.full(shape, 1.0, dtype=xp.float32, device=device), zf
                    ),
                    out,
                    ...,
                    shape=shape,
                    zf=zf,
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            k = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, k: (
                    (k) & (xp.full(shape, 6, dtype=xp.int32, device=device))
                ),
                k,
                ...,
                shape=shape,
                k=k,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, k: _utils._cast_bool(
                    xp, (k) == (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                k=k,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, x: xp.copysign(
                        xp.full(shape, 0.0, dtype=xp.float32, device=device), x
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, k: _utils._cast_bool(
                    xp, (k) == (xp.full(shape, 4, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                k=k,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, x: (
                        -(
                            xp.copysign(
                                xp.full(shape, 0.0, dtype=xp.float32, device=device), x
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, k: _utils._cast_bool(
                    xp, (k) == (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                k=k,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
                lambda shape: xp.full(
                    shape, float("-inf"), dtype=xp.float32, device=device
                ),
                out,
                ...,
                shape=shape,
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
        ix = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, zf: zf, ix, ..., shape=shape, zf=zf
        )
        a: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        a = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: (
                (_utils._view_float32_as_uint32(xp, ix))
                & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
            ),
            a,
            ...,
            shape=shape,
            ix=ix,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, a: _utils._cast_bool(
                xp, (a) == (xp.full(shape, 1049835522, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            a=a,
        )
        if xp.any(cond_0_1_2_3):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, zf: (
                    (
                        xp.copysign(
                            xp.full(shape, 1.2687947, dtype=xp.float32, device=device),
                            zf,
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full(
                                shape, 2.9802322e-8, dtype=xp.float32, device=device
                            ),
                            zf,
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                zf=zf,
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
            lambda shape, a: _utils._cast_bool(
                xp, (a) == (xp.full(shape, 955410053, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            a=a,
        )
        if xp.any(cond_0_1_2_3_4):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, zf: (
                    (
                        xp.copysign(
                            xp.full(
                                shape, 0.00036312273, dtype=xp.float32, device=device
                            ),
                            zf,
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full(
                                shape, 7.275958e-12, dtype=xp.float32, device=device
                            ),
                            zf,
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                zf=zf,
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
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zf: xp.astype(zf, xp.float64),
            z,
            ...,
            shape=shape,
            zf=zf,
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
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, z2, z4: (
                (
                    ((z) - ((z) * (z2)))
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.7853981633974484,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        shape,
                                        -0.2805387264887832,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z4)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        0.02201158908691473,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            shape,
                                            -0.00023103959012326923,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
                / (
                    (
                        (
                            (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        shape,
                                        -0.6470611340915767,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z4)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        0.0973140255480054,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            shape,
                                            -0.0032269805489163333,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                    * ((xp.full(shape, 0.25, dtype=xp.float64, device=device)) - (z2))
                )
            ),
            r,
            ...,
            shape=shape,
            z=z,
            z2=z2,
            z4=z4,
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
