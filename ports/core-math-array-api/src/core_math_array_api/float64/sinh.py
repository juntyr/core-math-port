# Correctly rounded hyperbolic sine for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/sinh/sinh.c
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
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (xh) * (ch)
    l[0] = ((utils.mul_add_float64(xp, xh, ch, -(h))) + ((xh) * (cl))) + ((xl) * (ch))
    if True:  # scope
        out = h
        return out

    return out


def mulddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    ch = xp.asarray(ch, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (xh) * (ch)
    l[0] = (utils.mul_add_float64(xp, xh, ch, -(h))) + ((xl) * (ch))
    if True:  # scope
        out = h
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
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_cl = [cl]
            tmp = fasttwosum(
                xp,
                device,
                utils._index_flat(
                    xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                ),
                l[0],
                e_cl,
            )
            cl = e_cl[0]

        ch = tmp

    cl = (cl) + (
        utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1)
    )
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0 = (i := i - 1)
                if True:  # scope
                    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond = utils._cast_bool(
                        xp, (tmp_0) < (xp.full((), 0, dtype=xp.int32, device=device))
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
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    l_cl = [cl]
                    tmp_0_1 = muldd(xp, device, xh, xl, ch, cl, l_cl)
                    cl = l_cl[0]

                ch = tmp_0_1

            if True:  # scope
                tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_e = [e]
                    tmp_0_0 = fasttwosum(
                        xp,
                        device,
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                        ),
                        ch,
                        e_e,
                    )
                    e = e_e[0]

                ch = tmp_0_0

            cl = (
                (cl)
                + (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                    )
                )
            ) + (e)
            if xp.all(r_break):
                break

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def as_exp_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    t: utils.ShapedArray[Shape, Device, utils.float64],
    th: utils.ShapedArray[Shape, Device, utils.float64],
    tl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    t = xp.asarray(t, copy=True)
    th = xp.asarray(th, copy=True)
    tl = xp.asarray(tl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch: utils.ShapedArray[
        tuple[typing.Literal[3], typing.Literal[2]], Device, utils.float64
    ]
    ch = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000007180385960686095,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000001523885870582321,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009213309146126262,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2h = xp.full((), 0.00016922538588914904, dtype=xp.float64, device=device)
    l2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2l = xp.full((), 0.000000000000010256140314162804, dtype=xp.float64, device=device)
    l2ll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2ll = xp.full(
        (),
        0.00000000000000000000000000000032042720746546034,
        dtype=xp.float64,
        device=device,
    )
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx = (x) - ((l2h) * (t))
    dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxl = (l2l) * (t)
    dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxll = ((l2ll) * (t)) + (utils.mul_add_float64(xp, l2l, t, -(dxl)))
    dxh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxh = (dx) + (dxl)
    dxl = (((dx) - (dxh)) + (dxl)) + (dxll)
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fl = (dxh) * (
        (xp.full((), 0.041666666666666664, dtype=xp.float64, device=device))
        + (
            (dxh)
            * (
                (xp.full((), 0.008333333338507347, dtype=xp.float64, device=device))
                + (
                    (dxh)
                    * (
                        xp.full(
                            (), 0.0013888888882434365, dtype=xp.float64, device=device
                        )
                    )
                )
            )
        )
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl = [fl]
            tmp = polydd(
                xp,
                device,
                dxh,
                dxl,
                xp.full((), 3, dtype=xp.int32, device=device),
                ch,
                l_fl,
            )
            fl = l_fl[0]

        fh = tmp

    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0 = [fl]
            tmp_0 = muldd(xp, device, dxh, dxl, fh, fl, l_fl_0)
            fl = l_fl_0[0]

        fh = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1 = [fl]
            tmp_0_1 = muldd(xp, device, th, tl, fh, fl, l_fl_0_1)
            fl = l_fl_0_1[0]

        fh = tmp_0_1

    zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zh = (th) + (fh)
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zl = ((th) - (zh)) + (fh)
    uh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    uh = (zh) + (tl)
    ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ul = (((zh) - (uh)) + (tl)) + (zl)
    vh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    vh = (uh) + (fl)
    vl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    vl = (((uh) - (vh)) + (fl)) + (ul)
    l[0] = vl
    if True:  # scope
        out = vh
        return out

    return out


def as_sinh_zero[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch: utils.ShapedArray[
        tuple[typing.Literal[5], typing.Literal[2]], Device, utils.float64
    ]
    ch = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009251858538542912,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008333333333333333, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000011564823185149052,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001984126984126984, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000001720553633109976,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000027557319223985893, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000018069132505534607,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000025052108385441396, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000007738469464826113,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2l = utils.mul_add_float64(xp, x, x, -(x2))
    y2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    y2 = (x2) * (
        (xp.full((), 0.00000000016059043837926057, dtype=xp.float64, device=device))
        + (
            (x2)
            * (
                (
                    xp.full(
                        (),
                        0.0000000000007647161643548583,
                        dtype=xp.float64,
                        device=device,
                    )
                )
                + (
                    (x2)
                    * (
                        xp.full(
                            (),
                            0.0000000000000028135131492069468,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            )
        )
    )
    y1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_y2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_y2 = [y2]
            tmp = polydd(
                xp,
                device,
                x2,
                x2l,
                xp.full((), 5, dtype=xp.int32, device=device),
                ch,
                l_y2,
            )
            y2 = l_y2[0]

        y1 = tmp

    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_y2_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_y2_0 = [y2]
            tmp_0 = mulddd(xp, device, y1, y2, x, l_y2_0)
            y2 = l_y2_0[0]

        y1 = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_y2_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_y2_0_1 = [y2]
            tmp_0_1 = muldd(xp, device, y1, y2, x2, x2l, l_y2_0_1)
            y2 = l_y2_0_1[0]

        y1 = tmp_0_1

    y0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_y1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_y1 = [y1]
            tmp_0_0 = fasttwosum(xp, device, x, y1, e_y1)
            y1 = e_y1[0]

        y0 = tmp_0_0

    if True:  # scope
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_y2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_y2 = [y2]
            tmp_0_1_2 = fasttwosum(xp, device, y1, y2, e_y2)
            y2 = e_y2[0]

        y1 = tmp_0_1_2

    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = y1
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (
                (utils._view_float64_as_uint64(xp, t))
                & (xp.full((), 1048575, dtype=xp.uint64, device=device))
            )
            == (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond):
            w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            w = utils._apply_where_with_out(xp, cond, lambda y2: y2, w, ..., y2=y2)
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda w, t: utils._cast_bool(
                        xp,
                        (
                            (
                                (utils._view_float64_as_uint64(xp, w))
                                ^ (utils._view_float64_as_uint64(xp, t))
                            )
                            >> (xp.full((), 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0,
                    ...,
                    w=w,
                    t=t,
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
                                - (xp.full((), 1, dtype=xp.uint64, device=device)),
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
                                + (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            t,
                            ...,
                            t=t,
                        )

            y1 = utils._apply_where_with_out(xp, cond, lambda t: t, y1, ..., t=t)

    if True:  # scope
        out = (y0) + (y1)
        return out

    return out


def as_sinh_database[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    f: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    f = xp.asarray(f, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    db: utils.ShapedArray[
        tuple[typing.Literal[51], typing.Literal[3]], Device, utils.float64
    ]
    db = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.30299001755646715, dtype=xp.float64, device=device),
                    xp.full((), 0.3076472398520004, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000021377822382698318,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.31388071487577524, dtype=xp.float64, device=device),
                    xp.full((), 0.3190601423468649, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013877787807814457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.34514152056570635, dtype=xp.float64, device=device),
                    xp.full((), 0.35203481330285225, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000062592723192585165,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4201333991401245, dtype=xp.float64, device=device),
                    xp.full((), 0.43260271067188394, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000002465190328815662,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4296251699028713, dtype=xp.float64, device=device),
                    xp.full((), 0.4429642251623777, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000004930380657631324,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.45947351342208725, dtype=xp.float64, device=device),
                    xp.full((), 0.47581205771350993, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000017333369499485123,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4775966244944248, dtype=xp.float64, device=device),
                    xp.full((), 0.49596134150989307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000006066679324819793,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8202857465751042, dtype=xp.float64, device=device),
                    xp.full((), 0.9154214485698429, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000011555579666323415,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8324843825057703, dtype=xp.float64, device=device),
                    xp.full((), 0.9320279933884077, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000018970409952214273,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8773838938338423, dtype=xp.float64, device=device),
                    xp.full((), 0.9943656656548412, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000035629703971163863,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.185016339536633, dtype=xp.float64, device=device),
                    xp.full((), 1.4824995398105343, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000005700752635386218,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2499400805943286, dtype=xp.float64, device=device),
                    xp.full((), 1.601805929940096, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000010785207688568521,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.26938426471358, dtype=xp.float64, device=device),
                    xp.full((), 1.638828050846657, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000009860761315262648,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4503004414888254, dtype=xp.float64, device=device),
                    xp.full((), 2.01494785001618, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000019721522630525295,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.714397862380115, dtype=xp.float64, device=device),
                    xp.full((), 2.6866292599310433, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000019721522630525295,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8606010575067835, dtype=xp.float64, device=device),
                    xp.full((), 3.1360099384712994, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000008743721947518051,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.9656974021850588, dtype=xp.float64, device=device),
                    xp.full((), 3.499916026812682, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000008088905766426391,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.4011654868547234, dtype=xp.float64, device=device),
                    xp.full((), 5.47270947657074, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000313541394946242,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.6925353234887788, dtype=xp.float64, device=device),
                    xp.full((), 7.350681906936157, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000019721522630525295,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.0940598027467026, dtype=xp.float64, device=device),
                    xp.full((), 11.010582167899472, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000034358590207868288,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.4705864249662364, dtype=xp.float64, device=device),
                    xp.full((), 16.062247485775032, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000010877652325899108,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.315635076388645, dtype=xp.float64, device=device),
                    xp.full((), 2043.6400519132815, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000032343297114061484,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 9.960078282661085, dtype=xp.float64, device=device),
                    xp.full((), 10582.226207531126, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000008077935669463161,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 10.114268934199528, dtype=xp.float64, device=device),
                    xp.full((), 12346.424080601417, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000008077935669463161,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 17.388333161299133, dtype=xp.float64, device=device),
                    xp.full((), 17808492.010525286, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000006462348535570529,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 18.05532709027637, dtype=xp.float64, device=device),
                    xp.full((), 34697559.45436618, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000026560252481194873,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 25.165468674093525, dtype=xp.float64, device=device),
                    xp.full((), 42480946450.22329, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000006776263578034403,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 26.11839399977529, dtype=xp.float64, device=device),
                    xp.full((), 110165191726.13094, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000014690727678941772,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 28.033688490833303, dtype=xp.float64, device=device),
                    xp.full((), 747904632603.6691, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000002117582368135751,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 30.26039953391218, dtype=xp.float64, device=device),
                    xp.full((), 6932574447934.166, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000003091670257478196,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 32.607090268654645, dtype=xp.float64, device=device),
                    xp.full((), 72451833254484.55, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000007331917191433224,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 36.21680092007135, dtype=xp.float64, device=device),
                    xp.full((), 2677483456477309.5, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000022941717969793274,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 39.248194185756915, dtype=xp.float64, device=device),
                    xp.full((), 55493761569770220, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000012698175844150228,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 39.567072919844186, dtype=xp.float64, device=device),
                    xp.full((), 76336358444148220, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000020539125955565396,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 60.06174039698168, dtype=xp.float64, device=device),
                    xp.full(
                        (), 60736873485752580000000000, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005960464477539063, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 62.89131983565637, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        1028781553530319000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.000030517578125, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 89.11403663154066, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        251596371543749560000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -1081344, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 94.5946582241399, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        60382082695090390000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 905969664, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 143.5266815223847, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        107600873118828960000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        6833429016855299000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 170.40063412375622, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        50469048511828030000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        49000660836615140000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 170.71172754077605, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        68886048241233220000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        2809371221299268000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 188.63649973560388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        4195279742863512500000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -184879957122359220000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 301.663664262519, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        51266631668140580000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        1136345103109924200000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 340.8075257062713, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        5126226715920517000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -178540340577412500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 414.48199762232366, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        508410393074414700000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        25573364124188610000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 455.12664958584196, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        228014510949167370000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -1353273269398593500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 470.2797657541442, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        868714803221673300000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -1207667975942893200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 491.59797410203873, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        1574916277539702700000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -33455469274103006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 535.5022871124662, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        18393244496703260000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        409037620176955840000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 589.8601769026294, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        7447147019077431000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -246525122539392550000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 661.0515291649695, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        61659695317018190000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -2206799380342006600000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 50, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond = utils._cast_bool(xp, (a) > (b))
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond,
                            ...,
                        )

            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._cast_bool(
                    xp,
                    (
                        utils._index_flat(
                            xp, utils._index_flat(xp, db, xp.astype(m, xp.uint64)), 0
                        )
                    )
                    < (ax),
                )
                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = cond_0
                    if xp.any(cond_0_0):
                        a = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda m: (
                                (m) + (xp.full((), 1, dtype=xp.int32, device=device))
                            ),
                            a,
                            ...,
                            m=m,
                        )

                if True:  # scope
                    cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0_1 = ~(cond_0)
                    if xp.any(cond_0_0_1):
                        if True:  # scope
                            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1,
                                lambda db, m, ax: utils._cast_bool(
                                    xp,
                                    (
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp, db, xp.astype(m, xp.uint64)
                                            ),
                                            0,
                                        )
                                    )
                                    == (ax),
                                ),
                                cond_0_0_0,
                                ...,
                                db=db,
                                m=m,
                                ax=ax,
                            )
                            if True:  # scope
                                cond_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda cond_0_0_0: cond_0_0_0,
                                    cond_0_1,
                                    ...,
                                    cond_0_0_0=cond_0_0_0,
                                )
                                if xp.any(cond_0_1):
                                    f = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda x, db, m: (
                                            (
                                                (
                                                    xp.copysign(
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        ),
                                                        x,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        utils._index_flat(
                                                            xp,
                                                            db,
                                                            xp.astype(m, xp.uint64),
                                                        ),
                                                        1,
                                                    )
                                                )
                                            )
                                            + (
                                                (
                                                    xp.copysign(
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        ),
                                                        x,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        utils._index_flat(
                                                            xp,
                                                            db,
                                                            xp.astype(m, xp.uint64),
                                                        ),
                                                        2,
                                                    )
                                                )
                                            )
                                        ),
                                        f,
                                        ...,
                                        x=x,
                                        db=db,
                                        m=m,
                                    )
                                    if True:  # scope
                                        r_break = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_break,
                                            ...,
                                        )
                                        if xp.all(r_break):
                                            break

                                        cond_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1,
                                            ...,
                                        )

                                cond_0_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda cond_0_0_1, r_break: (
                                        (cond_0_0_1) & (~(r_break))
                                    ),
                                    cond_0_0_1,
                                    ...,
                                    cond_0_0_1=cond_0_0_1,
                                    r_break=r_break,
                                )

                            if True:  # scope
                                cond_0_1_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda cond_0_0_0: ~(cond_0_0_0),
                                    cond_0_1_0,
                                    ...,
                                    cond_0_0_0=cond_0_0_0,
                                )
                                if xp.any(cond_0_1_0):
                                    b = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda m: (
                                            (m)
                                            - (
                                                xp.full(
                                                    (), 1, dtype=xp.int32, device=device
                                                )
                                            )
                                        ),
                                        b,
                                        ...,
                                        m=m,
                                    )

                                cond_0_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda cond_0_0_1, r_break: (
                                        (cond_0_0_1) & (~(r_break))
                                    ),
                                    cond_0_0_1,
                                    ...,
                                    cond_0_0_1=cond_0_0_1,
                                    r_break=r_break,
                                )

            m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
            if xp.all(r_break):
                break

    if True:  # scope
        out = f
        return out

    return out


def sinh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded hyperbolic sine for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = sinh_impl(xp, device, x)
    return out


def sinh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t0: utils.ShapedArray[
        tuple[typing.Literal[64], typing.Literal[2]], Device, utils.float64
    ]
    t0 = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000001523477860336858,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000051092250289734445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000000760083887402709,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008551889705537964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000017593257387720916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007899853966841582,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006656660436056593,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003046782079812471,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000052660368715706944,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000010410278456845571,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005165856758795456,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008912812676025407,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003250710218863828,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003829204836924094,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005554203254218078,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003982015231465646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006644981499252301,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007712630692681488,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000018987816313025296,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000004658027591836937,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000067113898212968784,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000002667932131342186,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001713594918243561,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000025382502794888315,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007181536135519455,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002858731210038861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008927282594831731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007700948379802988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009593797919118849,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3690024229745905, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006770511658794785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009614213209051323,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009667293313452913,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012031642489053654,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003023758134993988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005600377186075217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000034839945568927964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000014192920154284036,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000001016455327754295,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000011024941712342561,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5255981507445384, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000794983480969762,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000037812070533575275,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000010136916471278304,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010094406542311962,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.593142151342267, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000024707192569797888,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006712955084707083,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010125679913674774,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005890992696713101,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.6636765803267364, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008199010020581498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000080237193703977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000018513804182631107,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003164389299292957,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002960140695448874,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006429731796556571,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001822745842791209,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009969531538920349,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8142521755003989, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000032831072242456266,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009761887490727594,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006122763413004143,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000340340353521653,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010619946056195964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000010332385960676326,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008960767791036667,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.9571441241754002, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000040388753109278167,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    t1: utils.ShapedArray[
        tuple[typing.Literal[64], typing.Literal[2]], Device, utils.float64
    ]
    t1 = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009336185335478462,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0001692397053021, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000005141333931318957,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0003385080526823, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006962424022020573,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0005078050469876, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005115123297685667,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0006771306930664, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008422990024586488,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0008464849957674, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000028245220747761684,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.001015867959941, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007180424565592133,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0011852795904375, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000018973728416792996,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0013547198921082, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000906044106726912,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0015241888698057, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000717327634990032,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0016936865283832, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000013307196246722662,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0018632128726943, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002572692594322112,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.002032767907594, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003929937785484517,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.002202351637938, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008461377247994717,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0023719640685822, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000419488324163994,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0025416052043845, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000036366159286922646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0027112750502025, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002610944063243938,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0028809736108952, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000017530784779823324,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0030507008913223, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005753923525628267,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0032204568963443, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000008684922005117958,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0033902416308227, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009490035430981776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0035600550996193, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000008710380605818421,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0037298973075977, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000034958916958571545,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.003899768259621, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009753787549840241,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.004069667960554, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010576221196292857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0042395964152628, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000004209188738127126,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0044095536286128, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000016700166857554785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0045795396054717, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000016231463554124514,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0047495543507072, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000023028539278028114,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.004919597869188, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000016418046976773032,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0050896701657839, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003726698431828413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.005259771245365, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009499186535455033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0054299011128027, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000008680931314444582,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0056000597729693, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000040005474910301175,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.005770247230737, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007190499111509974,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.00594046349098, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000013908068671065786,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.006110708558573, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000814020864257305,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.006280982438391, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005762151043749534,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.00645128513531, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006745278477310458,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0066216166542072, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000018998557240346293,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0067919769999607, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009637430032316406,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.006962366177449, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012528654462453979,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0071327841915512, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003020578887843694,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.007303231047148, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000048693942586085655,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0074737067491204, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005224029937687454,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0076442113023503, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009361543551478456,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0078147447117207, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000865251323306195,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.007985306982115, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003252058756084308,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0081558981184175, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009917232268060916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0083265181255139, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007136047404162522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0084971670082898, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000017268683712243217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0086678447716324, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006619954693673941,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0088385514204294, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000356545690151302,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0090092869595693, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003717310013708818,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0091800513939415, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007062572406825526,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0093508447284363, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000001432141230342882,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0095216669679448, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001566818801313411,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0096925181173586, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000011043695780393687,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0098633981815708, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005767317427160398,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0100343071654745, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000048354849784403835,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0102052450739643, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007015121289715441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0103762119119353, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007161802873619573,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0105472076842836, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000010504659134084051,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.010718232395906, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = xp.full((), 5909.278887481194, dtype=xp.float64, device=device)
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    v0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v0 = utils.mul_add_float64(
        xp, ax, s, xp.full((), 100663296.5, dtype=xp.float64, device=device)
    )
    jt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    jt = v0
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = v0
    tt: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    tt = xp.full((), 18446744073642442752, dtype=xp.uint64, device=device)
    v = utils._view_uint64_as_float64(xp, (utils._view_float64_as_uint64(xp, v)) & (tt))
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = (v) - (xp.full((), 100663296, dtype=xp.float64, device=device))
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = ax
    aix: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    aix = utils._view_float64_as_uint64(xp, ix)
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
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    < (
                        xp.full((), 4598175219545276416, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda aix: utils._cast_bool(
                            xp,
                            (aix)
                            < (
                                xp.full(
                                    (),
                                    4492080543488425719,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1,
                        ...,
                        aix=aix,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: utils.mul_add_float64(
                                    xp,
                                    x,
                                    xp.full(
                                        (),
                                        0.000000000000000027755575615628914,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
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

                c: utils.ShapedArray[tuple[typing.Literal[5]], Device, utils.float64]
                c = xp.stack(
                    [
                        xp.full(
                            (), 0.16666666666666666, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.008333333333335132, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00019841269832592963, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000027557330544555877,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.000000025059397415904265,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                )
                x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x2 = utils._apply_where_with_out(
                    xp, cond_0, lambda x: (x) * (x), x2, ..., x=x
                )
                x3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x3 = utils._apply_where_with_out(
                    xp, cond_0, lambda x2, x: (x2) * (x), x3, ..., x2=x2, x=x
                )
                x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x4 = utils._apply_where_with_out(
                    xp, cond_0, lambda x2: (x2) * (x2), x4, ..., x2=x2
                )
                p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                p = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x3, c, x2, x4: (
                        (x3)
                        * (
                            (
                                (utils._index_flat(xp, c, 0))
                                + ((x2) * (utils._index_flat(xp, c, 1)))
                            )
                            + (
                                (x4)
                                * (
                                    (
                                        (utils._index_flat(xp, c, 2))
                                        + ((x2) * (utils._index_flat(xp, c, 3)))
                                    )
                                    + ((x4) * (utils._index_flat(xp, c, 4)))
                                )
                            )
                        )
                    ),
                    p,
                    ...,
                    x3=x3,
                    c=c,
                    x2=x2,
                    x4=x4,
                )
                e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x3: (
                        (x3)
                        * (
                            xp.full(
                                (),
                                0.0000000000000001942890293094024,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    e,
                    ...,
                    x3=x3,
                )
                lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                lb = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x, p, e: (x) + ((p) - (e)),
                    lb,
                    ...,
                    x=x,
                    p=p,
                    e=e,
                )
                ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x, p, e: (x) + ((p) + (e)),
                    ub,
                    ...,
                    x=x,
                    p=p,
                    e=e,
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                        cond_0_1_0,
                        ...,
                        lb=lb,
                        ub=ub,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda lb: lb, out, ..., lb=lb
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
                    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp, cond_0, lambda x: as_sinh_zero(xp, device, x), tmp, ..., x=x
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0, lambda tmp: tmp, out, ..., tmp=tmp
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
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full((), 4649460627574225021, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda aix: utils._cast_bool(
                            xp,
                            (aix)
                            >= (
                                xp.full(
                                    (),
                                    9218868437227405312,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0_1,
                        ...,
                        aix=aix,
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
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: (
                            (
                                xp.copysign(
                                    xp.full(
                                        (),
                                        89884656743115800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    x,
                                )
                            )
                            * (xp.full((), 2, dtype=xp.float64, device=device))
                        ),
                        out,
                        ...,
                        x=x,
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

        il: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        il = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, jt))
                    << (xp.full((), 14, dtype=xp.uint64, device=device))
                )
                >> (xp.full((), 40, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            il,
            ...,
            jt=jt,
        )
        jl: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jl = utils._apply_where_with_out(xp, cond, lambda il: -(il), jl, ..., il=il)
        i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda il: (il) & (xp.full((), 63, dtype=xp.int64, device=device)),
            i1,
            ...,
            il=il,
        )
        i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda il: (
                ((il) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            il=il,
        )
        ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ie = utils._apply_where_with_out(
            xp,
            cond,
            lambda il: (il) >> (xp.full((), 12, dtype=xp.int64, device=device)),
            ie,
            ...,
            il=il,
        )
        j1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda jl: (jl) & (xp.full((), 63, dtype=xp.int64, device=device)),
            j1,
            ...,
            jl=jl,
        )
        j0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda jl: (
                ((jl) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            j0,
            ...,
            jl=jl,
        )
        je: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        je = utils._apply_where_with_out(
            xp,
            cond,
            lambda jl: (jl) >> (xp.full((), 12, dtype=xp.int64, device=device)),
            je,
            ...,
            jl=jl,
        )
        sp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sp = utils._apply_where_with_out(
            xp,
            cond,
            lambda ie: utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full((), 1022, dtype=xp.int64, device=device)) + (ie),
                        xp.uint64,
                    )
                )
                << (xp.full((), 52, dtype=xp.uint64, device=device)),
            ),
            sp,
            ...,
            ie=ie,
        )
        sm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sm = utils._apply_where_with_out(
            xp,
            cond,
            lambda je: utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full((), 1022, dtype=xp.int64, device=device)) + (je),
                        xp.uint64,
                    )
                )
                << (xp.full((), 52, dtype=xp.uint64, device=device)),
            ),
            sm,
            ...,
            je=je,
        )
        t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t0h = utils._apply_where_with_out(
            xp,
            cond,
            lambda t0, i0: utils._index_flat(
                xp, utils._index_flat(xp, t0, xp.astype(i0, xp.uint64)), 1
            ),
            t0h,
            ...,
            t0=t0,
            i0=i0,
        )
        t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t0l = utils._apply_where_with_out(
            xp,
            cond,
            lambda t0, i0: utils._index_flat(
                xp, utils._index_flat(xp, t0, xp.astype(i0, xp.uint64)), 0
            ),
            t0l,
            ...,
            t0=t0,
            i0=i0,
        )
        t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t1h = utils._apply_where_with_out(
            xp,
            cond,
            lambda t1, i1: utils._index_flat(
                xp, utils._index_flat(xp, t1, xp.astype(i1, xp.uint64)), 1
            ),
            t1h,
            ...,
            t1=t1,
            i1=i1,
        )
        t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t1l = utils._apply_where_with_out(
            xp,
            cond,
            lambda t1, i1: utils._index_flat(
                xp, utils._index_flat(xp, t1, xp.astype(i1, xp.uint64)), 0
            ),
            t1l,
            ...,
            t1=t1,
            i1=i1,
        )
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        th = utils._apply_where_with_out(
            xp, cond, lambda t0h, t1h: (t0h) * (t1h), th, ..., t0h=t0h, t1h=t1h
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl = utils._apply_where_with_out(
            xp,
            cond,
            lambda t0h, t1l, t1h, t0l, th: (
                (((t0h) * (t1l)) + ((t1h) * (t0l)))
                + (utils.mul_add_float64(xp, t0h, t1h, -(th)))
            ),
            tl,
            ...,
            t0h=t0h,
            t1l=t1l,
            t1h=t1h,
            t0l=t0l,
            th=th,
        )
        l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l2h = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (), 0.00016922538588914904, dtype=xp.float64, device=device
            ),
            l2h,
            ...,
        )
        l2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l2l = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (), 0.000000000000010256140314162804, dtype=xp.float64, device=device
            ),
            l2l,
            ...,
        )
        dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx = utils._apply_where_with_out(
            xp,
            cond,
            lambda ax, l2h, t, l2l: ((ax) - ((l2h) * (t))) + ((l2l) * (t)),
            dx,
            ...,
            ax=ax,
            l2h=l2h,
            t=t,
            l2l=l2l,
        )
        dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx2 = utils._apply_where_with_out(
            xp, cond, lambda dx: (dx) * (dx), dx2, ..., dx=dx
        )
        mx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        mx = utils._apply_where_with_out(xp, cond, lambda dx: -(dx), mx, ..., dx=dx)
        ch: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
        ch = xp.stack(
            [
                xp.full((), 1, dtype=xp.float64, device=device),
                xp.full((), 0.5, dtype=xp.float64, device=device),
                xp.full((), 0.1666666668218872, dtype=xp.float64, device=device),
                xp.full((), 0.041666666640865824, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        pp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        pp = utils._apply_where_with_out(
            xp,
            cond,
            lambda dx, ch, dx2: (
                (dx)
                * (
                    (
                        (utils._index_flat(xp, ch, 0))
                        + ((dx) * (utils._index_flat(xp, ch, 1)))
                    )
                    + (
                        (dx2)
                        * (
                            (utils._index_flat(xp, ch, 2))
                            + ((dx) * (utils._index_flat(xp, ch, 3)))
                        )
                    )
                )
            ),
            pp,
            ...,
            dx=dx,
            ch=ch,
            dx2=dx2,
        )
        rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full((), 4617315517961601024, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1,
                ...,
                aix=aix,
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
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda aix: utils._cast_bool(
                                xp,
                                (aix)
                                > (
                                    xp.full(
                                        (),
                                        4630367062351886330,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            aix=aix,
                        )
                        if xp.any(cond_0_1_2):
                            sp = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ie: utils._view_uint64_as_float64(
                                    xp,
                                    xp.astype(
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    1021,
                                                    dtype=xp.int64,
                                                    device=device,
                                                )
                                            )
                                            + (ie)
                                        )
                                        << (
                                            xp.full(
                                                (), 52, dtype=xp.int64, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                ),
                                sp,
                                ...,
                                ie=ie,
                            )
                            rh = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda th: th, rh, ..., th=th
                            )
                            rl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda tl, th, pp: (tl) + ((th) * (pp)),
                                rl,
                                ...,
                                tl=tl,
                                th=th,
                                pp=pp,
                            )
                            rh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda rh, x: (
                                    (rh)
                                    * (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                rh,
                                ...,
                                rh=rh,
                                x=x,
                            )
                            rl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda rl, x: (
                                    (rl)
                                    * (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                rl,
                                ...,
                                rl=rl,
                                x=x,
                            )
                            e_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            e_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda th: (
                                    (
                                        xp.full(
                                            (),
                                            0.00000000000000000012001398071409368,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    * (th)
                                ),
                                e_0,
                                ...,
                                th=th,
                            )
                            lb_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            lb_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda rh, rl, e_0: (rh) + ((rl) - (e_0)),
                                lb_0,
                                ...,
                                rh=rh,
                                rl=rl,
                                e_0=e_0,
                            )
                            ub_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ub_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda rh, rl, e_0: (rh) + ((rl) + (e_0)),
                                ub_0,
                                ...,
                                rh=rh,
                                rl=rl,
                                e_0=e_0,
                            )
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda lb_0, ub_0: utils._cast_bool(
                                        xp, (lb_0) == (ub_0)
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    lb_0=lb_0,
                                    ub_0=ub_0,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda lb_0, sp: (
                                                ((lb_0) * (sp))
                                                * (
                                                    xp.full(
                                                        (),
                                                        2,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            ),
                                            out,
                                            ...,
                                            lb_0=lb_0,
                                            sp=sp,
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

                                cond_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda cond_0_1_2, r_return: (
                                        (cond_0_1_2) & (~(r_return))
                                    ),
                                    cond_0_1_2,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                tmp_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    l_tl: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    l_tl = [tl]
                                    tmp_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda ax, t, th, tl, l_tl: as_exp_accurate(
                                            xp, device, ax, t, th, tl, l_tl
                                        ),
                                        tmp_0,
                                        ...,
                                        ax=ax,
                                        t=t,
                                        th=th,
                                        tl=tl,
                                        l_tl=l_tl,
                                    )
                                    tl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda l_tl: l_tl[0],
                                        tl,
                                        ...,
                                        l_tl=l_tl,
                                    )

                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda tmp_0: tmp_0,
                                    th,
                                    ...,
                                    tmp_0=tmp_0,
                                )

                            if True:  # scope
                                tmp_0_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_tl: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_tl = [tl]
                                    tmp_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda th, tl, e_tl: fasttwosum(
                                            xp, device, th, tl, e_tl
                                        ),
                                        tmp_0_0,
                                        ...,
                                        th=th,
                                        tl=tl,
                                        e_tl=e_tl,
                                    )
                                    tl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda e_tl: e_tl[0],
                                        tl,
                                        ...,
                                        e_tl=e_tl,
                                    )

                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda tmp_0_0: tmp_0_0,
                                    th,
                                    ...,
                                    tmp_0_0=tmp_0_0,
                                )

                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda th, x: (
                                    (th)
                                    * (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                th,
                                ...,
                                th=th,
                                x=x,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda tl, x: (
                                    (tl)
                                    * (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                tl,
                                ...,
                                tl=tl,
                                x=x,
                            )
                            ul: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ul = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda tl: tl, ul, ..., tl=tl
                            )
                            ml: utils.ShapedArray[Shape, Device, utils.int64] = (
                                xp.zeros((), dtype=xp.int64, device=device)
                            )
                            ml = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ul: xp.astype(
                                    (
                                        (utils._view_float64_as_uint64(xp, ul))
                                        + (
                                            xp.full(
                                                (), 8, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    & (
                                        xp.full(
                                            (), 1048575, dtype=xp.uint64, device=device
                                        )
                                    ),
                                    xp.int64,
                                ),
                                ml,
                                ...,
                                ul=ul,
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda th, tl: (th) + (tl),
                                th,
                                ...,
                                th=th,
                                tl=tl,
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda th: (
                                    (th)
                                    * (xp.full((), 2, dtype=xp.float64, device=device))
                                ),
                                th,
                                ...,
                                th=th,
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda th, sp: (th) * (sp),
                                th,
                                ...,
                                th=th,
                                sp=sp,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ml: utils._cast_bool(
                                        xp,
                                        (ml)
                                        <= (
                                            xp.full(
                                                (), 16, dtype=xp.int64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0,
                                    ...,
                                    ml=ml,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        tmp_0_1: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        tmp_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda x, th: as_sinh_database(
                                                xp, device, x, th
                                            ),
                                            tmp_0_1,
                                            ...,
                                            x=x,
                                            th=th,
                                        )
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda tmp_0_1: tmp_0_1,
                                                out,
                                                ...,
                                                tmp_0_1=tmp_0_1,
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

                                cond_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda cond_0_1_2, r_return: (
                                        (cond_0_1_2) & (~(r_return))
                                    ),
                                    cond_0_1_2,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_2, lambda th: th, out, ..., th=th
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

                    q0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    q0h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda t0, j0: utils._index_flat(
                            xp, utils._index_flat(xp, t0, xp.astype(j0, xp.uint64)), 1
                        ),
                        q0h,
                        ...,
                        t0=t0,
                        j0=j0,
                    )
                    q1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    q1h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda t1, j1: utils._index_flat(
                            xp, utils._index_flat(xp, t1, xp.astype(j1, xp.uint64)), 1
                        ),
                        q1h,
                        ...,
                        t1=t1,
                        j1=j1,
                    )
                    qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    qh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda q0h, q1h: (q0h) * (q1h),
                        qh,
                        ...,
                        q0h=q0h,
                        q1h=q1h,
                    )
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda th, sp: (th) * (sp),
                        th,
                        ...,
                        th=th,
                        sp=sp,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda tl, sp: (tl) * (sp),
                        tl,
                        ...,
                        tl=tl,
                        sp=sp,
                    )
                    qh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda qh, sm: (qh) * (sm),
                        qh,
                        ...,
                        qh=qh,
                        sm=sm,
                    )
                    pm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    pm = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda mx, ch, dx2: (
                            (mx)
                            * (
                                (
                                    (utils._index_flat(xp, ch, 0))
                                    + ((mx) * (utils._index_flat(xp, ch, 1)))
                                )
                                + (
                                    (dx2)
                                    * (
                                        (utils._index_flat(xp, ch, 2))
                                        + ((mx) * (utils._index_flat(xp, ch, 3)))
                                    )
                                )
                            )
                        ),
                        pm,
                        ...,
                        mx=mx,
                        ch=ch,
                        dx2=dx2,
                    )
                    em: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    em = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda qh, pm: (qh) + ((qh) * (pm)),
                        em,
                        ...,
                        qh=qh,
                        pm=pm,
                    )
                    rh = utils._apply_where_with_out(
                        xp, cond_0_1_0_1_2, lambda th: th, rh, ..., th=th
                    )
                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda tl, em, th, pp: ((tl) - (em)) + ((th) * (pp)),
                        rl,
                        ...,
                        tl=tl,
                        em=em,
                        th=th,
                        pp=pp,
                    )
                    rh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh, x: (
                            (rh)
                            * (
                                xp.copysign(
                                    xp.full((), 1, dtype=xp.float64, device=device), x
                                )
                            )
                        ),
                        rh,
                        ...,
                        rh=rh,
                        x=x,
                    )
                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rl, x: (
                            (rl)
                            * (
                                xp.copysign(
                                    xp.full((), 1, dtype=xp.float64, device=device), x
                                )
                            )
                        ),
                        rl,
                        ...,
                        rl=rl,
                        x=x,
                    )
                    e_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    e_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh: (
                            (
                                xp.full(
                                    (),
                                    0.00000000000000000012202568396382264,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (rh)
                        ),
                        e_0_1,
                        ...,
                        rh=rh,
                    )
                    lb_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh, rl, e_0_1: (rh) + ((rl) - (e_0_1)),
                        lb_0_1,
                        ...,
                        rh=rh,
                        rl=rl,
                        e_0_1=e_0_1,
                    )
                    ub_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh, rl, e_0_1: (rh) + ((rl) + (e_0_1)),
                        ub_0_1,
                        ...,
                        rh=rh,
                        rl=rl,
                        e_0_1=e_0_1,
                    )
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda lb_0_1, ub_0_1: utils._cast_bool(
                                xp, (lb_0_1) == (ub_0_1)
                            ),
                            cond_0_1_2_0,
                            ...,
                            lb_0_1=lb_0_1,
                            ub_0_1=ub_0_1,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda lb_0_1: lb_0_1,
                                    out,
                                    ...,
                                    lb_0_1=lb_0_1,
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
                        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_tl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_tl_0 = [tl]
                            tmp_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda ax, t, th, tl, l_tl_0: as_exp_accurate(
                                    xp, device, ax, t, th, tl, l_tl_0
                                ),
                                tmp_0_1_2,
                                ...,
                                ax=ax,
                                t=t,
                                th=th,
                                tl=tl,
                                l_tl_0=l_tl_0,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda l_tl_0: l_tl_0[0],
                                tl,
                                ...,
                                l_tl_0=l_tl_0,
                            )

                        th = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda tmp_0_1_2: tmp_0_1_2,
                            th,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
                        )

                    if True:  # scope
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda aix: utils._cast_bool(
                                xp,
                                (aix)
                                > (
                                    xp.full(
                                        (),
                                        4629531531950843494,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_0_0,
                            ...,
                            aix=aix,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda cond_0_0_0: cond_0_0_0,
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                rh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda th, qh: (th) - (qh),
                                    rh,
                                    ...,
                                    th=th,
                                    qh=qh,
                                )
                                rl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda th, rh, qh, tl: (
                                        (((th) - (rh)) - (qh)) + (tl)
                                    ),
                                    rl,
                                    ...,
                                    th=th,
                                    rh=rh,
                                    qh=qh,
                                    tl=tl,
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
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda cond_0_0_0: ~(cond_0_0_0),
                                cond_0_1_2_0_1_2,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                qh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda q0h, q1h: (q0h) * (q1h),
                                    qh,
                                    ...,
                                    q0h=q0h,
                                    q1h=q1h,
                                )
                                q0l: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                q0l = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda t0, j0: utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp, t0, xp.astype(j0, xp.uint64)
                                        ),
                                        0,
                                    ),
                                    q0l,
                                    ...,
                                    t0=t0,
                                    j0=j0,
                                )
                                q1l: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                q1l = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda t1, j1: utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp, t1, xp.astype(j1, xp.uint64)
                                        ),
                                        0,
                                    ),
                                    q1l,
                                    ...,
                                    t1=t1,
                                    j1=j1,
                                )
                                ql: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                ql = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda q0h, q1l, q1h, q0l, qh: (
                                        (((q0h) * (q1l)) + ((q1h) * (q0l)))
                                        + (utils.mul_add_float64(xp, q0h, q1h, -(qh)))
                                    ),
                                    ql,
                                    ...,
                                    q0h=q0h,
                                    q1l=q1l,
                                    q1h=q1h,
                                    q0l=q0l,
                                    qh=qh,
                                )
                                qh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda qh, sm: (qh) * (sm),
                                    qh,
                                    ...,
                                    qh=qh,
                                    sm=sm,
                                )
                                ql = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda ql, sm: (ql) * (sm),
                                    ql,
                                    ...,
                                    ql=ql,
                                    sm=sm,
                                )
                                if True:  # scope
                                    tmp_0_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_ql: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_ql = [ql]
                                        tmp_0_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda ax, t, qh, ql, l_ql: as_exp_accurate(
                                                xp, device, -(ax), -(t), qh, ql, l_ql
                                            ),
                                            tmp_0_0_1,
                                            ...,
                                            ax=ax,
                                            t=t,
                                            qh=qh,
                                            ql=ql,
                                            l_ql=l_ql,
                                        )
                                        ql = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda l_ql: l_ql[0],
                                            ql,
                                            ...,
                                            l_ql=l_ql,
                                        )

                                    qh = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda tmp_0_0_1: tmp_0_0_1,
                                        qh,
                                        ...,
                                        tmp_0_0_1=tmp_0_0_1,
                                    )

                                rh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda th, qh: (th) - (qh),
                                    rh,
                                    ...,
                                    th=th,
                                    qh=qh,
                                )
                                rl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda th, rh, qh, ql, tl: (
                                        ((((th) - (rh)) - (qh)) - (ql)) + (tl)
                                    ),
                                    rl,
                                    ...,
                                    th=th,
                                    rh=rh,
                                    qh=qh,
                                    ql=ql,
                                    tl=tl,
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
                    q0h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    q0h_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda t0, j0: utils._index_flat(
                            xp, utils._index_flat(xp, t0, xp.astype(j0, xp.uint64)), 1
                        ),
                        q0h_0,
                        ...,
                        t0=t0,
                        j0=j0,
                    )
                    q0l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    q0l_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda t0, j0: utils._index_flat(
                            xp, utils._index_flat(xp, t0, xp.astype(j0, xp.uint64)), 0
                        ),
                        q0l_0,
                        ...,
                        t0=t0,
                        j0=j0,
                    )
                    q1h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    q1h_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda t1, j1: utils._index_flat(
                            xp, utils._index_flat(xp, t1, xp.astype(j1, xp.uint64)), 1
                        ),
                        q1h_0,
                        ...,
                        t1=t1,
                        j1=j1,
                    )
                    q1l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    q1l_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda t1, j1: utils._index_flat(
                            xp, utils._index_flat(xp, t1, xp.astype(j1, xp.uint64)), 0
                        ),
                        q1l_0,
                        ...,
                        t1=t1,
                        j1=j1,
                    )
                    qh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    qh_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda q0h_0, q1h_0: (q0h_0) * (q1h_0),
                        qh_0,
                        ...,
                        q0h_0=q0h_0,
                        q1h_0=q1h_0,
                    )
                    ql_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ql_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda q0h_0, q1l_0, q1h_0, q0l_0, qh_0: (
                            (((q0h_0) * (q1l_0)) + ((q1h_0) * (q0l_0)))
                            + (utils.mul_add_float64(xp, q0h_0, q1h_0, -(qh_0)))
                        ),
                        ql_0,
                        ...,
                        q0h_0=q0h_0,
                        q1l_0=q1l_0,
                        q1h_0=q1h_0,
                        q0l_0=q0l_0,
                        qh_0=qh_0,
                    )
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda th, sp: (th) * (sp),
                        th,
                        ...,
                        th=th,
                        sp=sp,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda tl, sp: (tl) * (sp),
                        tl,
                        ...,
                        tl=tl,
                        sp=sp,
                    )
                    qh_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda qh_0, sm: (qh_0) * (sm),
                        qh_0,
                        ...,
                        qh_0=qh_0,
                        sm=sm,
                    )
                    ql_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda ql_0, sm: (ql_0) * (sm),
                        ql_0,
                        ...,
                        ql_0=ql_0,
                        sm=sm,
                    )
                    pm_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    pm_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda mx, ch, dx2: (
                            (mx)
                            * (
                                (
                                    (utils._index_flat(xp, ch, 0))
                                    + ((mx) * (utils._index_flat(xp, ch, 1)))
                                )
                                + (
                                    (dx2)
                                    * (
                                        (utils._index_flat(xp, ch, 2))
                                        + ((mx) * (utils._index_flat(xp, ch, 3)))
                                    )
                                )
                            )
                        ),
                        pm_0,
                        ...,
                        mx=mx,
                        ch=ch,
                        dx2=dx2,
                    )
                    fph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fph = utils._apply_where_with_out(
                        xp, cond_0_1_0_1_2_3, lambda th: th, fph, ..., th=th
                    )
                    fpl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fpl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda tl, th, pp: (tl) + ((th) * (pp)),
                        fpl,
                        ...,
                        tl=tl,
                        th=th,
                        pp=pp,
                    )
                    fmh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fmh = utils._apply_where_with_out(
                        xp, cond_0_1_0_1_2_3, lambda qh_0: qh_0, fmh, ..., qh_0=qh_0
                    )
                    fml: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fml = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda ql_0, qh_0, pm_0: (ql_0) + ((qh_0) * (pm_0)),
                        fml,
                        ...,
                        ql_0=ql_0,
                        qh_0=qh_0,
                        pm_0=pm_0,
                    )
                    rh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda fph, fmh: (fph) - (fmh),
                        rh,
                        ...,
                        fph=fph,
                        fmh=fmh,
                    )
                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda fph, rh, fmh, fml, fpl: (
                            ((((fph) - (rh)) - (fmh)) - (fml)) + (fpl)
                        ),
                        rl,
                        ...,
                        fph=fph,
                        rh=rh,
                        fmh=fmh,
                        fml=fml,
                        fpl=fpl,
                    )
                    rh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda rh, x: (
                            (rh)
                            * (
                                xp.copysign(
                                    xp.full((), 1, dtype=xp.float64, device=device), x
                                )
                            )
                        ),
                        rh,
                        ...,
                        rh=rh,
                        x=x,
                    )
                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda rl, x: (
                            (rl)
                            * (
                                xp.copysign(
                                    xp.full((), 1, dtype=xp.float64, device=device), x
                                )
                            )
                        ),
                        rl,
                        ...,
                        rl=rl,
                        x=x,
                    )
                    e_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    e_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda rh: (
                            (
                                xp.full(
                                    (),
                                    0.0000000000000000003800001559619605,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (rh)
                        ),
                        e_0_1_2,
                        ...,
                        rh=rh,
                    )
                    lb_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    lb_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda rh, rl, e_0_1_2: (rh) + ((rl) - (e_0_1_2)),
                        lb_0_1_2,
                        ...,
                        rh=rh,
                        rl=rl,
                        e_0_1_2=e_0_1_2,
                    )
                    ub_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    ub_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda rh, rl, e_0_1_2: (rh) + ((rl) + (e_0_1_2)),
                        ub_0_1_2,
                        ...,
                        rh=rh,
                        rl=rl,
                        e_0_1_2=e_0_1_2,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda lb_0_1_2, ub_0_1_2: utils._cast_bool(
                                xp, (lb_0_1_2) == (ub_0_1_2)
                            ),
                            cond_0_1_2_0_1_2_3,
                            ...,
                            lb_0_1_2=lb_0_1_2,
                            ub_0_1_2=ub_0_1_2,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda lb_0_1_2: lb_0_1_2,
                                    out,
                                    ...,
                                    lb_0_1_2=lb_0_1_2,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1_2_3,
                                        ...,
                                    )

                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda cond_0_1_0_1_2_3, r_return: (
                                (cond_0_1_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_1_0_1_2_3,
                            ...,
                            cond_0_1_0_1_2_3=cond_0_1_0_1_2_3,
                            r_return=r_return,
                        )

                    if True:  # scope
                        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_tl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_tl_0_1 = [tl]
                            tmp_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda ax, t, th, tl, l_tl_0_1: as_exp_accurate(
                                    xp, device, ax, t, th, tl, l_tl_0_1
                                ),
                                tmp_0_1_2_3,
                                ...,
                                ax=ax,
                                t=t,
                                th=th,
                                tl=tl,
                                l_tl_0_1=l_tl_0_1,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda l_tl_0_1: l_tl_0_1[0],
                                tl,
                                ...,
                                l_tl_0_1=l_tl_0_1,
                            )

                        th = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda tmp_0_1_2_3: tmp_0_1_2_3,
                            th,
                            ...,
                            tmp_0_1_2_3=tmp_0_1_2_3,
                        )

                    if True:  # scope
                        tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_ql_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_ql_0 = [ql_0]
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda ax, t, qh_0, ql_0, l_ql_0: as_exp_accurate(
                                    xp, device, -(ax), -(t), qh_0, ql_0, l_ql_0
                                ),
                                tmp_0_0_1_2,
                                ...,
                                ax=ax,
                                t=t,
                                qh_0=qh_0,
                                ql_0=ql_0,
                                l_ql_0=l_ql_0,
                            )
                            ql_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda l_ql_0: l_ql_0[0],
                                ql_0,
                                ...,
                                l_ql_0=l_ql_0,
                            )

                        qh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda tmp_0_0_1_2: tmp_0_0_1_2,
                            qh_0,
                            ...,
                            tmp_0_0_1_2=tmp_0_0_1_2,
                        )

                    rh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda th, qh_0: (th) - (qh_0),
                        rh,
                        ...,
                        th=th,
                        qh_0=qh_0,
                    )
                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda th, rh, qh_0, ql_0, tl: (
                            ((((th) - (rh)) - (qh_0)) - (ql_0)) + (tl)
                        ),
                        rl,
                        ...,
                        th=th,
                        rh=rh,
                        qh_0=qh_0,
                        ql_0=ql_0,
                        tl=tl,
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
            tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_rl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_rl = [rl]
                tmp_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda rh, rl, e_rl: fasttwosum(xp, device, rh, rl, e_rl),
                    tmp_0_1_2_3_4,
                    ...,
                    rh=rh,
                    rl=rl,
                    e_rl=e_rl,
                )
                rl = utils._apply_where_with_out(
                    xp, cond, lambda e_rl: e_rl[0], rl, ..., e_rl=e_rl
                )

            rh = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                rh,
                ...,
                tmp_0_1_2_3_4=tmp_0_1_2_3_4,
            )

        ul_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ul_0 = utils._apply_where_with_out(xp, cond, lambda rl: rl, ul_0, ..., rl=rl)
        ml_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ml_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda ul_0: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, ul_0))
                    + (xp.full((), 8, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 1048575, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            ml_0,
            ...,
            ul_0=ul_0,
        )
        rh = utils._apply_where_with_out(
            xp,
            cond,
            lambda rh, x: (
                (rh) * (xp.copysign(xp.full((), 1, dtype=xp.float64, device=device), x))
            ),
            rh,
            ...,
            rh=rh,
            x=x,
        )
        rl = utils._apply_where_with_out(
            xp,
            cond,
            lambda rl, x: (
                (rl) * (xp.copysign(xp.full((), 1, dtype=xp.float64, device=device), x))
            ),
            rl,
            ...,
            rl=rl,
            x=x,
        )
        rh = utils._apply_where_with_out(
            xp, cond, lambda rh, rl: (rh) + (rl), rh, ..., rh=rh, rl=rl
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ml_0: utils._cast_bool(
                    xp, (ml_0) <= (xp.full((), 16, dtype=xp.int64, device=device))
                ),
                cond_0_0_1_2,
                ...,
                ml_0=ml_0,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    tmp_0_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda x, rh: as_sinh_database(xp, device, x, rh),
                        tmp_0_0_1_2_3,
                        ...,
                        x=x,
                        rh=rh,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                            out,
                            ...,
                            tmp_0_0_1_2_3=tmp_0_0_1_2_3,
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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

        if True:  # scope
            out = utils._apply_where_with_out(xp, cond, lambda rh: rh, out, ..., rh=rh)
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
