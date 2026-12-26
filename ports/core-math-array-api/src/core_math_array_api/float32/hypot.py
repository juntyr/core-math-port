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
    out = hypot_impl(xp, shape, device, x, y)
    return out


def hypot_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    ay: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ay = xp.abs(y)
    tx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    tx = ax
    ty: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ty = ay
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, tx, ty: (
                (
                    utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, tx))
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, ty))
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            shape=shape,
            tx=tx,
            ty=ty,
        )
        if xp.any(cond_0_1):
            snan_x: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            snan_x = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, tx: xp.astype(
                    (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, tx))
                            > (
                                xp.full(
                                    shape, 2139095040, dtype=xp.uint32, device=device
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
                                            shape, 22, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                & (xp.full(shape, 1, dtype=xp.uint32, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    ),
                    xp.uint32,
                ),
                snan_x,
                ...,
                shape=shape,
                tx=tx,
            )
            snan_y: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            snan_y = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ty: xp.astype(
                    (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, ty))
                            > (
                                xp.full(
                                    shape, 2139095040, dtype=xp.uint32, device=device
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
                                            shape, 22, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                & (xp.full(shape, 1, dtype=xp.uint32, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    ),
                    xp.uint32,
                ),
                snan_y,
                ...,
                shape=shape,
                ty=ty,
            )
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, snan_x, snan_y: (
                    (
                        utils._cast_bool(
                            xp,
                            (snan_x)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (snan_y)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                snan_x=snan_x,
                snan_y=snan_y,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, x, y: (x) + (y),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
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

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, tx: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, tx))
                    == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda shape, ax: ax, out, ..., shape=shape, ax=ax
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ty: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, ty))
                    == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                ty=ty,
            )
            if xp.any(cond_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape, ay: ay,
                    out,
                    ...,
                    shape=shape,
                    ay=ay,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ax, ay: (ax) + (ay),
                out,
                ...,
                shape=shape,
                ax=ax,
                ay=ay,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        at: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        at = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ax, ay: utils._fmax(xp, ax, ay),
            at,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        c: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ay = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ax, ay: utils._fmin(xp, ax, ay),
            ay,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, at: xp.astype(at, xp.float64),
            xd,
            ...,
            shape=shape,
            at=at,
        )
        yd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yd = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ay: xp.astype(ay, xp.float64),
            yd,
            ...,
            shape=shape,
            ay=ay,
        )
        x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, xd: (xd) * (xd), x2, ..., shape=shape, xd=xd
        )
        y2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        y2 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, yd: (yd) * (yd), y2, ..., shape=shape, yd=yd
        )
        r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, x2, y2: (x2) + (y2),
            r2,
            ...,
            shape=shape,
            x2=x2,
            y2=y2,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, yd, xd: utils._cast_bool(
                xp,
                (yd)
                < (
                    (xd)
                    * (
                        xp.full(
                            shape,
                            0.00024414061044808477,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
            ),
            cond_0_1_2_0,
            ...,
            shape=shape,
            yd=yd,
            xd=xd,
        )
        if xp.any(cond_0_1_2_0):
            c = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, ay, at: utils.mul_add_float32(
                    xp,
                    xp.full(shape, 0.00012207031, dtype=xp.float32, device=device),
                    ay,
                    at,
                ),
                c,
                ...,
                shape=shape,
                ay=ay,
                at=at,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda shape, c: c, out, ..., shape=shape, c=c
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp, cond_0, lambda shape, r2: xp.sqrt(r2), r, ..., shape=shape, r2=r2
        )
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(
            xp, cond_0, lambda shape, r: r, t, ..., shape=shape, r=r
        )
        c = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r: xp.astype(r, xp.float32),
            c,
            ...,
            shape=shape,
            r=r,
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, t: utils._cast_bool(
                xp,
                (utils._view_float64_as_uint64(xp, t))
                > (xp.full(shape, 5183643170566569984, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_0,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2_3_0):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0, lambda shape, c: c, out, ..., shape=shape, c=c
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_0,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, t: utils._cast_bool(
                xp,
                (
                    (
                        (utils._view_float64_as_uint64(xp, t))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                > (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_0,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2_3_4_0):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_0, lambda shape, c: c, out, ..., shape=shape, c=c
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_0,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, c: xp.astype(c, xp.float64),
            cd,
            ...,
            shape=shape,
            c=c,
        )
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cd, x2, y2: utils._cast_bool(
                xp,
                ((((cd) * (cd)) - (x2)) - (y2))
                == (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            cd=cd,
            x2=x2,
            y2=y2,
        )
        if xp.any(cond_0_1_2_3_4_5):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5, lambda shape, c: c, out, ..., shape=shape, c=c
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        ir2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ir2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r2: (
                (xp.full(shape, 0.5, dtype=xp.float64, device=device)) / (r2)
            ),
            ir2,
            ...,
            shape=shape,
            r2=r2,
        )
        dr2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dr2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, x2, r2, y2: ((x2) - (r2)) + (y2),
            dr2,
            ...,
            shape=shape,
            x2=x2,
            r2=r2,
            y2=y2,
        )
        rs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rs = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r, ir2: (r) * (ir2),
            rs,
            ...,
            shape=shape,
            r=r,
            ir2=ir2,
        )
        dz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dz = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, dr2, r, r2: (dr2) - (utils.mul_add_float64(xp, r, r, -(r2))),
            dz,
            ...,
            shape=shape,
            dr2=dr2,
            r=r,
            r2=r2,
        )
        dr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dr = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, rs, dz: (rs) * (dz),
            dr,
            ...,
            shape=shape,
            rs=rs,
            dz=dz,
        )
        rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rh = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r, dr: (r) + (dr),
            rh,
            ...,
            shape=shape,
            r=r,
            dr=dr,
        )
        rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rl = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, dr, r, rh: (dr) + ((r) - (rh)),
            rl,
            ...,
            shape=shape,
            dr=dr,
            r=r,
            rh=rh,
        )
        t = utils._apply_where_with_out(
            xp, cond_0, lambda shape, rh: rh, t, ..., shape=shape, rh=rh
        )
        cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, t: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, t))
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, rl: utils._cast_bool(
                    xp, (rl) > (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                rl=rl,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda shape, t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, rl: utils._cast_bool(
                    xp, (rl) < (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                rl=rl,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda shape, t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, t: xp.astype(t, xp.float32),
            out,
            ...,
            shape=shape,
            t=t,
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

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
