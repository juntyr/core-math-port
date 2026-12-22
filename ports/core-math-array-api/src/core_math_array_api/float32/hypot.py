# Correctly-rounded Euclidean distance function (hypot) for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/hypot/hypotf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def hypot[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded Euclidean distance function (hypot) for binary32 values."""
    xp = utils.array_namespace(x, y)
    device = x.device
    out = hypot_impl(xp, device, x, y)
    return out


def hypot_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    ay: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ay = xp.abs(y)
    tx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    tx = ax
    ty: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ty = ay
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
                lambda tx, ty: (
                    (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, tx))
                            >= (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, ty))
                            >= (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                ),
                cond_0,
                ...,
                tx=tx,
                ty=ty,
            )
            if xp.any(cond_0):
                snan_x: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                snan_x = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda tx: xp.astype(
                        (
                            utils._cast_bool(
                                xp,
                                (utils._view_float32_as_uint32(xp, tx))
                                > (
                                    xp.full(
                                        (), 2139095040, dtype=xp.uint32, device=device
                                    )
                                ),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (
                                    (
                                        (utils._view_float32_as_uint32(xp, tx))
                                        >> (
                                            xp.full(
                                                (), 22, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    & (xp.full((), 1, dtype=xp.uint32, device=device))
                                )
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            )
                        ),
                        xp.uint32,
                    ),
                    snan_x,
                    ...,
                    tx=tx,
                )
                snan_y: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                snan_y = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda ty: xp.astype(
                        (
                            utils._cast_bool(
                                xp,
                                (utils._view_float32_as_uint32(xp, ty))
                                > (
                                    xp.full(
                                        (), 2139095040, dtype=xp.uint32, device=device
                                    )
                                ),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (
                                    (
                                        (utils._view_float32_as_uint32(xp, ty))
                                        >> (
                                            xp.full(
                                                (), 22, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    & (xp.full((), 1, dtype=xp.uint32, device=device))
                                )
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            )
                        ),
                        xp.uint32,
                    ),
                    snan_y,
                    ...,
                    ty=ty,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda snan_x, snan_y: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (snan_x)
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (snan_y)
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            )
                        ),
                        cond_0_1,
                        ...,
                        snan_x=snan_x,
                        snan_y=snan_y,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda x, y: (x) + (y), out, ..., x=x, y=y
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
                        lambda tx: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, tx))
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        tx=tx,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda ax: ax, out, ..., ax=ax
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
                        lambda ty: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, ty))
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1,
                        ...,
                        ty=ty,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1, lambda ay: ay, out, ..., ay=ay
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
                        xp, cond_0, lambda ax, ay: (ax) + (ay), out, ..., ax=ax, ay=ay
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

        at: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        at = utils._apply_where_with_out(
            xp, cond, lambda ax, ay: utils._fmax(xp, ax, ay), at, ..., ax=ax, ay=ay
        )
        c: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ay = utils._apply_where_with_out(
            xp, cond, lambda ax, ay: utils._fmin(xp, ax, ay), ay, ..., ax=ax, ay=ay
        )
        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp, cond, lambda at: xp.astype(at, xp.float64), xd, ..., at=at
        )
        yd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        yd = utils._apply_where_with_out(
            xp, cond, lambda ay: xp.astype(ay, xp.float64), yd, ..., ay=ay
        )
        x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        x2 = utils._apply_where_with_out(
            xp, cond, lambda xd: (xd) * (xd), x2, ..., xd=xd
        )
        y2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        y2 = utils._apply_where_with_out(
            xp, cond, lambda yd: (yd) * (yd), y2, ..., yd=yd
        )
        r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r2 = utils._apply_where_with_out(
            xp, cond, lambda x2, y2: (x2) + (y2), r2, ..., x2=x2, y2=y2
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda yd, xd: utils._cast_bool(
                    xp,
                    (yd)
                    < (
                        (xd)
                        * (
                            xp.full(
                                (),
                                0.00024414061044808477,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                ),
                cond_0_0,
                ...,
                yd=yd,
                xd=xd,
            )
            if xp.any(cond_0_0):
                c = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ay, at: utils.mul_add_float32(
                        xp,
                        xp.full((), 0.00012207031, dtype=xp.float32, device=device),
                        ay,
                        at,
                    ),
                    c,
                    ...,
                    ay=ay,
                    at=at,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda c: c, out, ..., c=c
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0,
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

        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(xp, cond, lambda r2: xp.sqrt(r2), r, ..., r2=r2)
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(xp, cond, lambda r: r, t, ..., r=r)
        c = utils._apply_where_with_out(
            xp, cond, lambda r: xp.astype(r, xp.float32), c, ..., r=r
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, t))
                    > (
                        xp.full((), 5183643170566569984, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1,
                ...,
                t=t,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda c: c, out, ..., c=c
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

        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, t))
                            + (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                    )
                    > (xp.full((), 2, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                t=t,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1_2, lambda c: c, out, ..., c=c
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2,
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

        cd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        cd = utils._apply_where_with_out(
            xp, cond, lambda c: xp.astype(c, xp.float64), cd, ..., c=c
        )
        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cd, x2, y2: utils._cast_bool(
                    xp,
                    ((((cd) * (cd)) - (x2)) - (y2))
                    == (xp.full((), 0, dtype=xp.float64, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                cd=cd,
                x2=x2,
                y2=y2,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1_2_3, lambda c: c, out, ..., c=c
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3,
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

        ir2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ir2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda r2: (xp.full((), 0.5, dtype=xp.float64, device=device)) / (r2),
            ir2,
            ...,
            r2=r2,
        )
        dr2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dr2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda x2, r2, y2: ((x2) - (r2)) + (y2),
            dr2,
            ...,
            x2=x2,
            r2=r2,
            y2=y2,
        )
        rs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rs = utils._apply_where_with_out(
            xp, cond, lambda r, ir2: (r) * (ir2), rs, ..., r=r, ir2=ir2
        )
        dz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dz = utils._apply_where_with_out(
            xp,
            cond,
            lambda dr2, r, r2: (dr2) - (utils.mul_add_float64(xp, r, r, -(r2))),
            dz,
            ...,
            dr2=dr2,
            r=r,
            r2=r2,
        )
        dr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dr = utils._apply_where_with_out(
            xp, cond, lambda rs, dz: (rs) * (dz), dr, ..., rs=rs, dz=dz
        )
        rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rh = utils._apply_where_with_out(
            xp, cond, lambda r, dr: (r) + (dr), rh, ..., r=r, dr=dr
        )
        rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rl = utils._apply_where_with_out(
            xp, cond, lambda dr, r, rh: (dr) + ((r) - (rh)), rl, ..., dr=dr, r=r, rh=rh
        )
        t = utils._apply_where_with_out(xp, cond, lambda rh: rh, t, ..., rh=rh)
        if True:  # scope
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, t))
                        & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                t=t,
            )
            if xp.any(cond_0_0_1_2_3_4):
                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda rl: utils._cast_bool(
                            xp, (rl) > (xp.full((), 0, dtype=xp.float64, device=device))
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        rl=rl,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        t = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda t: utils._view_uint64_as_float64(
                                xp,
                                (utils._view_float64_as_uint64(xp, t))
                                + (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            t,
                            ...,
                            t=t,
                        )

                    cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda cond_0_0_1_2_3_4, r_return: (
                            (cond_0_0_1_2_3_4) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4,
                        ...,
                        cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda rl: utils._cast_bool(
                            xp, (rl) < (xp.full((), 0, dtype=xp.float64, device=device))
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        rl=rl,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        t = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda t: utils._view_uint64_as_float64(
                                xp,
                                (utils._view_float64_as_uint64(xp, t))
                                - (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            t,
                            ...,
                            t=t,
                        )

                    cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda cond_0_0_1_2_3_4, r_return: (
                            (cond_0_0_1_2_3_4) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4,
                        ...,
                        cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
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

        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda t: xp.astype(t, xp.float32), out, ..., t=t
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
