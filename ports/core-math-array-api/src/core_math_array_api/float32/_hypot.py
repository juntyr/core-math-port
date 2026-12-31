# Correctly-rounded Euclidean distance function (hypot) for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/hypot/hypotf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["hypot"]

from .. import _utils


def hypot[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded Euclidean distance function (hypot) for binary32 values."""
    xp = _utils.array_namespace(x, y)
    (
        x,
        y,
    ) = xp.broadcast_arrays(x, y)
    shape = x.shape
    device = x.device
    out = hypot_impl(xp, shape, device, x, y)
    return out


def hypot_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    ay: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ay = xp.abs(y)
    tx: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    tx = ax
    ty: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ty = ay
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
            lambda shape, tx, ty: (
                (
                    _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, tx))
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, ty))
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            tx=tx,
            ty=ty,
        )
        if xp.any(cond):
            snan_x: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            snan_x = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, tx: xp.astype(
                    (
                        _utils._cast_bool(
                            xp,
                            (_utils._view_float32_as_uint32(xp, tx))
                            > (
                                xp.full(
                                    shape, 2139095040, dtype=xp.uint32, device=device
                                )
                            ),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                (
                                    (_utils._view_float32_as_uint32(xp, tx))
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
                    xp.int32,
                ),
                snan_x,
                ...,
                shape=shape,
                tx=tx,
            )
            snan_y: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            snan_y = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ty: xp.astype(
                    (
                        _utils._cast_bool(
                            xp,
                            (_utils._view_float32_as_uint32(xp, ty))
                            > (
                                xp.full(
                                    shape, 2139095040, dtype=xp.uint32, device=device
                                )
                            ),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                (
                                    (_utils._view_float32_as_uint32(xp, ty))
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
                    xp.int32,
                ),
                snan_y,
                ...,
                shape=shape,
                ty=ty,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, snan_x, snan_y: (
                    (
                        _utils._cast_bool(
                            xp,
                            (snan_x)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (snan_y)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                shape=shape,
                snan_x=snan_x,
                snan_y=snan_y,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x, y: (x) + (y),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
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
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, tx: _utils._cast_bool(
                    xp,
                    (_utils._view_float32_as_uint32(xp, tx))
                    == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, ax: ax, out, ..., shape=shape, ax=ax
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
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
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ty: _utils._cast_bool(
                    xp,
                    (_utils._view_float32_as_uint32(xp, ty))
                    == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                ty=ty,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, ay: ay, out, ..., shape=shape, ay=ay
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
                xp,
                cond,
                lambda shape, ax, ay: (ax) + (ay),
                out,
                ...,
                shape=shape,
                ax=ax,
                ay=ay,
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
        at: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        at = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, ay: _utils._fmax(xp, ax, ay),
            at,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        c: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ay = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, ay: _utils._fmin(xp, ax, ay),
            ay,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        xd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, at: xp.astype(at, xp.float64),
            xd,
            ...,
            shape=shape,
            at=at,
        )
        yd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay: xp.astype(ay, xp.float64),
            yd,
            ...,
            shape=shape,
            ay=ay,
        )
        x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd: (xd) * (xd),
            x2,
            ...,
            shape=shape,
            xd=xd,
        )
        y2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        y2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yd: (yd) * (yd),
            y2,
            ...,
            shape=shape,
            yd=yd,
        )
        r2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2, y2: (x2) + (y2),
            r2,
            ...,
            shape=shape,
            x2=x2,
            y2=y2,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yd, xd: _utils._cast_bool(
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
            cond_0_1,
            ...,
            shape=shape,
            yd=yd,
            xd=xd,
        )
        if xp.any(cond_0_1):
            c = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ay, at: _utils.mul_add_float32(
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
            out = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, c: c, out, ..., shape=shape, c=c
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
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
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r2: xp.sqrt(r2), r, ..., shape=shape, r2=r2
        )
        t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r: r, t, ..., shape=shape, r=r
        )
        c = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            c,
            ...,
            shape=shape,
            r=r,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, t))
                > (xp.full(shape, 5183643170566569984, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2):
            out = _utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, c: c, out, ..., shape=shape, c=c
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
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: _utils._cast_bool(
                xp,
                (
                    (
                        (_utils._view_float64_as_uint64(xp, t))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                > (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2_3):
            out = _utils._apply_where_with_out(
                xp, cond_0_1_2_3, lambda shape, c: c, out, ..., shape=shape, c=c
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
        cd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c: xp.astype(c, xp.float64),
            cd,
            ...,
            shape=shape,
            c=c,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cd, x2, y2: _utils._cast_bool(
                xp,
                ((((cd) * (cd)) - (x2)) - (y2))
                == (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            cd=cd,
            x2=x2,
            y2=y2,
        )
        if xp.any(cond_0_1_2_3_4):
            out = _utils._apply_where_with_out(
                xp, cond_0_1_2_3_4, lambda shape, c: c, out, ..., shape=shape, c=c
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
        ir2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ir2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r2: (
                (xp.full(shape, 0.5, dtype=xp.float64, device=device)) / (r2)
            ),
            ir2,
            ...,
            shape=shape,
            r2=r2,
        )
        dr2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dr2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2, r2, y2: ((x2) - (r2)) + (y2),
            dr2,
            ...,
            shape=shape,
            x2=x2,
            r2=r2,
            y2=y2,
        )
        rs: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rs = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r, ir2: (r) * (ir2),
            rs,
            ...,
            shape=shape,
            r=r,
            ir2=ir2,
        )
        dz: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dz = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, dr2, r, r2: (dr2) - (_utils.mul_add_float64(xp, r, r, -(r2))),
            dz,
            ...,
            shape=shape,
            dr2=dr2,
            r=r,
            r2=r2,
        )
        dr: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dr = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rs, dz: (rs) * (dz),
            dr,
            ...,
            shape=shape,
            rs=rs,
            dz=dz,
        )
        rh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r, dr: (r) + (dr),
            rh,
            ...,
            shape=shape,
            r=r,
            dr=dr,
        )
        rl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, dr, r, rh: (dr) + ((r) - (rh)),
            rl,
            ...,
            shape=shape,
            dr=dr,
            r=r,
            rh=rh,
        )
        t = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, rh: rh, t, ..., shape=shape, rh=rh
        )
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, t))
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2_3_4_5):
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, rl: _utils._cast_bool(
                    xp, (rl) > (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                rl=rl,
            )
            if xp.any(cond_0_0_1_2):
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, t: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, t))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, rl: _utils._cast_bool(
                    xp, (rl) < (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                rl=rl,
            )
            if xp.any(cond_0_0_1_2_3):
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, t: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, t))
                        - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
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
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: xp.astype(t, xp.float32),
            out,
            ...,
            shape=shape,
            t=t,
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
