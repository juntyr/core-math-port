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
    xp = utils.array_namespace(x, y)  # type: ignore
    (
        x,
        y,
    ) = xp.broadcast_arrays(x, y)
    shape = x.shape
    device = x.device
    out = hypot_impl(xp, device, x, y)
    return xp.broadcast_to(out, shape)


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
            lambda tx, ty: (
                (
                    utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, tx))
                        >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, ty))
                        >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            tx=tx,
            ty=ty,
        )
        if xp.any(cond_0_1):
            snan_x: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            snan_x = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tx: xp.astype(
                    (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, tx))
                            > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (
                                    (utils._view_float32_as_uint32(xp, tx))
                                    >> (xp.full((), 22, dtype=xp.uint32, device=device))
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
                cond_0_1,
                lambda ty: xp.astype(
                    (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, ty))
                            > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (
                                    (utils._view_float32_as_uint32(xp, ty))
                                    >> (xp.full((), 22, dtype=xp.uint32, device=device))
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
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda snan_x, snan_y: (
                    (
                        utils._cast_bool(
                            xp,
                            (snan_x) != (xp.full((), 0, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (snan_y) != (xp.full((), 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2,
                ...,
                snan_x=snan_x,
                snan_y=snan_y,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda x, y: (x) + (y), out, ..., x=x, y=y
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
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tx: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, tx))
                    == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3,
                ...,
                tx=tx,
            )
            if xp.any(cond_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda ax: ax, out, ..., ax=ax
                )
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

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ty: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, ty))
                    == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4,
                ...,
                ty=ty,
            )
            if xp.any(cond_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4, lambda ay: ay, out, ..., ay=ay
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

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda ax, ay: (ax) + (ay), out, ..., ax=ax, ay=ay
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
        at: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        at = utils._apply_where_with_out(
            xp, cond_0, lambda ax, ay: utils._fmax(xp, ax, ay), at, ..., ax=ax, ay=ay
        )
        c: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ay = utils._apply_where_with_out(
            xp, cond_0, lambda ax, ay: utils._fmin(xp, ax, ay), ay, ..., ax=ax, ay=ay
        )
        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp, cond_0, lambda at: xp.astype(at, xp.float64), xd, ..., at=at
        )
        yd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        yd = utils._apply_where_with_out(
            xp, cond_0, lambda ay: xp.astype(ay, xp.float64), yd, ..., ay=ay
        )
        x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        x2 = utils._apply_where_with_out(
            xp, cond_0, lambda xd: (xd) * (xd), x2, ..., xd=xd
        )
        y2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        y2 = utils._apply_where_with_out(
            xp, cond_0, lambda yd: (yd) * (yd), y2, ..., yd=yd
        )
        r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r2 = utils._apply_where_with_out(
            xp, cond_0, lambda x2, y2: (x2) + (y2), r2, ..., x2=x2, y2=y2
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda yd, xd: utils._cast_bool(
                xp,
                (yd)
                < (
                    (xd)
                    * (
                        xp.full(
                            (), 0.00024414061044808477, dtype=xp.float64, device=device
                        )
                    )
                ),
            ),
            cond_0_1_2_0,
            ...,
            yd=yd,
            xd=xd,
        )
        if xp.any(cond_0_1_2_0):
            c = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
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
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda c: c, out, ..., c=c
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp, cond_0, lambda r2: xp.sqrt(r2), r, ..., r2=r2
        )
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(xp, cond_0, lambda r: r, t, ..., r=r)
        c = utils._apply_where_with_out(
            xp, cond_0, lambda r: xp.astype(r, xp.float32), c, ..., r=r
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda t: utils._cast_bool(
                xp,
                (utils._view_float64_as_uint64(xp, t))
                > (xp.full((), 5183643170566569984, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_0,
            ...,
            t=t,
        )
        if xp.any(cond_0_1_2_3_0):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0, lambda c: c, out, ..., c=c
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
        cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
            xp,
            cond_0,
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
            cond_0_1_2_3_4_0,
            ...,
            t=t,
        )
        if xp.any(cond_0_1_2_3_4_0):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_0, lambda c: c, out, ..., c=c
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        cd = utils._apply_where_with_out(
            xp, cond_0, lambda c: xp.astype(c, xp.float64), cd, ..., c=c
        )
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cd, x2, y2: utils._cast_bool(
                xp,
                ((((cd) * (cd)) - (x2)) - (y2))
                == (xp.full((), 0.0, dtype=xp.float64, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            cd=cd,
            x2=x2,
            y2=y2,
        )
        if xp.any(cond_0_1_2_3_4_5):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5, lambda c: c, out, ..., c=c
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        ir2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ir2 = utils._apply_where_with_out(
            xp,
            cond_0,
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
            cond_0,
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
            xp, cond_0, lambda r, ir2: (r) * (ir2), rs, ..., r=r, ir2=ir2
        )
        dz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dz = utils._apply_where_with_out(
            xp,
            cond_0,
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
            xp, cond_0, lambda rs, dz: (rs) * (dz), dr, ..., rs=rs, dz=dz
        )
        rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rh = utils._apply_where_with_out(
            xp, cond_0, lambda r, dr: (r) + (dr), rh, ..., r=r, dr=dr
        )
        rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rl = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda dr, r, rh: (dr) + ((r) - (rh)),
            rl,
            ...,
            dr=dr,
            r=r,
            rh=rh,
        )
        t = utils._apply_where_with_out(xp, cond_0, lambda rh: rh, t, ..., rh=rh)
        cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda t: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, t))
                    & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                )
                == (xp.full((), 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            t=t,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda rl: utils._cast_bool(
                    xp, (rl) > (xp.full((), 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_1_2_3_4_5_6_7,
                ...,
                rl=rl,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        + (xp.full((), 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    t=t,
                )

            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda rl: utils._cast_bool(
                    xp, (rl) < (xp.full((), 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                rl=rl,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        - (xp.full((), 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    t=t,
                )

            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda t: xp.astype(t, xp.float32), out, ..., t=t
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
