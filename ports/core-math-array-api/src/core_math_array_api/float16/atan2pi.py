# Correctly-rounded half revolution arctangent function of two binary16 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan2pi/atan2pif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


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
    ahlh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    alhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    alhh = (cl) * (xh)
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhl = utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    if True:  # scope
        out = ch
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

            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            th = (ch) + (
                utils._index_flat(
                    xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                )
            )
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tl = (
                (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                    )
                )
                - (th)
            ) + (ch)
            ch = th
            cl = (cl) + (
                (tl)
                + (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                    )
                )
            )
            if xp.all(r_break):
                break

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def atan2pi[Shape: tuple[int, ...], Device: utils.Device](
    yf16: utils.ShapedArray[Shape, Device, utils.float16],
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded half revolution arctangent function of two binary16 values."""
    xp = utils.array_namespace(yf16, xf16)
    device = yf16.device
    out = atan2pi_impl(xp, device, yf16, xf16)
    return out


def atan2pi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    yf16: utils.ShapedArray[Shape, Device, utils.float16],
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    yf16 = xp.asarray(yf16, copy=True)
    xf16 = xp.asarray(xf16, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    y = xp.astype(yf16, xp.float32)
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    cn: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    cn = xp.stack(
        [
            xp.full((), 0.3183098861837907, dtype=xp.float64, device=device),
            xp.full((), 0.7979546675063276, dtype=xp.float64, device=device),
            xp.full((), 0.7275079475448462, dtype=xp.float64, device=device),
            xp.full((), 0.29372174016793834, dtype=xp.float64, device=device),
            xp.full((), 0.05082040362397926, dtype=xp.float64, device=device),
            xp.full((), 0.0029915422604631704, dtype=xp.float64, device=device),
            xp.full((), 0.00002583487828867586, dtype=xp.float64, device=device),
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
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), -0, dtype=xp.float64, device=device),
            xp.full((), -0.5, dtype=xp.float64, device=device),
            xp.full((), -1, dtype=xp.float64, device=device),
            xp.full((), -0.5, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    sgnf: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float32]
    sgnf = xp.stack(
        [
            xp.full((), 1, dtype=xp.float32, device=device),
            xp.full((), -1, dtype=xp.float32, device=device),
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
                                xp,
                                cond_0_1,
                                lambda x, y: xp.astype((x) + (y), utils._float16(xp)),
                                out,
                                ...,
                                x=x,
                                y=y,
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
                                lambda x, y: xp.astype((x) + (y), utils._float16(xp)),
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
                                            lambda sgnf, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        0.75,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgnf,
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
                                                utils._float16(xp),
                                            ),
                                            out,
                                            ...,
                                            sgnf=sgnf,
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
                                            lambda sgnf, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        0.25,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgnf,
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
                                                utils._float16(xp),
                                            ),
                                            out,
                                            ...,
                                            sgnf=sgnf,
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
                                            lambda sgnf, uy: xp.astype(
                                                utils._index_flat(
                                                    xp,
                                                    sgnf,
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
                                                ),
                                                utils._float16(xp),
                                            ),
                                            out,
                                            ...,
                                            sgnf=sgnf,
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
                                            lambda sgnf, uy: xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    )
                                                )
                                                * (
                                                    utils._index_flat(
                                                        xp,
                                                        sgnf,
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
                                                utils._float16(xp),
                                            ),
                                            out,
                                            ...,
                                            sgnf=sgnf,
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
                                lambda sgnf, uy: xp.astype(
                                    (xp.full((), 0.5, dtype=xp.float32, device=device))
                                    * (
                                        utils._index_flat(
                                            xp,
                                            sgnf,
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
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                sgnf=sgnf,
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
                        lambda ay, ax: utils._cast_bool(
                            xp,
                            ((ay) | (ax))
                            == (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        ay=ay,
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
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda off, i: xp.astype(
                                    utils._index_flat(xp, off, xp.astype(i, xp.uint64)),
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                off=off,
                                i=i,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4,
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
                                lambda sgnf, uy: xp.astype(
                                    (xp.full((), 0, dtype=xp.float32, device=device))
                                    * (
                                        utils._index_flat(
                                            xp,
                                            sgnf,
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
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                sgnf=sgnf,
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

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax, ay: utils._cast_bool(xp, (ax) == (ay)),
                cond_0_0_1,
                ...,
                ax=ax,
                ay=ay,
            )
            if xp.any(cond_0_0_1):
                s: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float32]
                s = xp.stack(
                    [
                        xp.full((), 0.25, dtype=xp.float32, device=device),
                        xp.full((), 0.75, dtype=xp.float32, device=device),
                        xp.full((), -0.25, dtype=xp.float32, device=device),
                        xp.full((), -0.75, dtype=xp.float32, device=device),
                    ],
                    axis=0,
                )
                i_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                i_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda uy, ux: (
                        (
                            ((uy) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                            * (xp.full((), 2, dtype=xp.uint32, device=device))
                        )
                        + ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                    ),
                    i_0,
                    ...,
                    uy=uy,
                    ux=ux,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda s, i_0: xp.astype(
                            utils._index_flat(xp, s, xp.astype(i_0, xp.uint64)),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        s=s,
                        i_0=i_0,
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
        i_0_1: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        i_0_1 = utils._apply_where_with_out(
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
            i_0_1,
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
        r = utils._apply_where_with_out(
            xp, cond, lambda cn: utils._index_flat(xp, cn, 0), r, ..., cn=cn
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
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
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda z2: utils._cast_bool(
                    xp,
                    (z2)
                    > (
                        xp.full(
                            (),
                            0.00000000000000005551115123125783,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                z2=z2,
            )
            if xp.any(cond_0_0_1_2):
                z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z4 = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda z2: (z2) * (z2), z4, ..., z2=z2
                )
                z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z8 = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda z4: (z4) * (z4), z8, ..., z4=z4
                )
                cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                cn0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda r, z2, cn: (r) + ((z2) * (utils._index_flat(xp, cn, 1))),
                    cn0,
                    ...,
                    r=r,
                    z2=z2,
                    cn=cn,
                )
                cn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                cn2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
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
                    cond_0_0_1_2,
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
                    cond_0_0_1_2,
                    lambda cn: utils._index_flat(xp, cn, 6),
                    cn6,
                    ...,
                    cn=cn,
                )
                cn0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
                    cn0,
                    ...,
                    cn0=cn0,
                    z4=z4,
                    cn2=cn2,
                )
                cn4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda cn4, z4, cn6: (cn4) + ((z4) * (cn6)),
                    cn4,
                    ...,
                    cn4=cn4,
                    z4=z4,
                    cn6=cn6,
                )
                cn0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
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
                    cond_0_0_1_2,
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
                    cond_0_0_1_2,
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
                    cond_0_0_1_2,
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
                    cond_0_0_1_2,
                    lambda cd: utils._index_flat(xp, cd, 6),
                    cd6,
                    ...,
                    cd=cd,
                )
                cd0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
                    cd0,
                    ...,
                    cd0=cd0,
                    z4=z4,
                    cd2=cd2,
                )
                cd4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda cd4, z4, cd6: (cd4) + ((z4) * (cd6)),
                    cd4,
                    ...,
                    cd4=cd4,
                    z4=z4,
                    cd6=cd6,
                )
                cd0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
                    cd0,
                    ...,
                    cd0=cd0,
                    z8=z8,
                    cd4=cd4,
                )
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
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

        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, r, off, i_0_1: (
                ((z) * (r)) + (utils._index_flat(xp, off, xp.astype(i_0_1, xp.uint64)))
            ),
            r,
            ...,
            z=z,
            r=r,
            off=off,
            i_0_1=i_0_1,
        )
        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        res = utils._apply_where_with_out(xp, cond, lambda r: r, res, ..., r=r)
        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda res: (
                    (
                        utils._cast_bool(
                            xp,
                            (
                                (utils._view_float64_as_uint64(xp, res))
                                << (xp.full((), 1, dtype=xp.uint64, device=device))
                            )
                            > (
                                xp.full(
                                    (),
                                    7872292148643627008,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (
                                    (utils._view_float64_as_uint64(xp, res))
                                    + (xp.full((), 8, dtype=xp.uint64, device=device))
                                )
                                & (
                                    xp.full(
                                        (), 268435455, dtype=xp.uint64, device=device
                                    )
                                )
                            )
                            <= (xp.full((), 16, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3,
                ...,
                res=res,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda ax, ay: utils._cast_bool(xp, (ax) == (ay)),
                        cond_0_1_0_1_2_3_4_5_6,
                        ...,
                        ax=ax,
                        ay=ay,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda cond_0_1_0_1_2_3_4_5_6: cond_0_1_0_1_2_3_4_5_6,
                            cond_0_1_2_0_1,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6=cond_0_1_0_1_2_3_4_5_6,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            off2: utils.ShapedArray[
                                tuple[typing.Literal[4]], Device, utils.float64
                            ]
                            off2 = xp.stack(
                                [
                                    xp.full((), 0.25, dtype=xp.float64, device=device),
                                    xp.full((), 0.75, dtype=xp.float64, device=device),
                                    xp.full((), -0.25, dtype=xp.float64, device=device),
                                    xp.full((), -0.75, dtype=xp.float64, device=device),
                                ],
                                axis=0,
                            )
                            r = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda off2, uy, ux: utils._index_flat(
                                    xp,
                                    off2,
                                    xp.astype(
                                        (
                                            (
                                                (uy)
                                                >> (
                                                    xp.full(
                                                        (),
                                                        31,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            * (
                                                xp.full(
                                                    (),
                                                    2,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        + (
                                            (ux)
                                            >> (
                                                xp.full(
                                                    (),
                                                    31,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                ),
                                r,
                                ...,
                                off2=off2,
                                uy=uy,
                                ux=ux,
                            )

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda cond_0_0_1_2_3, r_return: (
                                (cond_0_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            cond_0_0_1_2_3=cond_0_0_1_2_3,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda cond_0_1_0_1_2_3_4_5_6: ~(cond_0_1_0_1_2_3_4_5_6),
                            cond_0_1_2_0_1_2,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6=cond_0_1_0_1_2_3_4_5_6,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            zh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            zl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            if True:  # scope
                                cond_0_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda gt: utils._cast_bool(
                                        xp,
                                        (gt)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_0_0,
                                    ...,
                                    gt=gt,
                                )
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda cond_0_0_0: cond_0_0_0,
                                        cond_0_1_2_3_0_1_2_3,
                                        ...,
                                        cond_0_0_0=cond_0_0_0,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2_3):
                                        zh = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda zy, zx: (zy) / (zx),
                                            zh,
                                            ...,
                                            zy=zy,
                                            zx=zx,
                                        )
                                        zl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda zh, zx, zy: (
                                                (
                                                    utils.mul_add_float64(
                                                        xp, zh, -(zx), zy
                                                    )
                                                )
                                                / (zx)
                                            ),
                                            zl,
                                            ...,
                                            zh=zh,
                                            zx=zx,
                                            zy=zy,
                                        )

                                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda cond_0_1_2_0_1_2, r_return: (
                                            (cond_0_1_2_0_1_2) & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2,
                                        ...,
                                        cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
                                        r_return=r_return,
                                    )

                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3_4 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda cond_0_0_0: ~(cond_0_0_0),
                                            cond_0_1_2_3_0_1_2_3_4,
                                            ...,
                                            cond_0_0_0=cond_0_0_0,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2_3_4):
                                        zh = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4,
                                            lambda zx, zy: (zx) / (zy),
                                            zh,
                                            ...,
                                            zx=zx,
                                            zy=zy,
                                        )
                                        zl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4,
                                            lambda zh, zy, zx: (
                                                (
                                                    utils.mul_add_float64(
                                                        xp, zh, -(zy), zx
                                                    )
                                                )
                                                / (zy)
                                            ),
                                            zl,
                                            ...,
                                            zh=zh,
                                            zy=zy,
                                            zx=zx,
                                        )

                                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda cond_0_1_2_0_1_2, r_return: (
                                            (cond_0_1_2_0_1_2) & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2,
                                        ...,
                                        cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
                                        r_return=r_return,
                                    )

                            z2l: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z2h: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            if True:  # scope
                                tmp: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    l_z2l: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    l_z2l = [z2l]
                                    tmp = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda zh, zl, l_z2l: muldd(
                                            xp, device, zh, zl, zh, zl, l_z2l
                                        ),
                                        tmp,
                                        ...,
                                        zh=zh,
                                        zl=zl,
                                        l_z2l=l_z2l,
                                    )
                                    z2l = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda l_z2l: l_z2l[0],
                                        z2l,
                                        ...,
                                        l_z2l=l_z2l,
                                    )

                                z2h = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda tmp: tmp,
                                    z2h,
                                    ...,
                                    tmp=tmp,
                                )

                            c: utils.ShapedArray[
                                tuple[typing.Literal[32], typing.Literal[2]],
                                Device,
                                utils.float64,
                            ]
                            c = xp.stack(
                                [
                                    xp.stack(
                                        [
                                            xp.full(
                                                (),
                                                0.3183098861837907,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.000000000000000019678676678365386,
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
                                                -0.1061032953945969,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000006559565574705387,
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
                                                0.06366197723675814,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.0000000000000000011625142324443452,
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
                                                -0.04547284088339867,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.00000000000000000016330933027767818,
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
                                                0.035367765131532274,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.0000000000000000009869723873189076,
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
                                                -0.02893726238034349,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.00000000000000000009662744851500827,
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
                                                0.024485375860256887,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.000000000000000001149537084009613,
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
                                                -0.02122065907814378,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000017059737274086658,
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
                                                0.018724110938995286,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000000881510938898954,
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
                                                -0.016753151736008654,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.0000000000000000013202448604516062,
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
                                                0.015157611897126696,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000000675954372683546,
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
                                                -0.01383954589266639,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000008078526646412535,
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
                                                0.012732297425997631,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.00000000000000000017919213416430043,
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
                                                -0.011788699545460008,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000000666037210651152,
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
                                                0.010973559311688615,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000000452760332181136,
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
                                                -0.01025740427988246,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000005715852605373118,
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
                                                0.00960910459824051,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.00000000000000000036666946471079842,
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
                                                -0.008986355259023526,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.000000000000000000320433976550847,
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
                                                0.008327115997597955,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000008618694896373386,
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
                                                -0.007551468176501432,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.00000000000000000008492307901900414,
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
                                                0.006585343763712261,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000002224514552737167,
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
                                                -0.005405453291432151,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.0000000000000000003141319316546961,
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
                                                0.00407993240560434,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.00000000000000000016362318030205914,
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
                                                -0.0027652579189205322,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000001658177124739989,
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
                                                0.0016436307978093597,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.000000000000000000005343077563297589,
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
                                                -0.0008361742639658701,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.00000000000000000001949710672957039,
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
                                                0.00035446593346812673,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.000000000000000000005638324403413975,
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
                                                -0.00012121521420485887,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000000005168177557928168,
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
                                                0.00003201152607657205,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.0000000000000000000011919997370531597,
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
                                                -0.000006110125403746142,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.0000000000000000000001333824885359168,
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
                                                0.0000007485604805690301,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.000000000000000000000009591512195984102,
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
                                                -0.000000044129183432426896,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                0.000000000000000000000001786021469414917,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                        ],
                                        axis=0,
                                    ),
                                ],
                                axis=0,
                            )
                            pl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ph: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            if True:  # scope
                                tmp_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    l_pl: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    l_pl = [pl]
                                    tmp_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda z2h, z2l, c, l_pl: polydd(
                                            xp,
                                            device,
                                            z2h,
                                            z2l,
                                            xp.full(
                                                (), 32, dtype=xp.int32, device=device
                                            ),
                                            c,
                                            l_pl,
                                        ),
                                        tmp_0,
                                        ...,
                                        z2h=z2h,
                                        z2l=z2l,
                                        c=c,
                                        l_pl=l_pl,
                                    )
                                    pl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda l_pl: l_pl[0],
                                        pl,
                                        ...,
                                        l_pl=l_pl,
                                    )

                                ph = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda tmp_0: tmp_0,
                                    ph,
                                    ...,
                                    tmp_0=tmp_0,
                                )

                            zh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda zh, sgn, gt: (
                                    (zh)
                                    * (
                                        utils._index_flat(
                                            xp, sgn, xp.astype(gt, xp.uint64)
                                        )
                                    )
                                ),
                                zh,
                                ...,
                                zh=zh,
                                sgn=sgn,
                                gt=gt,
                            )
                            zl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda zl, sgn, gt: (
                                    (zl)
                                    * (
                                        utils._index_flat(
                                            xp, sgn, xp.astype(gt, xp.uint64)
                                        )
                                    )
                                ),
                                zl,
                                ...,
                                zl=zl,
                                sgn=sgn,
                                gt=gt,
                            )
                            if True:  # scope
                                tmp_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    l_pl_0: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    l_pl_0 = [pl]
                                    tmp_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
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
                                        cond_0_1_2_0_1_2,
                                        lambda l_pl_0: l_pl_0[0],
                                        pl,
                                        ...,
                                        l_pl_0=l_pl_0,
                                    )

                                ph = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda tmp_0_1: tmp_0_1,
                                    ph,
                                    ...,
                                    tmp_0_1=tmp_0_1,
                                )

                            sh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            sh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda ph, off, i_0_1: (
                                    (ph)
                                    + (
                                        utils._index_flat(
                                            xp, off, xp.astype(i_0_1, xp.uint64)
                                        )
                                    )
                                ),
                                sh,
                                ...,
                                ph=ph,
                                off=off,
                                i_0_1=i_0_1,
                            )
                            sl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            sl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda off, i_0_1, sh, ph, pl: (
                                    (
                                        (
                                            (
                                                utils._index_flat(
                                                    xp, off, xp.astype(i_0_1, xp.uint64)
                                                )
                                            )
                                            - (sh)
                                        )
                                        + (ph)
                                    )
                                    + (pl)
                                ),
                                sl,
                                ...,
                                off=off,
                                i_0_1=i_0_1,
                                sh=sh,
                                ph=ph,
                                pl=pl,
                            )
                            rf: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            rf = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda sh: xp.astype(sh, xp.float32),
                                rf,
                                ...,
                                sh=sh,
                            )
                            th: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda rf: xp.astype(rf, xp.float64),
                                th,
                                ...,
                                rf=rf,
                            )
                            dh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            dh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda sh, th: (sh) - (th),
                                dh,
                                ...,
                                sh=sh,
                                th=th,
                            )
                            tm: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            tm = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda dh, sl: (dh) + (sl),
                                tm,
                                ...,
                                dh=dh,
                                sl=sl,
                            )
                            r = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda th, tm: (th) + (tm),
                                r,
                                ...,
                                th=th,
                                tm=tm,
                            )
                            d: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            d = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda r, th: (r) - (th),
                                d,
                                ...,
                                r=r,
                                th=th,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0_1_2_3_4_5: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda d: utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, d))
                                            << (
                                                xp.full(
                                                    (),
                                                    12,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0_1_2_3_4_5,
                                    ...,
                                    d=d,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                                    ad: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    ad = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_0_1_2_3_4_5,
                                        lambda d: xp.abs(d),
                                        ad,
                                        ...,
                                        d=d,
                                    )
                                    am: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    am = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_0_1_2_3_4_5,
                                        lambda tm: xp.abs(tm),
                                        am,
                                        ...,
                                        tm=tm,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            lambda ad, am: utils._cast_bool(
                                                xp, (ad) > (am)
                                            ),
                                            cond_0_1_2_3_4,
                                            ...,
                                            ad=ad,
                                            am=am,
                                        )
                                        if xp.any(cond_0_1_2_3_4):
                                            r = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4,
                                                lambda r, d: (
                                                    (r)
                                                    - (
                                                        (d)
                                                        * (
                                                            xp.full(
                                                                (),
                                                                0.0009765625,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                ),
                                                r,
                                                ...,
                                                r=r,
                                                d=d,
                                            )

                                        cond_0_1_2_3_0_1_2_3_4_5 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            lambda cond_0_1_2_3_0_1_2_3_4_5, r_return: (
                                                (cond_0_1_2_3_0_1_2_3_4_5)
                                                & (~(r_return))
                                            ),
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3_4_5=cond_0_1_2_3_0_1_2_3_4_5,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_4_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            lambda ad, am: utils._cast_bool(
                                                xp, (ad) < (am)
                                            ),
                                            cond_0_1_2_3_4_0,
                                            ...,
                                            ad=ad,
                                            am=am,
                                        )
                                        if xp.any(cond_0_1_2_3_4_0):
                                            r = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_0,
                                                lambda r, d: (
                                                    (r)
                                                    + (
                                                        (d)
                                                        * (
                                                            xp.full(
                                                                (),
                                                                0.0009765625,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                ),
                                                r,
                                                ...,
                                                r=r,
                                                d=d,
                                            )

                                        cond_0_1_2_3_0_1_2_3_4_5 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            lambda cond_0_1_2_3_0_1_2_3_4_5, r_return: (
                                                (cond_0_1_2_3_0_1_2_3_4_5)
                                                & (~(r_return))
                                            ),
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3_4_5=cond_0_1_2_3_0_1_2_3_4_5,
                                            r_return=r_return,
                                        )

                                cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda cond_0_1_2_0_1_2, r_return: (
                                        (cond_0_1_2_0_1_2) & (~(r_return))
                                    ),
                                    cond_0_1_2_0_1_2,
                                    ...,
                                    cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
                                    r_return=r_return,
                                )

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda cond_0_0_1_2_3, r_return: (
                                (cond_0_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            cond_0_0_1_2_3=cond_0_0_1_2_3,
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

        rf_0: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
            (), dtype=utils._float16(xp), device=device
        )
        rf_0 = utils._apply_where_with_out(
            xp, cond, lambda r: xp.astype(r, utils._float16(xp)), rf_0, ..., r=r
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda rf_0: rf_0, out, ..., rf_0=rf_0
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
