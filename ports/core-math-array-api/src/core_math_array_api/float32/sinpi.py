# Correctly-rounded sine of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/sinpi/sinpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[128]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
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
            xp.full((), 1, dtype=xp.float64, device=device),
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
            xp.full((), 0, dtype=xp.float64, device=device),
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
            xp.full((), -1, dtype=xp.float64, device=device),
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


def sinpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded sine of binary32 value for angles in half-revolutions"""
    xp = utils.array_namespace(x)
    device = x.device
    out = sinpi_impl(xp, device, x)
    return out


def sinpi_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond):
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda e: utils._cast_bool(
                    xp, (e) == (xp.full((), 255, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                e=e,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ix: utils._cast_bool(
                            xp,
                            (
                                (utils._view_float32_as_uint32(xp, ix))
                                << (xp.full((), 9, dtype=xp.uint32, device=device))
                            )
                            == (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        ix=ix,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full(
                                    (), float("nan"), dtype=xp.float32, device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (),
                                        float("nan"),
                                        dtype=xp.float32,
                                        device=device,
                                    )

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1,
                                    ...,
                                )

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda x: (x) + (x), out, ..., x=x
                    )
                    if True:  # scope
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond,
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
        sgn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond,
            lambda ix: xp.astype(utils._view_float32_as_uint32(xp, ix), xp.int32),
            sgn,
            ...,
            ix=ix,
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond,
            lambda sgn: (sgn) >> (xp.full((), 31, dtype=xp.int32, device=device)),
            sgn,
            ...,
            sgn=sgn,
        )
        m = utils._apply_where_with_out(
            xp, cond, lambda m, sgn: ((m) ^ (sgn)) - (sgn), m, ..., m=m, sgn=sgn
        )
        s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda e: (xp.full((), 143, dtype=xp.int32, device=device)) - (e),
            s,
            ...,
            e=e,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda s: utils._cast_bool(
                    xp, (s) < (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                s=s,
            )
            if True:  # scope
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_0,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda s: utils._cast_bool(
                                xp,
                                (s) < (xp.full((), -6, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_2,
                            ...,
                            s=s,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda x: xp.copysign(
                                        xp.full((), 0, dtype=xp.float32, device=device),
                                        x,
                                    ),
                                    out,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2,
                                        ...,
                                    )

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    iq: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    iq = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda m, s: xp.astype(
                            (xp.astype(m, xp.uint32))
                            << (
                                xp.astype(
                                    (-(s))
                                    - (xp.full((), 1, dtype=xp.int32, device=device)),
                                    xp.uint32,
                                )
                            ),
                            xp.int32,
                        ),
                        iq,
                        ...,
                        m=m,
                        s=s,
                    )
                    iq = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda iq: (
                            (iq) & (xp.full((), 127, dtype=xp.int32, device=device))
                        ),
                        iq,
                        ...,
                        iq=iq,
                    )
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda iq: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (iq)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                                | (
                                    utils._cast_bool(
                                        xp,
                                        (iq)
                                        == (
                                            xp.full(
                                                (), 64, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_1_2_0,
                            ...,
                            iq=iq,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: xp.copysign(
                                        xp.full((), 0, dtype=xp.float32, device=device),
                                        x,
                                    ),
                                    out,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0,
                                        ...,
                                    )

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda iq: xp.astype(
                                (utils.Constant.eval(xp, device, lut_0_1))[
                                    xp.astype(iq, xp.uint64)
                                ],
                                xp.float32,
                            ),
                            out,
                            ...,
                            iq=iq,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_0,
                                ...,
                            )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_0_1,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0_1):
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda s: utils._cast_bool(
                                xp,
                                (s) > (xp.full((), 30, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            s=s,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            z: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda x: xp.astype(x, xp.float64),
                                z,
                                ...,
                                x=x,
                            )
                            z2: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z2 = utils._apply_where_with_out(
                                xp, cond_0_1_2_0_1, lambda z: (z) * (z), z2, ..., z=z
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda z, z2: xp.astype(
                                        (z)
                                        * (
                                            (
                                                xp.full(
                                                    (),
                                                    3.141592653589793,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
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
                                    z=z,
                                    z2=z2,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1,
                                        ...,
                                    )

                        cond_0_1_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda cond_0_1_0_1, r_return: (
                                (cond_0_1_0_1) & (~(r_return))
                            ),
                            cond_0_1_0_1,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
                            r_return=r_return,
                        )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

        si: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        si = utils._apply_where_with_out(
            xp,
            cond,
            lambda s: (xp.full((), 25, dtype=xp.int32, device=device)) - (s),
            si,
            ...,
            s=s,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda si, m: (
                    (
                        utils._cast_bool(
                            xp, (si) >= (xp.full((), 0, dtype=xp.int32, device=device))
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            ((xp.astype(m, xp.uint32)) << (xp.astype(si, xp.uint32)))
                            == (xp.full((), 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                si=si,
                m=m,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x: xp.copysign(
                            xp.full((), 0, dtype=xp.float32, device=device), x
                        ),
                        out,
                        ...,
                        x=x,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond,
            lambda m, s: xp.astype(
                (xp.astype(m, xp.uint32))
                << (
                    xp.astype(
                        (xp.full((), 31, dtype=xp.int32, device=device)) - (s),
                        xp.uint32,
                    )
                ),
                xp.int32,
            ),
            k,
            ...,
            m=m,
            s=s,
        )
        z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z_0 = utils._apply_where_with_out(
            xp, cond, lambda k: xp.astype(k, xp.float64), z_0, ..., k=k
        )
        z2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2_0 = utils._apply_where_with_out(
            xp, cond, lambda z_0: (z_0) * (z_0), z2_0, ..., z_0=z_0
        )
        fs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fs = utils._apply_where_with_out(
            xp,
            cond,
            lambda z2_0: (
                (
                    xp.full(
                        (),
                        0.00000000001142904749427467,
                        dtype=xp.float64,
                        device=device,
                    )
                )
                + (
                    (z2_0)
                    * (
                        (
                            xp.full(
                                (),
                                -0.0000000000000000000000000000000002488163196168101,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2_0)
                            * (
                                xp.full(
                                    (),
                                    0.000000000000000000000000000000000000000000000000000000001625023320396236,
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
            z2_0=z2_0,
        )
        fc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fc = utils._apply_where_with_out(
            xp,
            cond,
            lambda z2_0: (
                (
                    xp.full(
                        (),
                        -0.00000000000000000000006531156331319305,
                        dtype=xp.float64,
                        device=device,
                    )
                )
                + (
                    (z2_0)
                    * (
                        (
                            xp.full(
                                (),
                                0.0000000000000000000000000000000000000000000007109333835435933,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2_0)
                            * (
                                xp.full(
                                    (),
                                    -0.0000000000000000000000000000000000000000000000000000000000000000000030954114513195225,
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
            z2_0=z2_0,
        )
        iq_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        iq_0 = utils._apply_where_with_out(
            xp, cond, lambda m, s: xp.astype((m) >> (s), xp.uint32), iq_0, ..., m=m, s=s
        )
        iq_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda iq_0: (
                ((iq_0) + (xp.full((), 1, dtype=xp.uint32, device=device)))
                >> (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            iq_0,
            ...,
            iq_0=iq_0,
        )
        r_is: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        r_is = utils._apply_where_with_out(
            xp,
            cond,
            lambda iq_0: (iq_0) & (xp.full((), 127, dtype=xp.uint32, device=device)),
            r_is,
            ...,
            iq_0=iq_0,
        )
        ic: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        ic = utils._apply_where_with_out(
            xp,
            cond,
            lambda iq_0: (
                ((iq_0) + (xp.full((), 32, dtype=xp.uint32, device=device)))
                & (xp.full((), 127, dtype=xp.uint32, device=device))
            ),
            ic,
            ...,
            iq_0=iq_0,
        )
        ts: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ts = utils._apply_where_with_out(
            xp,
            cond,
            lambda r_is: (utils.Constant.eval(xp, device, lut_0_1))[
                xp.astype(r_is, xp.uint64)
            ],
            ts,
            ...,
            r_is=r_is,
        )
        tc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tc = utils._apply_where_with_out(
            xp,
            cond,
            lambda ic: (utils.Constant.eval(xp, device, lut_0_1))[
                xp.astype(ic, xp.uint64)
            ],
            tc,
            ...,
            ic=ic,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda ts, z2_0, fc, tc, z_0, fs: (
                ((ts) + (((ts) * (z2_0)) * (fc))) + (((tc) * (z_0)) * (fs))
            ),
            r,
            ...,
            ts=ts,
            z2_0=z2_0,
            fc=fc,
            tc=tc,
            z_0=z_0,
            fs=fs,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda r: xp.astype(r, xp.float32), out, ..., r=r
            )
            if True:  # scope
                r_return = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                )

        if True:  # scope
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )
