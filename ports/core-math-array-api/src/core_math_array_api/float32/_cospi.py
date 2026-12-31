# Correctly-rounded cosine of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/cospi/cospif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cospi"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[128]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, -0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, -0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, -0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, -0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, -0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, -0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, -0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, -0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, -0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, -0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, -0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, -0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, -0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, -0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, -0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, -0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, -0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, -0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, -0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, -0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, -0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, -0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, -0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, -0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, -0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, -0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, -0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, -0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, -0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, -0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, -0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, -0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, -0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, -0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, -0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, -0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, -0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, -0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, -0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, -0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, -0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, -0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, -0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, -0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, -0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, -0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, -0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, -0.049067674327418015, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def cospi[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded cosine of binary32 value for angles in half-revolutions"""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cospi_impl(xp, shape, device, x)
    return out


def cospi_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
    e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (_utils._view_float32_as_uint32(xp, ix))
            >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
        )
        & (xp.full(shape, 255, dtype=xp.uint32, device=device)),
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
                xp, (e) == (xp.full(shape, 255, dtype=xp.int32, device=device))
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
                lambda shape, ix: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float32_as_uint32(xp, ix))
                        << (xp.full(shape, 9, dtype=xp.uint32, device=device))
                    )
                    == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ix=ix,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
        m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        m = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: xp.astype(
                (
                    (_utils._view_float32_as_uint32(xp, ix))
                    & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
                )
                | (xp.full(shape, 8388608, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            m,
            ...,
            shape=shape,
            ix=ix,
        )
        s: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (xp.full(shape, 143, dtype=xp.int32, device=device)) - (e),
            s,
            ...,
            shape=shape,
            e=e,
        )
        p: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        p = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (e) - (xp.full(shape, 112, dtype=xp.int32, device=device)),
            p,
            ...,
            shape=shape,
            e=e,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p: _utils._cast_bool(
                xp, (p) < (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            p=p,
        )
        if xp.any(cond_0_1):
            ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            ax = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ix: (
                    (_utils._view_float32_as_uint32(xp, ix))
                    & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
                ),
                ax,
                ...,
                shape=shape,
                ix=ix,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) >= (xp.full(shape, 1699888, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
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
                    lambda shape, x: _utils.mul_add_float32(
                        xp,
                        (xp.full(shape, -4.934802, dtype=xp.float32, device=device))
                        * (x),
                        x,
                        xp.full(shape, 1.0, dtype=xp.float32, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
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
                    lambda shape, x: _utils.mul_add_float32(
                        xp,
                        -(x),
                        x,
                        xp.full(shape, 1.0, dtype=xp.float32, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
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
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p: _utils._cast_bool(
                xp, (p) > (xp.full(shape, 31, dtype=xp.int32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            p=p,
        )
        if xp.any(cond_0_1_2):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, p: _utils._cast_bool(
                    xp, (p) > (xp.full(shape, 63, dtype=xp.int32, device=device))
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                p=p,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, 1.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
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
            iq: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            iq = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, m, p: xp.astype(
                    (xp.astype(m, xp.uint32))
                    << (
                        xp.astype(
                            (p) - (xp.full(shape, 32, dtype=xp.int32, device=device)),
                            xp.uint32,
                        )
                    ),
                    xp.int32,
                ),
                iq,
                ...,
                shape=shape,
                m=m,
                p=p,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, iq: xp.astype(
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            ((iq) + (xp.full(shape, 32, dtype=xp.int32, device=device)))
                            & (xp.full(shape, 127, dtype=xp.int32, device=device)),
                            xp.uint64,
                        ),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                iq=iq,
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
        k: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        k = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m, p: xp.astype(
                (xp.astype(m, xp.uint32)) << (xp.astype(p, xp.uint32)), xp.int32
            ),
            k,
            ...,
            shape=shape,
            m=m,
            p=p,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: _utils._cast_bool(
                xp, (k) == (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            k=k,
        )
        if xp.any(cond_0_1_2_3):
            iq_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            iq_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, m, p: (
                    (m) >> ((xp.full(shape, 32, dtype=xp.int32, device=device)) - (p))
                ),
                iq_0,
                ...,
                shape=shape,
                m=m,
                p=p,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, iq_0: xp.astype(
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            (
                                (iq_0)
                                + (xp.full(shape, 32, dtype=xp.int32, device=device))
                            )
                            & (xp.full(shape, 127, dtype=xp.int32, device=device)),
                            xp.uint64,
                        ),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                iq_0=iq_0,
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
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: xp.astype(k, xp.float64),
            z,
            ...,
            shape=shape,
            k=k,
        )
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        fs: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fs = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (xp.full(shape, 1.142904749427467e-11, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                shape,
                                -2.488163196168101e-34,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2)
                            * (
                                xp.full(
                                    shape,
                                    1.625023320396236e-57,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            fs,
            ...,
            shape=shape,
            z2=z2,
        )
        fc: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fc = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (
                (
                    xp.full(
                        shape, -6.531156331319305e-23, dtype=xp.float64, device=device
                    )
                )
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                shape,
                                7.109333835435933e-46,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2)
                            * (
                                xp.full(
                                    shape,
                                    -3.0954114513195225e-69,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            fc,
            ...,
            shape=shape,
            z2=z2,
        )
        iq_0_1: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        iq_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m, s: xp.astype((m) >> (s), xp.uint32),
            iq_0_1,
            ...,
            shape=shape,
            m=m,
            s=s,
        )
        iq_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, iq_0_1: (
                ((iq_0_1) + (xp.full(shape, 1, dtype=xp.uint32, device=device)))
                >> (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            iq_0_1,
            ...,
            shape=shape,
            iq_0_1=iq_0_1,
        )
        r_is: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        r_is = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, iq_0_1: (
                (iq_0_1) & (xp.full(shape, 127, dtype=xp.uint32, device=device))
            ),
            r_is,
            ...,
            shape=shape,
            iq_0_1=iq_0_1,
        )
        ic: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ic = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, iq_0_1: (
                ((iq_0_1) + (xp.full(shape, 32, dtype=xp.uint32, device=device)))
                & (xp.full(shape, 127, dtype=xp.uint32, device=device))
            ),
            ic,
            ...,
            shape=shape,
            iq_0_1=iq_0_1,
        )
        ts: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ts = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ic: _utils._index_array(
                xp, _utils.Constant.eval(xp, device, clut), xp.astype(ic, xp.uint64)
            ),
            ts,
            ...,
            shape=shape,
            ic=ic,
        )
        tc: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tc = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_is: _utils._index_array(
                xp, _utils.Constant.eval(xp, device, clut), xp.astype(r_is, xp.uint64)
            ),
            tc,
            ...,
            shape=shape,
            r_is=r_is,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ts, z2, fc, tc, z, fs: (
                ((ts) + (((ts) * (z2)) * (fc))) - (((tc) * (z)) * (fs))
            ),
            r,
            ...,
            shape=shape,
            ts=ts,
            z2=z2,
            fc=fc,
            tc=tc,
            z=z,
            fs=fs,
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
