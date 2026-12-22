# Correctly-rounded half-revolution arc-cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/acospi/acospif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def acospi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded half-revolution arc-cosine function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = acospi_impl(xp, device, x)
    return out


def acospi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    az: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    az = xp.astype(ax, xp.float64)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float32_as_uint32(xp, t))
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
                    xp, (e) >= (xp.full((), 127, dtype=xp.int32, device=device))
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
                        lambda x: utils._cast_bool(
                            xp, (x) == (xp.full((), 1, dtype=xp.float32, device=device))
                        ),
                        cond_0_1,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full((), 0, dtype=xp.float32, device=device),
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
                                    return out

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
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (x) == (xp.full((), -1, dtype=xp.float32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full((), 1, dtype=xp.float32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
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
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda e, t: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (e)
                                    == (
                                        xp.full((), 255, dtype=xp.int32, device=device)
                                    ),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float32_as_uint32(xp, t))
                                        << (
                                            xp.full(
                                                (), 9, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                )
                            )
                        ),
                        cond_0_1_0_1,
                        ...,
                        e=e,
                        t=t,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1, lambda x: (x) + (x), out, ..., x=x
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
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
                        xp,
                        cond_0,
                        lambda: xp.full(
                            (), float("nan"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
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

        s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda e: (xp.full((), 146, dtype=xp.int32, device=device)) - (e),
            s,
            ...,
            e=e,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp, cond, lambda: xp.full((), 0, dtype=xp.int32, device=device), i, ...
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda s: utils._cast_bool(
                    xp, (s) < (xp.full((), 32, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                s=s,
            )
            if xp.any(cond_0_0):
                i = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda t, s: xp.astype(
                        (
                            (
                                (utils._view_float32_as_uint32(xp, t))
                                & (xp.full((), 8388607, dtype=xp.uint32, device=device))
                            )
                            | (xp.full((), 8388608, dtype=xp.uint32, device=device))
                        )
                        >> (xp.astype(s, xp.uint32)),
                        xp.int32,
                    ),
                    i,
                    ...,
                    t=t,
                    s=s,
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

        ch: utils.ShapedArray[
            tuple[typing.Literal[16], typing.Literal[8]], Device, utils.float64
        ]
        ch = xp.stack(
            [
                xp.stack(
                    [
                        xp.full(
                            (), 0.31830988618379064, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.05305164769736625, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.023873241441162645, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.014210265648377423, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00967069454939692, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.007127294943345352, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0054123088854984595, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0054941925043860435, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999999998995076, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06830988526542055, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.028345020403629382, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.016167029449478044, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.01070943653063092, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.007652978565306432, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.005335533266464206, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0026333050557125395, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999999952078344, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06830986073948833, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.028344464767354173, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.016159946510885016, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.010654488243861775, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.007393236218625197, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.004642228742710111, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.001826894552556536, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999999483623414, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06830969111395047, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.02834181593211837, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.01613681384471718, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.010532431562201716, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.007004045811776552, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00394774332469213, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00129186689983247, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 0.499999972035478, dtype=xp.float64, device=device),
                        xp.full(
                            (), -0.0683090629285235, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.028334370301561714, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.016087593321521987, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.010336417923139498, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0065337733449434485, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.003318343434143512, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0009293620753800756, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4999998982483317, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06830742580615927, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.02831876408813582, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.01600473147816068, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.010071756089994829, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.006025242185043103, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.002774074164502572, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0006790543452815604, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999971401979315, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06830400771647019, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.028291536785706447, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.01588402406007313, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00975009246422934, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.005509998564443676, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.002314724387438669, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0005032260093581129, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4999993288811753, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06829787058456117, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.02824956969145477, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.015724378671429857, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.009385225179622859, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.005008988611530038, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.001932016650266531, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0003777698015384437, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999862054189037, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06828798201035122, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.028190346834476125, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.015527129485538686, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.008990643644453681, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.004534905112928049, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0016152454388246105, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00028696596361868227, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999743715562245, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0682732854890257, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.028112062536902023, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.01529527652877646, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.008578305783998557, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00409455631822447, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.001353776823971926, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00022037480993851409, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999560172579033, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06825275950876084, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.02801362144639405, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.01503281810632914, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.008158178849581539, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0036907838870853128, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0011380495632999778, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00017094592147442263, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49999291770384074, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06822546192844604, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.027894574076084967, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.014744230356412454, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.007738204747834519, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.003323878775111286, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0009598741584255129, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00013384370789719762, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.49998917500047757, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06819055970415733, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.027755020451573003, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.014434092971678629, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0073244756411289, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0029925745075133816, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00081241793688122, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00010570399192569352, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4999841558466798, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06814734587118984, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.027595503682921574, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.014106838410046394, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.006921494448252957, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0026947204203676355, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0006900639292580665, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00008415513850335474, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4999776401448277, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06809524636661032, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0274169066792878, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.013766596827913393, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.006532451900726738, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0024277253159630096, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0005882324316513122, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00006750456758710982, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4999694101123286, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.06803381928269747, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.027220359059896233, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.013417110954495652, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.006159485915362247, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.002188841583759408, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0005032052395692806, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00005453042765077486, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
            ],
            axis=0,
        )
        c: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
        c = utils._index_flat(xp, ch, xp.astype(i, xp.uint64))
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp, cond, lambda z2: (z2) * (z2), z4, ..., z2=z2
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i: utils._cast_bool(
                    xp, (i) == (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1,
                ...,
                i=i,
            )
            if True:  # scope
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2):
                    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c, z2: (
                            (utils._index_flat(xp, c, 0))
                            + ((z2) * (utils._index_flat(xp, c, 1)))
                        ),
                        c0,
                        ...,
                        c=c,
                        z2=z2,
                    )
                    c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c, z2: (
                            (utils._index_flat(xp, c, 2))
                            + ((z2) * (utils._index_flat(xp, c, 3)))
                        ),
                        c2,
                        ...,
                        c=c,
                        z2=z2,
                    )
                    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c, z2: (
                            (utils._index_flat(xp, c, 4))
                            + ((z2) * (utils._index_flat(xp, c, 5)))
                        ),
                        c4,
                        ...,
                        c=c,
                        z2=z2,
                    )
                    c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c, z2: (
                            (utils._index_flat(xp, c, 6))
                            + ((z2) * (utils._index_flat(xp, c, 7)))
                        ),
                        c6,
                        ...,
                        c=c,
                        z2=z2,
                    )
                    c0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c0, c2, z4: (c0) + ((c2) * (z4)),
                        c0,
                        ...,
                        c0=c0,
                        c2=c2,
                        z4=z4,
                    )
                    c4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c4, c6, z4: (c4) + ((c6) * (z4)),
                        c4,
                        ...,
                        c4=c4,
                        c6=c6,
                        z4=z4,
                    )
                    c0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c4, z4, c0: utils.mul_add_float64(
                            xp, (c4) * (z4), z4, c0
                        ),
                        c0,
                        ...,
                        c4=c4,
                        z4=z4,
                        c0=c0,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda z, c0: xp.astype(
                                (xp.full((), 0.5, dtype=xp.float64, device=device))
                                - ((z) * (c0)),
                                xp.float32,
                            ),
                            out,
                            ...,
                            z=z,
                            c0=c0,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_0_1_2,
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
                cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1_2_3,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3):
                    f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    f = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda az: xp.sqrt(
                            (xp.full((), 1, dtype=xp.float64, device=device)) - (az)
                        ),
                        f,
                        ...,
                        az=az,
                    )
                    c0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c, az: (
                            (utils._index_flat(xp, c, 0))
                            + ((az) * (utils._index_flat(xp, c, 1)))
                        ),
                        c0_0,
                        ...,
                        c=c,
                        az=az,
                    )
                    c2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c, az: (
                            (utils._index_flat(xp, c, 2))
                            + ((az) * (utils._index_flat(xp, c, 3)))
                        ),
                        c2_0,
                        ...,
                        c=c,
                        az=az,
                    )
                    c4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c4_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c, az: (
                            (utils._index_flat(xp, c, 4))
                            + ((az) * (utils._index_flat(xp, c, 5)))
                        ),
                        c4_0,
                        ...,
                        c=c,
                        az=az,
                    )
                    c6_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    c6_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c, az: (
                            (utils._index_flat(xp, c, 6))
                            + ((az) * (utils._index_flat(xp, c, 7)))
                        ),
                        c6_0,
                        ...,
                        c=c,
                        az=az,
                    )
                    c0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c0_0, c2_0, z2: (c0_0) + ((c2_0) * (z2)),
                        c0_0,
                        ...,
                        c0_0=c0_0,
                        c2_0=c2_0,
                        z2=z2,
                    )
                    c4_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c4_0, c6_0, z2: (c4_0) + ((c6_0) * (z2)),
                        c4_0,
                        ...,
                        c4_0=c4_0,
                        c6_0=c6_0,
                        z2=z2,
                    )
                    c0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c0_0, c4_0, z4: (c0_0) + ((c4_0) * (z4)),
                        c0_0,
                        ...,
                        c0_0=c0_0,
                        c4_0=c4_0,
                        z4=z4,
                    )
                    o: utils.ShapedArray[
                        tuple[typing.Literal[2]], Device, utils.float64
                    ]
                    o = xp.stack(
                        [
                            xp.full((), 0, dtype=xp.float64, device=device),
                            xp.full((), 1, dtype=xp.float64, device=device),
                        ],
                        axis=0,
                    )
                    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda o, t, c0_0, f, x: (
                            (
                                utils._index_flat(
                                    xp,
                                    o,
                                    xp.astype(
                                        (utils._view_float32_as_uint32(xp, t))
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                            + ((c0_0) * (xp.copysign(f, xp.astype(x, xp.float64))))
                        ),
                        r,
                        ...,
                        o=o,
                        t=t,
                        c0_0=c0_0,
                        f=f,
                        x=x,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda r: xp.astype(r, xp.float32),
                            out,
                            ...,
                            r=r,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_0_1_2_3,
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
