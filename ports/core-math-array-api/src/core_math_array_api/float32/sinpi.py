# Correctly-rounded sine of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/sinpi/sinpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["sinpi"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[128]], utils.float64]] = (
    utils.Constant(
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


def sinpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded sine of binary32 value for angles in half-revolutions"""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = sinpi_impl(xp, shape, device, x)
    return out


def sinpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ix = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float32_as_uint32(xp, ix))
            >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
        )
        & (xp.full(shape, 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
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
            lambda shape, e: utils._cast_bool(
                xp, (e) == (xp.full(shape, 255, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, ix))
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
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
            out = utils._apply_where_with_out(
                xp, cond, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
        m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: xp.astype(
                (
                    (utils._view_float32_as_uint32(xp, ix))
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
        sgn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: xp.astype(
                utils._view_float32_as_uint32(xp, ix), xp.int32
            ),
            sgn,
            ...,
            shape=shape,
            ix=ix,
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sgn: (
                (sgn) >> (xp.full(shape, 31, dtype=xp.int32, device=device))
            ),
            sgn,
            ...,
            shape=shape,
            sgn=sgn,
        )
        m = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m, sgn: ((m) ^ (sgn)) - (sgn),
            m,
            ...,
            shape=shape,
            m=m,
            sgn=sgn,
        )
        s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (xp.full(shape, 143, dtype=xp.int32, device=device)) - (e),
            s,
            ...,
            shape=shape,
            e=e,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s: utils._cast_bool(
                xp, (s) < (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            s=s,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0):
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, s: utils._cast_bool(
                    xp, (s) < (xp.full(shape, -6, dtype=xp.int32, device=device))
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                s=s,
            )
            if xp.any(cond_0_1_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: xp.copysign(
                        xp.full(shape, 0.0, dtype=xp.float32, device=device), x
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            iq: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            iq = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, m, s: xp.astype(
                    (xp.astype(m, xp.uint32))
                    << (
                        xp.astype(
                            (-(s)) - (xp.full(shape, 1, dtype=xp.int32, device=device)),
                            xp.uint32,
                        )
                    ),
                    xp.int32,
                ),
                iq,
                ...,
                shape=shape,
                m=m,
                s=s,
            )
            iq = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, iq: (
                    (iq) & (xp.full(shape, 127, dtype=xp.int32, device=device))
                ),
                iq,
                ...,
                shape=shape,
                iq=iq,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, iq: (
                    (
                        utils._cast_bool(
                            xp,
                            (iq) == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (iq) == (xp.full(shape, 64, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                iq=iq,
            )
            if xp.any(cond_0_1_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x: xp.copysign(
                        xp.full(shape, 0.0, dtype=xp.float32, device=device), x
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, iq: xp.astype(
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(iq, xp.uint64),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                iq=iq,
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1):
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, s: utils._cast_bool(
                    xp, (s) > (xp.full(shape, 30, dtype=xp.int32, device=device))
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                s=s,
            )
            if xp.any(cond_0_1_0_1_2):
                z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, x: xp.astype(x, xp.float64),
                    z,
                    ...,
                    shape=shape,
                    x=x,
                )
                z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z: (z) * (z),
                    z2,
                    ...,
                    shape=shape,
                    z=z,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z, z2: xp.astype(
                        (z)
                        * (
                            (
                                xp.full(
                                    shape,
                                    3.141592653589793,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        shape,
                                        -5.16771278004997,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        ),
                        xp.float32,
                    ),
                    out,
                    ...,
                    shape=shape,
                    z=z,
                    z2=z2,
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        si: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        si = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s: (xp.full(shape, 25, dtype=xp.int32, device=device)) - (s),
            si,
            ...,
            shape=shape,
            s=s,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, si, m: (
                (
                    utils._cast_bool(
                        xp, (si) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        ((xp.astype(m, xp.uint32)) << (xp.astype(si, xp.uint32)))
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            si=si,
            m=m,
        )
        if xp.any(cond_0_1_2):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, x: xp.copysign(
                    xp.full(shape, 0.0, dtype=xp.float32, device=device), x
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
        k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m, s: xp.astype(
                (xp.astype(m, xp.uint32))
                << (
                    xp.astype(
                        (xp.full(shape, 31, dtype=xp.int32, device=device)) - (s),
                        xp.uint32,
                    )
                ),
                xp.int32,
            ),
            k,
            ...,
            shape=shape,
            m=m,
            s=s,
        )
        z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: xp.astype(k, xp.float64),
            z_0,
            ...,
            shape=shape,
            k=k,
        )
        z2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z_0: (z_0) * (z_0),
            z2_0,
            ...,
            shape=shape,
            z_0=z_0,
        )
        fs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fs = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2_0: (
                (xp.full(shape, 1.142904749427467e-11, dtype=xp.float64, device=device))
                + (
                    (z2_0)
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
                            (z2_0)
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
            z2_0=z2_0,
        )
        fc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fc = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2_0: (
                (
                    xp.full(
                        shape, -6.531156331319305e-23, dtype=xp.float64, device=device
                    )
                )
                + (
                    (z2_0)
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
                            (z2_0)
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
            z2_0=z2_0,
        )
        iq_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        iq_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m, s: xp.astype((m) >> (s), xp.uint32),
            iq_0,
            ...,
            shape=shape,
            m=m,
            s=s,
        )
        iq_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, iq_0: (
                ((iq_0) + (xp.full(shape, 1, dtype=xp.uint32, device=device)))
                >> (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            iq_0,
            ...,
            shape=shape,
            iq_0=iq_0,
        )
        r_is: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        r_is = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, iq_0: (
                (iq_0) & (xp.full(shape, 127, dtype=xp.uint32, device=device))
            ),
            r_is,
            ...,
            shape=shape,
            iq_0=iq_0,
        )
        ic: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ic = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, iq_0: (
                ((iq_0) + (xp.full(shape, 32, dtype=xp.uint32, device=device)))
                & (xp.full(shape, 127, dtype=xp.uint32, device=device))
            ),
            ic,
            ...,
            shape=shape,
            iq_0=iq_0,
        )
        ts: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ts = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_is: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), xp.astype(r_is, xp.uint64)
            ),
            ts,
            ...,
            shape=shape,
            r_is=r_is,
        )
        tc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tc = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ic: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), xp.astype(ic, xp.uint64)
            ),
            tc,
            ...,
            shape=shape,
            ic=ic,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ts, z2_0, fc, tc, z_0, fs: (
                ((ts) + (((ts) * (z2_0)) * (fc))) + (((tc) * (z_0)) * (fs))
            ),
            r,
            ...,
            shape=shape,
            ts=ts,
            z2_0=z2_0,
            fc=fc,
            tc=tc,
            z_0=z_0,
            fs=fs,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            out,
            ...,
            shape=shape,
            r=r,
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
    print("not all control flow returned in cr_sinpif\n", end="")
    raise RuntimeError()
