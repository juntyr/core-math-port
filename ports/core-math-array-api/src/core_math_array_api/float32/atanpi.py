# Correctly-rounded half-revolution arc-tangent of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanpi/atanpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def atanpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded half-revolution arc-tangent of binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = atanpi_impl(xp, device, x)
    return out


def atanpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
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
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (e) > (xp.full((), 151, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            f: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            f = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: xp.copysign(
                    xp.full((), 0.5, dtype=xp.float32, device=device), x
                ),
                f,
                ...,
                x=x,
            )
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
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda t: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float32_as_uint32(xp, t))
                                    << (xp.full((), 9, dtype=xp.uint32, device=device))
                                )
                                != (xp.full((), 0, dtype=xp.uint32, device=device)),
                            ),
                            cond_0_1,
                            ...,
                            t=t,
                        )
                        if xp.any(cond_0_1):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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
                        out = utils._apply_where_with_out(
                            xp, cond_0, lambda f: f, out, ..., f=f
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
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda x: utils._cast_bool(
                        xp,
                        (xp.abs(x))
                        >= (
                            xp.full(
                                (),
                                27078810000000000000000000000000000000,
                                dtype=xp.float32,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_0,
                    ...,
                    x=x,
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
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda f, x: (
                                    (f)
                                    - (
                                        xp.copysign(
                                            xp.full(
                                                (),
                                                0.000000014901161,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                out,
                                ...,
                                f=f,
                                x=x,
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
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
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
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda f, x: (
                                    (f)
                                    - (
                                        (
                                            xp.full(
                                                (),
                                                0.31830987,
                                                dtype=xp.float32,
                                                device=device,
                                            )
                                        )
                                        / (x)
                                    )
                                ),
                                out,
                                ...,
                                f=f,
                                x=x,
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

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda cond, r_return: (cond) & (~(r_return)),
                        cond,
                        ...,
                        cond=cond,
                        r_return=r_return,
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
            xp, (e) < (xp.full((), 114, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2):
            sx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            sx = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda z: (
                    (z)
                    * (xp.full((), 0.3183098861837907, dtype=xp.float64, device=device))
                ),
                sx,
                ...,
                z=z,
            )
            if True:  # scope
                cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda e: utils._cast_bool(
                        xp, (e) < (xp.full((), 102, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1,
                    ...,
                    e=e,
                )
                if xp.any(cond_0_0_1):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda sx: xp.astype(sx, utils.float32),
                            out,
                            ...,
                            sx=sx,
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1,
                                ...,
                            )

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda cond_0_1_2, r_return: (cond_0_1_2) & (~(r_return)),
                    cond_0_1_2,
                    ...,
                    cond_0_1_2=cond_0_1_2,
                    r_return=r_return,
                )

            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda sx, z: xp.astype(
                        (sx)
                        - (
                            (
                                (
                                    xp.full(
                                        (),
                                        0.3333333333333333,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (sx)
                            )
                            * ((z) * (z))
                        ),
                        utils.float32,
                    ),
                    out,
                    ...,
                    sx=sx,
                    z=z,
                )
                if True:  # scope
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

    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) & (
        xp.full((), 2147483647, dtype=xp.uint32, device=device)
    )
    if True:  # scope
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._cast_bool(
            xp, (ax) == (xp.full((), 1067608029, dtype=xp.uint32, device=device))
        )
        if xp.any(cond_0_1_2_3):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda x: (
                        (
                            xp.copysign(
                                xp.full(
                                    (), 0.28753668, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                        - (
                            xp.copysign(
                                xp.full(
                                    (),
                                    0.000000000000000027755576,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                                x,
                            )
                        )
                    ),
                    out,
                    ...,
                    x=x,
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

    if True:  # scope
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._cast_bool(
            xp, (ax) == (xp.full((), 1063859505, dtype=xp.uint32, device=device))
        )
        if xp.any(cond_0_1_2_3_4):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda x: (
                        (
                            xp.copysign(
                                xp.full(
                                    (), 0.23518063, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                        + (
                            xp.copysign(
                                xp.full(
                                    (),
                                    0.0000000037252903,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                                x,
                            )
                        )
                    ),
                    out,
                    ...,
                    x=x,
                )
                if True:  # scope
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

    if True:  # scope
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._cast_bool(
            xp, (ax) == (xp.full((), 1065353216, dtype=xp.uint32, device=device))
        )
        if xp.any(cond_0_1_2_3_4_5):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda x: xp.copysign(
                        xp.full((), 0.25, dtype=xp.float32, device=device), x
                    ),
                    out,
                    ...,
                    x=x,
                )
                if True:  # scope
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

    if True:  # scope
        cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = utils._cast_bool(
            xp, (gt) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            z = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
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
    cn: utils.ShapedArray[tuple[typing.Literal[6]], Device, utils.float64]
    cn = xp.stack(
        [
            xp.full((), 0.31830988618379064, dtype=xp.float64, device=device),
            xp.full((), 0.7250620755086127, dtype=xp.float64, device=device),
            xp.full((), 0.5797844040060893, dtype=xp.float64, device=device),
            xp.full((), 0.193473170705847, dtype=xp.float64, device=device),
            xp.full((), 0.02469825010811925, dtype=xp.float64, device=device),
            xp.full((), 0.0008063015432615248, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    cd: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    cd = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 2.6111830231477096, dtype=xp.float64, device=device),
            xp.full((), 2.4918407653440666, dtype=xp.float64, device=device),
            xp.full((), 1.0590480183430666, dtype=xp.float64, device=device),
            xp.full((), 0.19415473041607811, dtype=xp.float64, device=device),
            xp.full((), 0.012196596718179518, dtype=xp.float64, device=device),
            xp.full((), 0.00011321825378267113, dtype=xp.float64, device=device),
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
    cn0 = (cn0) + ((z4) * (cn2))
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
        cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = utils._cast_bool(
            xp, (gt) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            r = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda z, r: (
                    (xp.copysign(xp.full((), 0.5, dtype=xp.float64, device=device), z))
                    - (r)
                ),
                r,
                ...,
                z=z,
                r=r,
            )

    if True:  # scope
        out = xp.astype(r, utils.float32)
        return out

    return out
