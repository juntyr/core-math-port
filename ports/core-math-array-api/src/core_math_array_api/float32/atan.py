# Correctly-rounded arc-tangent of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atan/atanf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def atan[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arc-tangent of binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = atan_impl(xp, device, x)
    return out


def atan_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    pi2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    pi2 = xp.full((), 1.5707963267948966, dtype=xp.float64, device=device)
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
        utils.int32,
    )
    gt: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    gt = xp.astype(
        utils._cast_bool(xp, (e) >= (xp.full((), 127, dtype=xp.int32, device=device))),
        utils.uint32,
    )
    ta: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ta = (utils._view_float32_as_uint32(xp, t)) & (
        xp.full((), 2147483647, dtype=xp.uint32, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (ta) >= (xp.full((), 1282409752, dtype=xp.uint32, device=device))
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ta: utils._cast_bool(
                        xp,
                        (ta)
                        > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    cond_0,
                    ...,
                    ta=ta,
                )
                if xp.any(cond_0):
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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

            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda pi2, x: xp.astype(
                        xp.copysign(pi2, xp.astype(x, utils.float64)), utils.float32
                    ),
                    out,
                    ...,
                    pi2=pi2,
                    x=x,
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp, (e) < (xp.full((), 114, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1):
            if True:  # scope
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda e: utils._cast_bool(
                        xp, (e) < (xp.full((), 102, dtype=xp.int32, device=device))
                    ),
                    cond_0_0,
                    ...,
                    e=e,
                )
                if xp.any(cond_0_0):
                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda t: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float32_as_uint32(xp, t))
                                    << (xp.full((), 1, dtype=xp.uint32, device=device))
                                )
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            ),
                            cond_0_1_0,
                            ...,
                            t=t,
                        )
                        if xp.any(cond_0_1_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_0, lambda x: x, out, ..., x=x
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

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                            cond_0_0,
                            ...,
                            cond_0_0=cond_0_0,
                            r_return=r_return,
                        )

                    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    res = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: utils.mul_add_float32(xp, -(x), xp.abs(x), x),
                        res,
                        ...,
                        x=x,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_0, lambda res: res, out, ..., res=res
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0,
                                ...,
                            )

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                    cond_0_1,
                    ...,
                    cond_0_1=cond_0_1,
                    r_return=r_return,
                )

            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda x: utils.mul_add_float32(
                        xp,
                        (xp.full((), -0.33333334, dtype=xp.float32, device=device))
                        * (x),
                        (x) * (x),
                        x,
                    ),
                    out,
                    ...,
                    x=x,
                )
                if True:  # scope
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

    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, utils.float64)
    if True:  # scope
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(
            xp, (gt) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2):
            z = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda z: (xp.full((), 1, dtype=xp.float64, device=device)) / (z),
                z,
                ...,
                z=z,
            )

    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z8 = (z4) * (z4)
    cn: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    cn = xp.stack(
        [
            xp.full((), 0.33000489885804146, dtype=xp.float64, device=device),
            xp.full((), 0.8269936260181494, dtype=xp.float64, device=device),
            xp.full((), 0.7536692267812706, dtype=xp.float64, device=device),
            xp.full((), 0.3041250206581639, dtype=xp.float64, device=device),
            xp.full((), 0.052585465033265374, dtype=xp.float64, device=device),
            xp.full((), 0.0030928116297212196, dtype=xp.float64, device=device),
            xp.full((), 0.000026680447001914062, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    cd: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    cd = xp.stack(
        [
            xp.full((), 0.3300048988580414, dtype=xp.float64, device=device),
            xp.full((), 0.9369952589708292, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.4972028591750377, dtype=xp.float64, device=device),
            xp.full((), 0.1155090060414157, dtype=xp.float64, device=device),
            xp.full((), 0.0109022453539874, dtype=xp.float64, device=device),
            xp.full((), 0.00027322693677761577, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cn0 = ((cn)[0]) + ((z2) * ((cn)[1]))
    cn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cn2 = ((cn)[2]) + ((z2) * ((cn)[3]))
    cn4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cn4 = ((cn)[4]) + ((z2) * ((cn)[5]))
    cn6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cn6 = (cn)[6]
    cn0 = (cn0) + ((z4) * (cn2))
    cn4 = (cn4) + ((z4) * (cn6))
    cn0 = (cn0) + ((z8) * (cn4))
    cn0 = (cn0) * (z)
    cd0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cd0 = ((cd)[0]) + ((z2) * ((cd)[1]))
    cd2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cd2 = ((cd)[2]) + ((z2) * ((cd)[3]))
    cd4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cd4 = ((cd)[4]) + ((z2) * ((cd)[5]))
    cd6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cd6 = (cd)[6]
    cd0 = (cd0) + ((z4) * (cd2))
    cd4 = (cd4) + ((z4) * (cd6))
    cd0 = (cd0) + ((z8) * (cd4))
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = (cn0) / (cd0)
    if True:  # scope
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._cast_bool(
            xp, (gt) == (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2_3):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda r: xp.astype(r, utils.float32),
                    out,
                    ...,
                    r=r,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3,
                        ...,
                    )

    r = (
        (
            xp.copysign(
                xp.full((), 0.008296326794896619, dtype=xp.float64, device=device), z
            )
        )
        - (r)
    ) + (xp.copysign(xp.full((), 1.5625, dtype=xp.float64, device=device), z))
    if True:  # scope
        out = xp.astype(r, utils.float32)
        return out

    return out
