# Correctly-rounded arctangent function of two binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/f83ac5e3483a8fcb82a051f0efdf7f1f408dd617/src/binary32/atan2/atan2f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def fasttwosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    if True:  # scope
        out = s
        return out

    return out


def fastsum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    yh: utils.ShapedArray[Shape, Device, utils.float64],
    yl: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    yh = xp.asarray(yh, copy=True)
    yl = xp.asarray(yl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_sl = [sl]
            tmp = fasttwosum(xp, device, xh, yh, e_sl)
            sl = e_sl[0]

        sh = tmp

    e[0] = ((xl) + (yl)) + (sl)
    if True:  # scope
        out = sh
        return out

    return out


def muldd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    ch = xp.asarray(ch, copy=True)
    cl = xp.asarray(cl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = (((ch) * (xl)) + ((cl) * (xh))) + (
        utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    if True:  # scope
        out = ahhh
        return out

    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[tuple[int, typing.Literal[2]], Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    n = xp.asarray(n, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = (n) - (xp.full((), 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch = utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0)
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1)
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                tmp: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp = (i := i - 1)
                if True:  # scope
                    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond = utils._cast_bool(
                        xp, (tmp) < (xp.full((), 0, dtype=xp.int32, device=device))
                    )
                    if xp.any(cond):
                        if True:  # scope
                            r_break = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_break,
                                ...,
                            )
                            if xp.all(r_break):
                                break

                            cond = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond,
                                ...,
                            )

            if True:  # scope
                tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    l_cl = [cl]
                    tmp_0 = muldd(xp, device, xh, xl, ch, cl, l_cl)
                    cl = l_cl[0]

                ch = tmp_0

            if True:  # scope
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_cl = [cl]
                    tmp_0_1 = fastsum(
                        xp,
                        device,
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                        ),
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                        ),
                        ch,
                        cl,
                        e_cl,
                    )
                    cl = e_cl[0]

                ch = tmp_0_1

            if xp.all(r_break):
                break

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def cr_atan2f_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y: utils.ShapedArray[Shape, Device, utils.float32],
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    y = xp.asarray(y, copy=True)
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    dy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dy = xp.astype(y, xp.float64)
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx = xp.astype(x, xp.float64)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (dy) / (dx)
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e = utils.mul_add_float64(
        xp, -(z), xp.astype(x, xp.float64), xp.astype(y, xp.float64)
    )
    c: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c = xp.full((), -0.3333333333333333, dtype=xp.float64, device=device)
    zz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zz = (z) * (z)
    cz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cz = (c) * (z)
    e = ((e) / (dx)) + ((cz) * (zz))
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = z
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (
                (utils._view_float64_as_uint64(xp, t))
                & (xp.full((), 268435455, dtype=xp.uint64, device=device))
            )
            == (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda z, e: utils._cast_bool(
                        xp,
                        ((z) * (e)) > (xp.full((), 0, dtype=xp.float64, device=device)),
                    ),
                    cond_0,
                    ...,
                    z=z,
                    e=e,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp, cond, lambda cond_0: cond_0, cond_0_1, ..., cond_0=cond_0
                    )
                    if xp.any(cond_0_1):
                        t = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda t: utils._view_uint64_as_float64(
                                xp,
                                (utils._view_float64_as_uint64(xp, t))
                                + (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            t,
                            ...,
                            t=t,
                        )

                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda cond_0: ~(cond_0),
                        cond_0_1_0,
                        ...,
                        cond_0=cond_0,
                    )
                    if xp.any(cond_0_1_0):
                        t = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda t: utils._view_uint64_as_float64(
                                xp,
                                (utils._view_float64_as_uint64(xp, t))
                                - (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            t,
                            ...,
                            t=t,
                        )

    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    res = xp.astype(t, xp.float32)
    if True:  # scope
        out = res
        return out

    return out


def atan2[Shape: tuple[int, ...], Device: utils.Device](
    y: utils.ShapedArray[Shape, Device, utils.float32],
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arctangent function of two binary32 values."""
    xp = utils.array_namespace(y, x)
    device = y.device
    out = atan2_impl(xp, device, y, x)
    return out


def atan2_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y: utils.ShapedArray[Shape, Device, utils.float32],
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    y = xp.asarray(y, copy=True)
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    cn: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    cn = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 2.506848521335565, dtype=xp.float64, device=device),
            xp.full((), 2.2855336234350774, dtype=xp.float64, device=device),
            xp.full((), 0.9227540611112051, dtype=xp.float64, device=device),
            xp.full((), 0.15965700667756133, dtype=xp.float64, device=device),
            xp.full((), 0.0093982071883745, dtype=xp.float64, device=device),
            xp.full((), 0.00008116266383809054, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    cd: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    cd = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 2.840181854668896, dtype=xp.float64, device=device),
            xp.full((), 3.03226090832491, dtype=xp.float64, device=device),
            xp.full((), 1.5083284691366383, dtype=xp.float64, device=device),
            xp.full((), 0.35061013533424623, dtype=xp.float64, device=device),
            xp.full((), 0.03311601651598859, dtype=xp.float64, device=device),
            xp.full((), 0.0008307046818566012, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    m: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    m = xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    off: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    off = xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), 1.5707963267948966, dtype=xp.float64, device=device),
            xp.full((), 3.141592653589793, dtype=xp.float64, device=device),
            xp.full((), 1.5707963267948966, dtype=xp.float64, device=device),
            xp.full((), -0, dtype=xp.float64, device=device),
            xp.full((), -1.5707963267948966, dtype=xp.float64, device=device),
            xp.full((), -3.141592653589793, dtype=xp.float64, device=device),
            xp.full((), -1.5707963267948966, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    offl: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    offl = xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full(
                (), 0.00000000000000006123233995736766, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000012246467991473532, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000006123233995736766, dtype=xp.float64, device=device
            ),
            xp.full((), -0, dtype=xp.float64, device=device),
            xp.full(
                (), -0.00000000000000006123233995736766, dtype=xp.float64, device=device
            ),
            xp.full(
                (), -0.00000000000000012246467991473532, dtype=xp.float64, device=device
            ),
            xp.full(
                (), -0.00000000000000006123233995736766, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
    sgn: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    sgn = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), -1, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    tx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    tx = x
    ty: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ty = y
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, tx)
    uy: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    uy = utils._view_float32_as_uint32(xp, ty)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
    ay: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ay = (uy) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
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
                lambda ay, ax: (
                    (
                        utils._cast_bool(
                            xp,
                            (ay)
                            >= (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ax)
                            >= (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                ),
                cond_0,
                ...,
                ay=ay,
                ax=ax,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ay: utils._cast_bool(
                            xp,
                            (ay)
                            > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        ay=ay,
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
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda x, y: (x) + (y),
                                out,
                                ...,
                                x=x,
                                y=y,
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

                yinf: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                yinf = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda ay: xp.astype(
                        utils._cast_bool(
                            xp,
                            (ay)
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        xp.uint32,
                    ),
                    yinf,
                    ...,
                    ay=ay,
                )
                xinf: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                xinf = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda ax: xp.astype(
                        utils._cast_bool(
                            xp,
                            (ax)
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        xp.uint32,
                    ),
                    xinf,
                    ...,
                    ax=ax,
                )
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda yinf, xinf: utils._cast_bool(
                            xp,
                            ((yinf) & (xinf))
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        yinf=yinf,
                        xinf=xinf,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda ux: utils._cast_bool(
                                    xp,
                                    (
                                        (ux)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2,
                                ...,
                                ux=ux,
                            )
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_1_2: cond_0_1_2,
                                    cond_0_1_2_3,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda sgn, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        2.356194490192345,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgn,
                                                        xp.astype(
                                                            (uy)
                                                            >> (
                                                                xp.full(
                                                                    (),
                                                                    31,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        ),
                                                    )
                                                ),
                                                xp.float32,
                                            ),
                                            out,
                                            ...,
                                            sgn=sgn,
                                            uy=uy,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2_3,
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

                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_1_2: ~(cond_0_1_2),
                                    cond_0_1_2_3_0,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda sgn, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        0.7853981633974483,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgn,
                                                        xp.astype(
                                                            (uy)
                                                            >> (
                                                                xp.full(
                                                                    (),
                                                                    31,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        ),
                                                    )
                                                ),
                                                xp.float32,
                                            ),
                                            out,
                                            ...,
                                            sgn=sgn,
                                            uy=uy,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3_0 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_0,
                                                    ...,
                                                )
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
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda xinf: utils._cast_bool(
                            xp,
                            (xinf) != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        xinf=xinf,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda ux: utils._cast_bool(
                                    xp,
                                    (
                                        (ux)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2_0,
                                ...,
                                ux=ux,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda cond_0_1_2_0: cond_0_1_2_0,
                                    cond_0_1_2_3_0_1,
                                    ...,
                                    cond_0_1_2_0=cond_0_1_2_0,
                                )
                                if xp.any(cond_0_1_2_3_0_1):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda sgn, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        3.141592653589793,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgn,
                                                        xp.astype(
                                                            (uy)
                                                            >> (
                                                                xp.full(
                                                                    (),
                                                                    31,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        ),
                                                    )
                                                ),
                                                xp.float32,
                                            ),
                                            out,
                                            ...,
                                            sgn=sgn,
                                            uy=uy,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3_0_1 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                )
                                            )

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda cond_0_1_0_1_2, r_return: (
                                        (cond_0_1_0_1_2) & (~(r_return))
                                    ),
                                    cond_0_1_0_1_2,
                                    ...,
                                    cond_0_1_0_1_2=cond_0_1_0_1_2,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda cond_0_1_2_0: ~(cond_0_1_2_0),
                                    cond_0_1_2_3_0_1_2,
                                    ...,
                                    cond_0_1_2_0=cond_0_1_2_0,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2,
                                            lambda sgn, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgn,
                                                        xp.astype(
                                                            (uy)
                                                            >> (
                                                                xp.full(
                                                                    (),
                                                                    31,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        ),
                                                    )
                                                ),
                                                xp.float32,
                                            ),
                                            out,
                                            ...,
                                            sgn=sgn,
                                            uy=uy,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3_0_1_2 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_0_1_2,
                                                    ...,
                                                )
                                            )

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda cond_0_1_0_1_2, r_return: (
                                        (cond_0_1_0_1_2) & (~(r_return))
                                    ),
                                    cond_0_1_0_1_2,
                                    ...,
                                    cond_0_1_0_1_2=cond_0_1_0_1_2,
                                    r_return=r_return,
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
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda yinf: utils._cast_bool(
                            xp,
                            (yinf) != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        yinf=yinf,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda sgn, uy: xp.astype(
                                    (
                                        xp.full(
                                            (),
                                            1.5707963267948966,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    * (
                                        utils._index_flat(
                                            xp,
                                            sgn,
                                            xp.astype(
                                                (uy)
                                                >> (
                                                    xp.full(
                                                        (),
                                                        31,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint64,
                                            ),
                                        )
                                    ),
                                    xp.float32,
                                ),
                                out,
                                ...,
                                sgn=sgn,
                                uy=uy,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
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

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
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
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ay: utils._cast_bool(
                    xp, (ay) == (xp.full((), 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                ay=ay,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ax: utils._cast_bool(
                            xp, (ax) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4):
                        i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                            (), dtype=xp.uint32, device=device
                        )
                        i = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda uy, ux: (
                                (
                                    (
                                        (uy)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    * (xp.full((), 4, dtype=xp.uint32, device=device))
                                )
                                + (
                                    (
                                        (ux)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    * (xp.full((), 2, dtype=xp.uint32, device=device))
                                )
                            ),
                            i,
                            ...,
                            uy=uy,
                            ux=ux,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda ux: utils._cast_bool(
                                    xp,
                                    (
                                        (ux)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                ux=ux,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda cond_0_1_2_0_1: cond_0_1_2_0_1,
                                    cond_0_1_2_3_0_1_2_3,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda off, i, offl: xp.astype(
                                                (
                                                    utils._index_flat(
                                                        xp, off, xp.astype(i, xp.uint64)
                                                    )
                                                )
                                                + (
                                                    utils._index_flat(
                                                        xp,
                                                        offl,
                                                        xp.astype(i, xp.uint64),
                                                    )
                                                ),
                                                xp.float32,
                                            ),
                                            out,
                                            ...,
                                            off=off,
                                            i=i,
                                            offl=offl,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3_0_1_2_3 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_0_1_2_3,
                                                    ...,
                                                )
                                            )

                                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda cond_0_1_0_1_2_3_4, r_return: (
                                        (cond_0_1_0_1_2_3_4) & (~(r_return))
                                    ),
                                    cond_0_1_0_1_2_3_4,
                                    ...,
                                    cond_0_1_0_1_2_3_4=cond_0_1_0_1_2_3_4,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                cond_0_1_2_3_0_1_2_3_4: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda cond_0_1_2_0_1: ~(cond_0_1_2_0_1),
                                    cond_0_1_2_3_0_1_2_3_4,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2_3_4):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4,
                                            lambda off, i: xp.astype(
                                                utils._index_flat(
                                                    xp, off, xp.astype(i, xp.uint64)
                                                ),
                                                xp.float32,
                                            ),
                                            out,
                                            ...,
                                            off=off,
                                            i=i,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3_0_1_2_3_4 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    ...,
                                                )
                                            )

                                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda cond_0_1_0_1_2_3_4, r_return: (
                                        (cond_0_1_0_1_2_3_4) & (~(r_return))
                                    ),
                                    cond_0_1_0_1_2_3_4,
                                    ...,
                                    cond_0_1_0_1_2_3_4=cond_0_1_0_1_2_3_4,
                                    r_return=r_return,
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

                if True:  # scope
                    cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ux: utils._cast_bool(
                            xp,
                            ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                            == (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda sgn, uy: xp.astype(
                                    (xp.full((), 0, dtype=xp.float64, device=device))
                                    * (
                                        utils._index_flat(
                                            xp,
                                            sgn,
                                            xp.astype(
                                                (uy)
                                                >> (
                                                    xp.full(
                                                        (),
                                                        31,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint64,
                                            ),
                                        )
                                    ),
                                    xp.float32,
                                ),
                                out,
                                ...,
                                sgn=sgn,
                                uy=uy,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5,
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        gt: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        gt = utils._apply_where_with_out(
            xp,
            cond,
            lambda ay, ax: xp.astype(utils._cast_bool(xp, (ay) > (ax)), xp.uint32),
            gt,
            ...,
            ay=ay,
            ax=ax,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda uy, ux, gt: (
                (
                    (
                        ((uy) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        * (xp.full((), 4, dtype=xp.uint32, device=device))
                    )
                    + (
                        ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        * (xp.full((), 2, dtype=xp.uint32, device=device))
                    )
                )
                + (gt)
            ),
            i_0,
            ...,
            uy=uy,
            ux=ux,
            gt=gt,
        )
        zx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zx = utils._apply_where_with_out(
            xp, cond, lambda x: xp.astype(x, xp.float64), zx, ..., x=x
        )
        zy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zy = utils._apply_where_with_out(
            xp, cond, lambda y: xp.astype(y, xp.float64), zy, ..., y=y
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda m, gt, zx, zy: (
                (
                    ((utils._index_flat(xp, m, xp.astype(gt, xp.uint64))) * (zx))
                    + (
                        (
                            utils._index_flat(
                                xp,
                                m,
                                xp.astype(
                                    (xp.full((), 1, dtype=xp.uint32, device=device))
                                    - (gt),
                                    xp.uint64,
                                ),
                            )
                        )
                        * (zy)
                    )
                )
                / (
                    ((utils._index_flat(xp, m, xp.astype(gt, xp.uint64))) * (zy))
                    + (
                        (
                            utils._index_flat(
                                xp,
                                m,
                                xp.astype(
                                    (xp.full((), 1, dtype=xp.uint32, device=device))
                                    - (gt),
                                    xp.uint64,
                                ),
                            )
                        )
                        * (zx)
                    )
                )
            ),
            z,
            ...,
            m=m,
            gt=gt,
            zx=zx,
            zy=zy,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        d = utils._apply_where_with_out(
            xp,
            cond,
            lambda ax, ay: (xp.astype(ax, xp.int32)) - (xp.astype(ay, xp.int32)),
            d,
            ...,
            ax=ax,
            ay=ay,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda d: (
                    (
                        utils._cast_bool(
                            xp,
                            (d)
                            < (xp.full((), 226492416, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (d)
                            > (xp.full((), -226492416, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                d=d,
            )
            if True:  # scope
                cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6):
                    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z2 = utils._apply_where_with_out(
                        xp, cond_0_1_0_1_2_3_4_5_6, lambda z: (z) * (z), z2, ..., z=z
                    )
                    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda z2: (z2) * (z2),
                        z4,
                        ...,
                        z2=z2,
                    )
                    z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z8 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda z4: (z4) * (z4),
                        z8,
                        ...,
                        z4=z4,
                    )
                    cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cn0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn, z2: (
                            (utils._index_flat(xp, cn, 0))
                            + ((z2) * (utils._index_flat(xp, cn, 1)))
                        ),
                        cn0,
                        ...,
                        cn=cn,
                        z2=z2,
                    )
                    cn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cn2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn, z2: (
                            (utils._index_flat(xp, cn, 2))
                            + ((z2) * (utils._index_flat(xp, cn, 3)))
                        ),
                        cn2,
                        ...,
                        cn=cn,
                        z2=z2,
                    )
                    cn4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cn4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn, z2: (
                            (utils._index_flat(xp, cn, 4))
                            + ((z2) * (utils._index_flat(xp, cn, 5)))
                        ),
                        cn4,
                        ...,
                        cn=cn,
                        z2=z2,
                    )
                    cn6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cn6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn: utils._index_flat(xp, cn, 6),
                        cn6,
                        ...,
                        cn=cn,
                    )
                    cn0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
                        cn0,
                        ...,
                        cn0=cn0,
                        z4=z4,
                        cn2=cn2,
                    )
                    cn4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn4, z4, cn6: (cn4) + ((z4) * (cn6)),
                        cn4,
                        ...,
                        cn4=cn4,
                        z4=z4,
                        cn6=cn6,
                    )
                    cn0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
                        cn0,
                        ...,
                        cn0=cn0,
                        z8=z8,
                        cn4=cn4,
                    )
                    cd0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cd0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd, z2: (
                            (utils._index_flat(xp, cd, 0))
                            + ((z2) * (utils._index_flat(xp, cd, 1)))
                        ),
                        cd0,
                        ...,
                        cd=cd,
                        z2=z2,
                    )
                    cd2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cd2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd, z2: (
                            (utils._index_flat(xp, cd, 2))
                            + ((z2) * (utils._index_flat(xp, cd, 3)))
                        ),
                        cd2,
                        ...,
                        cd=cd,
                        z2=z2,
                    )
                    cd4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cd4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd, z2: (
                            (utils._index_flat(xp, cd, 4))
                            + ((z2) * (utils._index_flat(xp, cd, 5)))
                        ),
                        cd4,
                        ...,
                        cd=cd,
                        z2=z2,
                    )
                    cd6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cd6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd: utils._index_flat(xp, cd, 6),
                        cd6,
                        ...,
                        cd=cd,
                    )
                    cd0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
                        cd0,
                        ...,
                        cd0=cd0,
                        z4=z4,
                        cd2=cd2,
                    )
                    cd4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd4, z4, cd6: (cd4) + ((z4) * (cd6)),
                        cd4,
                        ...,
                        cd4=cd4,
                        z4=z4,
                        cd6=cd6,
                    )
                    cd0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
                        cd0,
                        ...,
                        cd0=cd0,
                        z8=z8,
                        cd4=cd4,
                    )
                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda cn0, cd0: (cn0) / (cd0),
                        r,
                        ...,
                        cn0=cn0,
                        cd0=cd0,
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
                cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7,
                        lambda: xp.full((), 1, dtype=xp.float64, device=device),
                        r,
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

        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, sgn, gt: (
                (z) * (utils._index_flat(xp, sgn, xp.astype(gt, xp.uint64)))
            ),
            z,
            ...,
            z=z,
            sgn=sgn,
            gt=gt,
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, r, off, i_0: (
                ((z) * (r)) + (utils._index_flat(xp, off, xp.astype(i_0, xp.uint64)))
            ),
            r,
            ...,
            z=z,
            r=r,
            off=off,
            i_0=i_0,
        )
        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        res = utils._apply_where_with_out(xp, cond, lambda r: r, res, ..., r=r)
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda res: utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, res))
                            + (xp.full((), 8, dtype=xp.uint64, device=device))
                        )
                        & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                    )
                    <= (xp.full((), 16, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                res=res,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda ay, ax: (
                            (utils._cast_bool(xp, (ay) < (ax)))
                            & (
                                utils._cast_bool(
                                    xp,
                                    (
                                        ((ax) - (ay))
                                        >> (
                                            xp.full(
                                                (), 23, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    >= (
                                        xp.full((), 25, dtype=xp.uint32, device=device)
                                    ),
                                )
                            )
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8,
                        ...,
                        ay=ay,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                        if True:  # scope
                            tmp: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8,
                                lambda y, x: cr_atan2f_tiny(xp, device, y, x),
                                tmp,
                                ...,
                                y=y,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8,
                                    lambda tmp: tmp,
                                    out,
                                    ...,
                                    tmp=tmp,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_0_1_2_3_4_5_6_7_8 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_0_1_2_3_4_5_6_7_8,
                                            ...,
                                        )
                                    )

                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda cond_0_0_1_2, r_return: (cond_0_0_1_2) & (~(r_return)),
                        cond_0_0_1_2,
                        ...,
                        cond_0_0_1_2=cond_0_0_1_2,
                        r_return=r_return,
                    )

                zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda gt: utils._cast_bool(
                            xp, (gt) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        ...,
                        gt=gt,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_1_0_1_2_3_4_5_6_7_8_9: (
                                cond_0_1_0_1_2_3_4_5_6_7_8_9
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6_7_8_9=cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            zh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda zy, zx: (zy) / (zx),
                                zh,
                                ...,
                                zy=zy,
                                zx=zx,
                            )
                            zl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda zh, zx, zy: (
                                    (utils.mul_add_float64(xp, zh, -(zx), zy)) / (zx)
                                ),
                                zl,
                                ...,
                                zh=zh,
                                zx=zx,
                                zy=zy,
                            )

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_0_1_2, r_return: (
                                (cond_0_0_1_2) & (~(r_return))
                            ),
                            cond_0_0_1_2,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_1_0_1_2_3_4_5_6_7_8_9: (
                                ~(cond_0_1_0_1_2_3_4_5_6_7_8_9)
                            ),
                            cond_0_1_2_0_1_2_3,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6_7_8_9=cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3):
                            zh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2_3,
                                lambda zx, zy: (zx) / (zy),
                                zh,
                                ...,
                                zx=zx,
                                zy=zy,
                            )
                            zl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2_3,
                                lambda zh, zy, zx: (
                                    (utils.mul_add_float64(xp, zh, -(zy), zx)) / (zy)
                                ),
                                zl,
                                ...,
                                zh=zh,
                                zy=zy,
                                zx=zx,
                            )

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_0_1_2, r_return: (
                                (cond_0_0_1_2) & (~(r_return))
                            ),
                            cond_0_0_1_2,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                            r_return=r_return,
                        )

                z2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        l_z2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        l_z2l = [z2l]
                        tmp_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda zh, zl, l_z2l: muldd(
                                xp, device, zh, zl, zh, zl, l_z2l
                            ),
                            tmp_0,
                            ...,
                            zh=zh,
                            zl=zl,
                            l_z2l=l_z2l,
                        )
                        z2l = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda l_z2l: l_z2l[0],
                            z2l,
                            ...,
                            l_z2l=l_z2l,
                        )

                    z2h = utils._apply_where_with_out(
                        xp, cond_0_0_1_2, lambda tmp_0: tmp_0, z2h, ..., tmp_0=tmp_0
                    )

                c: utils.ShapedArray[
                    tuple[typing.Literal[40], typing.Literal[2]], Device, utils.float64
                ]
                c = xp.stack(
                    [
                        xp.stack(
                            [
                                xp.full((), 1, dtype=xp.float64, device=device),
                                xp.full(
                                    (),
                                    -0.000000000000000000000000000000006034105113719654,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.3333333333333333,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000018503717077066238,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full((), 0.2, dtype=xp.float64, device=device),
                                xp.full(
                                    (),
                                    -0.000000000000000011102230256966699,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.14285714285714285,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000007930162134830633,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.1111111111111111,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000061676357935771626,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.09090909090909091,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000025426360925238994,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.07692307692307693,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000005216116260152732,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.06666666666666664,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000456205480513682,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.058823529411763824,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000290158017430828,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.05263157894735034,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000002515669733109093,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.04761904761875132,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000032786459871661074,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.0434782608656151,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000033951136899150602,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.039999999956475886,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000001262645125488602,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.03703703663538395,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000015469136887193305,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.034482755481925906,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.000000000000000002812183241422658,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.03225804355224317,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000000998166885927735,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.030302909690048875,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000001322111133135553,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.028570826805415214,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000016374575570609296,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.02702440845884492,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000012528338898997392,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.02563103813441657,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000013347580130427276,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.02435670966750016,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000008028578337621395,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.02315631359312585,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000006774007900908042,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.021960417734285635,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000004369420730175486,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.02066372948753367,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000001599688981356234,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.01912761634951928,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000013408108738621395,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.017211481720974232,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000007658066883545631,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.014835857423477596,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000006115549692174211,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.012052934394111673,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000010126931117519799,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.009076576244808383,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.000000000000000000589946975978571,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.006232756105050901,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000026629260927335934,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.0038407035643938823,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.00000000000000000009065570834328326,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.002089999922772731,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000004969114300998653,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.0009875331386838958,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000000001927907395045121,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.00039754961813911674,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000000041635057550085634,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.0001332722208907158,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000000012579347687804957,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.000036117280107055734,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.0000000000000000000004651957202860685,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.000007588987332169887,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000000002613447837563105,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.0000011584880164363746,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.000000000000000000000051661868830718057,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    0.00000011418043936102905,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.0000000000000000000000024811320361098673,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                        xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.000000005449391793783651,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.00000000000000000000000006492957501809486,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        ),
                    ],
                    axis=0,
                )
                pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        l_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        l_pl = [pl]
                        tmp_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda z2h, z2l, c, l_pl: polydd(
                                xp,
                                device,
                                z2h,
                                z2l,
                                xp.full((), 40, dtype=xp.int32, device=device),
                                c,
                                l_pl,
                            ),
                            tmp_0_0,
                            ...,
                            z2h=z2h,
                            z2l=z2l,
                            c=c,
                            l_pl=l_pl,
                        )
                        pl = utils._apply_where_with_out(
                            xp, cond_0_0_1_2, lambda l_pl: l_pl[0], pl, ..., l_pl=l_pl
                        )

                    ph = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda tmp_0_0: tmp_0_0,
                        ph,
                        ...,
                        tmp_0_0=tmp_0_0,
                    )

                zh = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda zh, sgn, gt: (
                        (zh) * (utils._index_flat(xp, sgn, xp.astype(gt, xp.uint64)))
                    ),
                    zh,
                    ...,
                    zh=zh,
                    sgn=sgn,
                    gt=gt,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda zl, sgn, gt: (
                        (zl) * (utils._index_flat(xp, sgn, xp.astype(gt, xp.uint64)))
                    ),
                    zl,
                    ...,
                    zl=zl,
                    sgn=sgn,
                    gt=gt,
                )
                if True:  # scope
                    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        l_pl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        l_pl_0 = [pl]
                        tmp_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda zh, zl, ph, pl, l_pl_0: muldd(
                                xp, device, zh, zl, ph, pl, l_pl_0
                            ),
                            tmp_0_1,
                            ...,
                            zh=zh,
                            zl=zl,
                            ph=ph,
                            pl=pl,
                            l_pl_0=l_pl_0,
                        )
                        pl = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda l_pl_0: l_pl_0[0],
                            pl,
                            ...,
                            l_pl_0=l_pl_0,
                        )

                    ph = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda tmp_0_1: tmp_0_1,
                        ph,
                        ...,
                        tmp_0_1=tmp_0_1,
                    )

                sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                sh = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda ph, off, i_0: (
                        (ph) + (utils._index_flat(xp, off, xp.astype(i_0, xp.uint64)))
                    ),
                    sh,
                    ...,
                    ph=ph,
                    off=off,
                    i_0=i_0,
                )
                sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                sl = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda off, i_0, sh, ph, pl, offl: (
                        (
                            (
                                (
                                    (
                                        utils._index_flat(
                                            xp, off, xp.astype(i_0, xp.uint64)
                                        )
                                    )
                                    - (sh)
                                )
                                + (ph)
                            )
                            + (pl)
                        )
                        + (utils._index_flat(xp, offl, xp.astype(i_0, xp.uint64)))
                    ),
                    sl,
                    ...,
                    off=off,
                    i_0=i_0,
                    sh=sh,
                    ph=ph,
                    pl=pl,
                    offl=offl,
                )
                if True:  # scope
                    tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    if True:  # scope
                        e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        e_sl = [sl]
                        tmp_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda sh, sl, e_sl: fasttwosum(xp, device, sh, sl, e_sl),
                            tmp_0_0_1,
                            ...,
                            sh=sh,
                            sl=sl,
                            e_sl=e_sl,
                        )
                        sl = utils._apply_where_with_out(
                            xp, cond_0_0_1_2, lambda e_sl: e_sl[0], sl, ..., e_sl=e_sl
                        )

                    sh = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda tmp_0_0_1: tmp_0_0_1,
                        sh,
                        ...,
                        tmp_0_0_1=tmp_0_0_1,
                    )

                th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                th = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda sh: sh, th, ..., sh=sh
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda sh: utils._cast_bool(
                            xp,
                            (
                                (sh)
                                + (
                                    (sh)
                                    * (
                                        xp.full(
                                            (),
                                            0.0000000000000000008673617379884035,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            == (
                                (sh)
                                - (
                                    (sh)
                                    * (
                                        xp.full(
                                            (),
                                            0.0000000000000000008673617379884035,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            ),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                        sh=sh,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10):
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda sh, sl: utils._cast_bool(
                                    xp,
                                    ((sh) * (sl))
                                    < (xp.full((), 0, dtype=xp.float64, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3_4,
                                ...,
                                sh=sh,
                                sl=sl,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4):
                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda th: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, th))
                                        - (
                                            xp.astype(
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        (
                                                            utils._view_float64_as_uint64(
                                                                xp, th
                                                            )
                                                        )
                                                        & (
                                                            xp.full(
                                                                (),
                                                                268435455,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    == (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                xp.uint64,
                                            )
                                        ),
                                    ),
                                    th,
                                    ...,
                                    th=th,
                                )

                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                    (cond_0_1_0_1_2_3_4_5_6_7_8_9_10) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10=cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda sh, sl: utils._cast_bool(
                                    xp,
                                    ((sh) * (sl))
                                    > (xp.full((), 0, dtype=xp.float64, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3_4_5,
                                ...,
                                sh=sh,
                                sl=sl,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5):
                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda th: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, th))
                                        | (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    th,
                                    ...,
                                    th=th,
                                )

                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                    (cond_0_1_0_1_2_3_4_5_6_7_8_9_10) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10=cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                r_return=r_return,
                            )

                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda cond_0_0_1_2, r_return: (cond_0_0_1_2) & (~(r_return)),
                        cond_0_0_1_2,
                        ...,
                        cond_0_0_1_2=cond_0_0_1_2,
                        r_return=r_return,
                    )

                r = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda th: th, r, ..., th=th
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

        rf: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        rf = utils._apply_where_with_out(
            xp, cond, lambda r: xp.astype(r, xp.float32), rf, ..., r=r
        )
        if True:  # scope
            out = utils._apply_where_with_out(xp, cond, lambda rf: rf, out, ..., rf=rf)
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
