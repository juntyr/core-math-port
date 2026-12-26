# Correctly-rounded cosine of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/cospi/cospif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[128]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 0.049067674327418015, dtype=xp.float64, device=device),
            xp.full((), 0.0980171403295606, dtype=xp.float64, device=device),
            xp.full((), 0.14673047445536175, dtype=xp.float64, device=device),
            xp.full((), 0.19509032201612828, dtype=xp.float64, device=device),
            xp.full((), 0.2429801799032639, dtype=xp.float64, device=device),
            xp.full((), 0.2902846772544624, dtype=xp.float64, device=device),
            xp.full((), 0.33688985339222005, dtype=xp.float64, device=device),
            xp.full((), 0.3826834323650898, dtype=xp.float64, device=device),
            xp.full((), 0.4275550934302821, dtype=xp.float64, device=device),
            xp.full((), 0.47139673682599764, dtype=xp.float64, device=device),
            xp.full((), 0.5141027441932218, dtype=xp.float64, device=device),
            xp.full((), 0.5555702330196022, dtype=xp.float64, device=device),
            xp.full((), 0.5956993044924334, dtype=xp.float64, device=device),
            xp.full((), 0.6343932841636455, dtype=xp.float64, device=device),
            xp.full((), 0.6715589548470184, dtype=xp.float64, device=device),
            xp.full((), 0.7071067811865476, dtype=xp.float64, device=device),
            xp.full((), 0.7409511253549591, dtype=xp.float64, device=device),
            xp.full((), 0.773010453362737, dtype=xp.float64, device=device),
            xp.full((), 0.8032075314806449, dtype=xp.float64, device=device),
            xp.full((), 0.8314696123025452, dtype=xp.float64, device=device),
            xp.full((), 0.8577286100002721, dtype=xp.float64, device=device),
            xp.full((), 0.881921264348355, dtype=xp.float64, device=device),
            xp.full((), 0.9039892931234433, dtype=xp.float64, device=device),
            xp.full((), 0.9238795325112867, dtype=xp.float64, device=device),
            xp.full((), 0.9415440651830208, dtype=xp.float64, device=device),
            xp.full((), 0.9569403357322088, dtype=xp.float64, device=device),
            xp.full((), 0.970031253194544, dtype=xp.float64, device=device),
            xp.full((), 0.9807852804032304, dtype=xp.float64, device=device),
            xp.full((), 0.989176509964781, dtype=xp.float64, device=device),
            xp.full((), 0.9951847266721969, dtype=xp.float64, device=device),
            xp.full((), 0.9987954562051724, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 0.9987954562051724, dtype=xp.float64, device=device),
            xp.full((), 0.9951847266721969, dtype=xp.float64, device=device),
            xp.full((), 0.989176509964781, dtype=xp.float64, device=device),
            xp.full((), 0.9807852804032304, dtype=xp.float64, device=device),
            xp.full((), 0.970031253194544, dtype=xp.float64, device=device),
            xp.full((), 0.9569403357322088, dtype=xp.float64, device=device),
            xp.full((), 0.9415440651830208, dtype=xp.float64, device=device),
            xp.full((), 0.9238795325112867, dtype=xp.float64, device=device),
            xp.full((), 0.9039892931234433, dtype=xp.float64, device=device),
            xp.full((), 0.881921264348355, dtype=xp.float64, device=device),
            xp.full((), 0.8577286100002721, dtype=xp.float64, device=device),
            xp.full((), 0.8314696123025452, dtype=xp.float64, device=device),
            xp.full((), 0.8032075314806449, dtype=xp.float64, device=device),
            xp.full((), 0.773010453362737, dtype=xp.float64, device=device),
            xp.full((), 0.7409511253549591, dtype=xp.float64, device=device),
            xp.full((), 0.7071067811865476, dtype=xp.float64, device=device),
            xp.full((), 0.6715589548470184, dtype=xp.float64, device=device),
            xp.full((), 0.6343932841636455, dtype=xp.float64, device=device),
            xp.full((), 0.5956993044924334, dtype=xp.float64, device=device),
            xp.full((), 0.5555702330196022, dtype=xp.float64, device=device),
            xp.full((), 0.5141027441932218, dtype=xp.float64, device=device),
            xp.full((), 0.47139673682599764, dtype=xp.float64, device=device),
            xp.full((), 0.4275550934302821, dtype=xp.float64, device=device),
            xp.full((), 0.3826834323650898, dtype=xp.float64, device=device),
            xp.full((), 0.33688985339222005, dtype=xp.float64, device=device),
            xp.full((), 0.2902846772544624, dtype=xp.float64, device=device),
            xp.full((), 0.2429801799032639, dtype=xp.float64, device=device),
            xp.full((), 0.19509032201612828, dtype=xp.float64, device=device),
            xp.full((), 0.14673047445536175, dtype=xp.float64, device=device),
            xp.full((), 0.0980171403295606, dtype=xp.float64, device=device),
            xp.full((), 0.049067674327418015, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), -0.049067674327418015, dtype=xp.float64, device=device),
            xp.full((), -0.0980171403295606, dtype=xp.float64, device=device),
            xp.full((), -0.14673047445536175, dtype=xp.float64, device=device),
            xp.full((), -0.19509032201612828, dtype=xp.float64, device=device),
            xp.full((), -0.2429801799032639, dtype=xp.float64, device=device),
            xp.full((), -0.2902846772544624, dtype=xp.float64, device=device),
            xp.full((), -0.33688985339222005, dtype=xp.float64, device=device),
            xp.full((), -0.3826834323650898, dtype=xp.float64, device=device),
            xp.full((), -0.4275550934302821, dtype=xp.float64, device=device),
            xp.full((), -0.47139673682599764, dtype=xp.float64, device=device),
            xp.full((), -0.5141027441932218, dtype=xp.float64, device=device),
            xp.full((), -0.5555702330196022, dtype=xp.float64, device=device),
            xp.full((), -0.5956993044924334, dtype=xp.float64, device=device),
            xp.full((), -0.6343932841636455, dtype=xp.float64, device=device),
            xp.full((), -0.6715589548470184, dtype=xp.float64, device=device),
            xp.full((), -0.7071067811865476, dtype=xp.float64, device=device),
            xp.full((), -0.7409511253549591, dtype=xp.float64, device=device),
            xp.full((), -0.773010453362737, dtype=xp.float64, device=device),
            xp.full((), -0.8032075314806449, dtype=xp.float64, device=device),
            xp.full((), -0.8314696123025452, dtype=xp.float64, device=device),
            xp.full((), -0.8577286100002721, dtype=xp.float64, device=device),
            xp.full((), -0.881921264348355, dtype=xp.float64, device=device),
            xp.full((), -0.9039892931234433, dtype=xp.float64, device=device),
            xp.full((), -0.9238795325112867, dtype=xp.float64, device=device),
            xp.full((), -0.9415440651830208, dtype=xp.float64, device=device),
            xp.full((), -0.9569403357322088, dtype=xp.float64, device=device),
            xp.full((), -0.970031253194544, dtype=xp.float64, device=device),
            xp.full((), -0.9807852804032304, dtype=xp.float64, device=device),
            xp.full((), -0.989176509964781, dtype=xp.float64, device=device),
            xp.full((), -0.9951847266721969, dtype=xp.float64, device=device),
            xp.full((), -0.9987954562051724, dtype=xp.float64, device=device),
            xp.full((), -1.0, dtype=xp.float64, device=device),
            xp.full((), -0.9987954562051724, dtype=xp.float64, device=device),
            xp.full((), -0.9951847266721969, dtype=xp.float64, device=device),
            xp.full((), -0.989176509964781, dtype=xp.float64, device=device),
            xp.full((), -0.9807852804032304, dtype=xp.float64, device=device),
            xp.full((), -0.970031253194544, dtype=xp.float64, device=device),
            xp.full((), -0.9569403357322088, dtype=xp.float64, device=device),
            xp.full((), -0.9415440651830208, dtype=xp.float64, device=device),
            xp.full((), -0.9238795325112867, dtype=xp.float64, device=device),
            xp.full((), -0.9039892931234433, dtype=xp.float64, device=device),
            xp.full((), -0.881921264348355, dtype=xp.float64, device=device),
            xp.full((), -0.8577286100002721, dtype=xp.float64, device=device),
            xp.full((), -0.8314696123025452, dtype=xp.float64, device=device),
            xp.full((), -0.8032075314806449, dtype=xp.float64, device=device),
            xp.full((), -0.773010453362737, dtype=xp.float64, device=device),
            xp.full((), -0.7409511253549591, dtype=xp.float64, device=device),
            xp.full((), -0.7071067811865476, dtype=xp.float64, device=device),
            xp.full((), -0.6715589548470184, dtype=xp.float64, device=device),
            xp.full((), -0.6343932841636455, dtype=xp.float64, device=device),
            xp.full((), -0.5956993044924334, dtype=xp.float64, device=device),
            xp.full((), -0.5555702330196022, dtype=xp.float64, device=device),
            xp.full((), -0.5141027441932218, dtype=xp.float64, device=device),
            xp.full((), -0.47139673682599764, dtype=xp.float64, device=device),
            xp.full((), -0.4275550934302821, dtype=xp.float64, device=device),
            xp.full((), -0.3826834323650898, dtype=xp.float64, device=device),
            xp.full((), -0.33688985339222005, dtype=xp.float64, device=device),
            xp.full((), -0.2902846772544624, dtype=xp.float64, device=device),
            xp.full((), -0.2429801799032639, dtype=xp.float64, device=device),
            xp.full((), -0.19509032201612828, dtype=xp.float64, device=device),
            xp.full((), -0.14673047445536175, dtype=xp.float64, device=device),
            xp.full((), -0.0980171403295606, dtype=xp.float64, device=device),
            xp.full((), -0.049067674327418015, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def cospi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded cosine of binary32 value for angles in half-revolutions"""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cospi_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def cospi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ix = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float32_as_uint32(xp, ix))
            >> (xp.full((), 23, dtype=xp.uint32, device=device))
        )
        & (xp.full((), 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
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
            lambda e: utils._cast_bool(
                xp, (e) == (xp.full((), 255, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            e=e,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, ix))
                        << (xp.full((), 9, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), float("nan"), dtype=xp.float32, device=device),
                    out,
                    ...,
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
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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
        m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix: xp.astype(
                (
                    (utils._view_float32_as_uint32(xp, ix))
                    & (xp.full((), 8388607, dtype=xp.uint32, device=device))
                )
                | (xp.full((), 8388608, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            m,
            ...,
            ix=ix,
        )
        s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e: (xp.full((), 143, dtype=xp.int32, device=device)) - (e),
            s,
            ...,
            e=e,
        )
        p: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e: (e) - (xp.full((), 112, dtype=xp.int32, device=device)),
            p,
            ...,
            e=e,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda p: utils._cast_bool(
                xp, (p) < (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            p=p,
        )
        if xp.any(cond_0_1_2_0):
            ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                (), dtype=xp.uint32, device=device
            )
            ax = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda ix: (
                    (utils._view_float32_as_uint32(xp, ix))
                    & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
                ),
                ax,
                ...,
                ix=ix,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda ax: utils._cast_bool(
                    xp, (ax) >= (xp.full((), 1699888, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3,
                ...,
                ax=ax,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda cond_0_1_2_3: cond_0_1_2_3,
                cond_0_1_2_3_4,
                ...,
                cond_0_1_2_3=cond_0_1_2_3,
            )
            if xp.any(cond_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda x: utils.mul_add_float32(
                        xp,
                        (xp.full((), -4.934802, dtype=xp.float32, device=device)) * (x),
                        x,
                        xp.full((), 1.0, dtype=xp.float32, device=device),
                    ),
                    out,
                    ...,
                    x=x,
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
                lambda cond_0_1_2_3: ~(cond_0_1_2_3),
                cond_0_1_2_3_4_5,
                ...,
                cond_0_1_2_3=cond_0_1_2_3,
            )
            if xp.any(cond_0_1_2_3_4_5):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda x: utils.mul_add_float32(
                        xp, -(x), x, xp.full((), 1.0, dtype=xp.float32, device=device)
                    ),
                    out,
                    ...,
                    x=x,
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda p: utils._cast_bool(
                xp, (p) > (xp.full((), 31, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_0,
            ...,
            p=p,
        )
        if xp.any(cond_0_1_2_3_0):
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda p: utils._cast_bool(
                    xp, (p) > (xp.full((), 63, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_0,
                ...,
                p=p,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), 1.0, dtype=xp.float32, device=device),
                    out,
                    ...,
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

            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0,
                ...,
                r_return=r_return,
            )
            iq: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            iq = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda m, p: xp.astype(
                    (xp.astype(m, xp.uint32))
                    << (
                        xp.astype(
                            (p) - (xp.full((), 32, dtype=xp.int32, device=device)),
                            xp.uint32,
                        )
                    ),
                    xp.int32,
                ),
                iq,
                ...,
                m=m,
                p=p,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda iq: xp.astype(
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            ((iq) + (xp.full((), 32, dtype=xp.int32, device=device)))
                            & (xp.full((), 127, dtype=xp.int32, device=device)),
                            xp.uint64,
                        ),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                iq=iq,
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m, p: xp.astype(
                (xp.astype(m, xp.uint32)) << (xp.astype(p, xp.uint32)), xp.int32
            ),
            k,
            ...,
            m=m,
            p=p,
        )
        cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda k: utils._cast_bool(
                xp, (k) == (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_0_1,
            ...,
            k=k,
        )
        if xp.any(cond_0_1_2_3_4_0_1):
            iq_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            iq_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda m, p: (
                    (m) >> ((xp.full((), 32, dtype=xp.int32, device=device)) - (p))
                ),
                iq_0,
                ...,
                m=m,
                p=p,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda iq_0: xp.astype(
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            ((iq_0) + (xp.full((), 32, dtype=xp.int32, device=device)))
                            & (xp.full((), 127, dtype=xp.int32, device=device)),
                            xp.uint64,
                        ),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                iq_0=iq_0,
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp, cond_0, lambda k: xp.astype(k, xp.float64), z, ..., k=k
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond_0, lambda z: (z) * (z), z2, ..., z=z)
        fs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fs = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z2: (
                (xp.full((), 1.142904749427467e-11, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                (),
                                -2.488163196168101e-34,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2)
                            * (
                                xp.full(
                                    (),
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
            z2=z2,
        )
        fc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fc = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z2: (
                (xp.full((), -6.531156331319305e-23, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                (),
                                7.109333835435933e-46,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2)
                            * (
                                xp.full(
                                    (),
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
            z2=z2,
        )
        iq_0_1: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        iq_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m, s: xp.astype((m) >> (s), xp.uint32),
            iq_0_1,
            ...,
            m=m,
            s=s,
        )
        iq_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda iq_0_1: (
                ((iq_0_1) + (xp.full((), 1, dtype=xp.uint32, device=device)))
                >> (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            iq_0_1,
            ...,
            iq_0_1=iq_0_1,
        )
        r_is: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        r_is = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda iq_0_1: (
                (iq_0_1) & (xp.full((), 127, dtype=xp.uint32, device=device))
            ),
            r_is,
            ...,
            iq_0_1=iq_0_1,
        )
        ic: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        ic = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda iq_0_1: (
                ((iq_0_1) + (xp.full((), 32, dtype=xp.uint32, device=device)))
                & (xp.full((), 127, dtype=xp.uint32, device=device))
            ),
            ic,
            ...,
            iq_0_1=iq_0_1,
        )
        ts: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ts = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ic: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), xp.astype(ic, xp.uint64)
            ),
            ts,
            ...,
            ic=ic,
        )
        tc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tc = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda r_is: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), xp.astype(r_is, xp.uint64)
            ),
            tc,
            ...,
            r_is=r_is,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ts, z2, fc, tc, z, fs: (
                ((ts) + (((ts) * (z2)) * (fc))) - (((tc) * (z)) * (fs))
            ),
            r,
            ...,
            ts=ts,
            z2=z2,
            fc=fc,
            tc=tc,
            z=z,
            fs=fs,
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda r: xp.astype(r, xp.float32), out, ..., r=r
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
