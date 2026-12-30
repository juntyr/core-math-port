# Correctly-rounded arctangent function of two binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/f83ac5e3483a8fcb82a051f0efdf7f1f408dd617/src/binary32/atan2/atan2f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan2"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[100]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.5707963267948966, dtype=xp.float64, device=device),
                xp.full(shape, 3.141592653589793, dtype=xp.float64, device=device),
                xp.full(shape, 1.5707963267948966, dtype=xp.float64, device=device),
                xp.full(shape, -0.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.5707963267948966, dtype=xp.float64, device=device),
                xp.full(shape, -3.141592653589793, dtype=xp.float64, device=device),
                xp.full(shape, -1.5707963267948966, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 6.123233995736766e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2246467991473532e-16, dtype=xp.float64, device=device),
                xp.full(shape, 6.123233995736766e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.0, dtype=xp.float64, device=device),
                xp.full(shape, -6.123233995736766e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2246467991473532e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.123233995736766e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -6.034105113719654e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.3333333333333333, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8503717077066238e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230256966699e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.14285714285714285, dtype=xp.float64, device=device),
                xp.full(shape, -7.930162134830633e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.1111111111111111, dtype=xp.float64, device=device),
                xp.full(shape, 6.1676357935771626e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.09090909090909091, dtype=xp.float64, device=device),
                xp.full(shape, 2.5426360925238994e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.07692307692307693, dtype=xp.float64, device=device),
                xp.full(shape, -5.216116260152732e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.06666666666666664, dtype=xp.float64, device=device),
                xp.full(shape, 4.56205480513682e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.058823529411763824, dtype=xp.float64, device=device),
                xp.full(shape, 2.90158017430828e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.05263157894735034, dtype=xp.float64, device=device),
                xp.full(shape, -2.515669733109093e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.04761904761875132, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2786459871661074e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0434782608656151, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3951136899150602e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.039999999956475886, dtype=xp.float64, device=device),
                xp.full(shape, -1.262645125488602e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.03703703663538395, dtype=xp.float64, device=device),
                xp.full(shape, 1.5469136887193305e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.034482755481925906, dtype=xp.float64, device=device),
                xp.full(shape, 2.812183241422658e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.03225804355224317, dtype=xp.float64, device=device),
                xp.full(shape, -9.98166885927735e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.030302909690048875, dtype=xp.float64, device=device),
                xp.full(shape, -1.322111133135553e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.028570826805415214, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6374575570609296e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.02702440845884492, dtype=xp.float64, device=device),
                xp.full(shape, 1.2528338898997392e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.02563103813441657, dtype=xp.float64, device=device),
                xp.full(shape, 1.3347580130427276e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.02435670966750016, dtype=xp.float64, device=device),
                xp.full(shape, 8.028578337621395e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.02315631359312585, dtype=xp.float64, device=device),
                xp.full(shape, -6.774007900908042e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.021960417734285635, dtype=xp.float64, device=device),
                xp.full(shape, 4.369420730175486e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.02066372948753367, dtype=xp.float64, device=device),
                xp.full(shape, -1.599688981356234e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.01912761634951928, dtype=xp.float64, device=device),
                xp.full(shape, 1.3408108738621395e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.017211481720974232, dtype=xp.float64, device=device),
                xp.full(shape, -7.658066883545631e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.014835857423477596, dtype=xp.float64, device=device),
                xp.full(shape, 6.115549692174211e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.012052934394111673, dtype=xp.float64, device=device),
                xp.full(shape, 1.0126931117519799e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.009076576244808383, dtype=xp.float64, device=device),
                xp.full(shape, 5.89946975978571e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.006232756105050901, dtype=xp.float64, device=device),
                xp.full(shape, 2.6629260927335934e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0038407035643938823, dtype=xp.float64, device=device),
                xp.full(shape, -9.065570834328326e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.002089999922772731, dtype=xp.float64, device=device),
                xp.full(shape, 4.969114300998653e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009875331386838958, dtype=xp.float64, device=device),
                xp.full(shape, -1.927907395045121e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00039754961813911674, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.1635057550085634e-22, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001332722208907158, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2579347687804957e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.6117280107055734e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.651957202860685e-22, dtype=xp.float64, device=device),
                xp.full(shape, 7.588987332169887e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.613447837563105e-22, dtype=xp.float64, device=device),
                xp.full(shape, -1.1584880164363746e-6, dtype=xp.float64, device=device),
                xp.full(shape, 5.1661868830718057e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.1418043936102905e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4811320361098673e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.449391793783651e-9, dtype=xp.float64, device=device),
                xp.full(shape, 6.492957501809486e-26, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def fasttwosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    y = utils._copy_array(xp, y)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    out = s
    return out
    return out


def fastsum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    yh: utils.ShapedArray[Shape, Device, utils.float64],
    yl: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    yh = utils._copy_array(xp, yh)
    yl = utils._copy_array(xp, yl)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_sl = [sl]
    impure = fasttwosum(xp, shape, device, xh, yh, e_sl)
    sl = e_sl[0]
    sh = impure
    e[0] = ((xl) + (yl)) + (sl)
    out = sh
    return out
    return out


def muldd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    ch = utils._copy_array(xp, ch)
    cl = utils._copy_array(xp, cl)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = (((ch) * (xl)) + ((cl) * (xh))) + (
        utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    out = ahhh
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[Shape, Device, utils.usize],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    n = utils._copy_array(xp, n)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure = (i := utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure: utils._cast_bool(
                    xp, (impure) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure=impure,
            )
            if xp.any(cond):
                r_break = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_cl = [cl]
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: impure_0,
                ch,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_cl = [cl]
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, cl, e_cl: fastsum(
                    xp,
                    shape,
                    device,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (
                            (c)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    ch,
                    cl,
                    e_cl,
                ),
                impure_0_1,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                cl=cl,
                e_cl=e_cl,
            )
            cl = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_cl: e_cl[0],
                cl,
                ...,
                shape=shape,
                e_cl=e_cl,
            )
            ch = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1: impure_0_1,
                ch,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def cr_atan2f_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    y: utils.ShapedArray[Shape, Device, utils.float32],
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    y = utils._copy_array(xp, y)
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    dy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dy = xp.astype(y, xp.float64)
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx = xp.astype(x, xp.float64)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (dy) / (dx)
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e = utils.mul_add_float64(
        xp, -(z), xp.astype(x, xp.float64), xp.astype(y, xp.float64)
    )
    zz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zz = (z) * (z)
    cz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cz = (xp.full(shape, -0.3333333333333333, dtype=xp.float64, device=device)) * (z)
    e = ((e) / (dx)) + ((cz) * (zz))
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = z
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp,
        (
            (utils._view_float64_as_uint64(xp, t))
            & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
        )
        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond):
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, z, e: utils._cast_bool(
                xp, ((z) * (e)) > (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            z=z,
            e=e,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, cond_0: cond_0,
            cond_0_1,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_1):
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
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

        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, cond_0: ~(cond_0),
            cond_0_1_0,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_1_0):
            t = utils._apply_where_with_out(
                xp,
                cond_0_1_0,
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

    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    res = xp.astype(t, xp.float32)
    out = res
    return out
    return out


def atan2[Shape: tuple[int, ...], Device: utils.Device](
    y: utils.ShapedArray[Shape, Device, utils.float32],
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arctangent function of two binary32 values."""
    xp = utils.array_namespace(y, x)
    (
        y,
        x,
    ) = xp.broadcast_arrays(y, x)
    shape = y.shape
    device = y.device
    out = atan2_impl(xp, shape, device, y, x)
    return out


def atan2_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    y: utils.ShapedArray[Shape, Device, utils.float32],
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    y = utils._copy_array(xp, y)
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    tx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    tx = x
    ty: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ty = y
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, tx)
    uy: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    uy = utils._view_float32_as_uint32(xp, ty)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
    ay: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ay = (uy) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay, ax: (
                (
                    utils._cast_bool(
                        xp,
                        (ay)
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (ax)
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            ay=ay,
            ax=ax,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ay: utils._cast_bool(
                    xp,
                    (ay) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ay=ay,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x, y: (x) + (y),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x, y: (x) + (y),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            yinf: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            yinf = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ay: xp.astype(
                    utils._cast_bool(
                        xp,
                        (ay)
                        == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                yinf,
                ...,
                shape=shape,
                ay=ay,
            )
            xinf: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            xinf = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: xp.astype(
                    utils._cast_bool(
                        xp,
                        (ax)
                        == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                xinf,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, yinf, xinf: utils._cast_bool(
                    xp,
                    ((yinf) & (xinf))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                yinf=yinf,
                xinf=xinf,
            )
            if xp.any(cond_0_0_1):
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, ux: utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, uy: xp.astype(
                            (
                                xp.full(
                                    shape,
                                    2.356194490192345,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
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
                        shape=shape,
                        uy=uy,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, uy: xp.astype(
                            (
                                xp.full(
                                    shape,
                                    0.7853981633974483,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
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
                        shape=shape,
                        uy=uy,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, xinf: utils._cast_bool(
                    xp, (xinf) != (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                xinf=xinf,
            )
            if xp.any(cond_0_0_1_2):
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, ux: utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, cond_0_1_0: cond_0_1_0,
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, uy: xp.astype(
                            (
                                xp.full(
                                    shape,
                                    3.141592653589793,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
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
                        shape=shape,
                        uy=uy,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, cond_0_1_0: ~(cond_0_1_0),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, uy: xp.astype(
                            (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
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
                        shape=shape,
                        uy=uy,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, yinf: utils._cast_bool(
                    xp, (yinf) != (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                yinf=yinf,
            )
            if xp.any(cond_0_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, uy: xp.astype(
                        (
                            xp.full(
                                shape,
                                1.5707963267948966,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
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
                    shape=shape,
                    uy=uy,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay: utils._cast_bool(
                xp, (ay) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ay=ay,
        )
        if xp.any(cond_0_1_2_3):
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ax: utils._cast_bool(
                    xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0_1_2_3_4):
                i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    shape, dtype=xp.uint32, device=device
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, uy, ux: (
                        (
                            (
                                (uy)
                                >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                            )
                            * (xp.full(shape, 4, dtype=xp.uint32, device=device))
                        )
                        + (
                            (
                                (ux)
                                >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                            )
                            * (xp.full(shape, 2, dtype=xp.uint32, device=device))
                        )
                    ),
                    i,
                    ...,
                    shape=shape,
                    uy=uy,
                    ux=ux,
                )
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, ux: utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                cond_0_1_2_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, cond_0_1_0_1: cond_0_1_0_1,
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, i: xp.astype(
                            (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (xp.full(shape, 2, dtype=xp.uint64, device=device))
                                    + (xp.astype(i, xp.uint64)),
                                )
                            )
                            + (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (xp.full(shape, 10, dtype=xp.uint64, device=device))
                                    + (xp.astype(i, xp.uint64)),
                                )
                            ),
                            xp.float32,
                        ),
                        out,
                        ...,
                        shape=shape,
                        i=i,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, cond_0_1_0_1: ~(cond_0_1_0_1),
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, i: xp.astype(
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 2, dtype=xp.uint64, device=device))
                                + (xp.astype(i, xp.uint64)),
                            ),
                            xp.float32,
                        ),
                        out,
                        ...,
                        shape=shape,
                        i=i,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ux: utils._cast_bool(
                    xp,
                    ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                    == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, uy: xp.astype(
                        (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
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
                    shape=shape,
                    uy=uy,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        gt: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        gt = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay, ax: xp.astype(
                utils._cast_bool(xp, (ay) > (ax)), xp.uint32
            ),
            gt,
            ...,
            shape=shape,
            ay=ay,
            ax=ax,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, uy, ux, gt: (
                (
                    (
                        ((uy) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        * (xp.full(shape, 4, dtype=xp.uint32, device=device))
                    )
                    + (
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        * (xp.full(shape, 2, dtype=xp.uint32, device=device))
                    )
                )
                + (gt)
            ),
            i_0,
            ...,
            shape=shape,
            uy=uy,
            ux=ux,
            gt=gt,
        )
        zx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zx = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            zx,
            ...,
            shape=shape,
            x=x,
        )
        zy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zy = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, xp.float64),
            zy,
            ...,
            shape=shape,
            y=y,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, gt, zx, zy: (
                (
                    (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 18, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                        * (zx)
                    )
                    + (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 18, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape, 1, dtype=xp.uint32, device=device
                                            )
                                        )
                                        - (gt),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                        * (zy)
                    )
                )
                / (
                    (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 18, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                        * (zy)
                    )
                    + (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 18, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape, 1, dtype=xp.uint32, device=device
                                            )
                                        )
                                        - (gt),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                        * (zx)
                    )
                )
            ),
            z,
            ...,
            shape=shape,
            gt=gt,
            zx=zx,
            zy=zy,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        d = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, ay: (xp.astype(ax, xp.int32)) - (xp.astype(ay, xp.int32)),
            d,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d: (
                (
                    utils._cast_bool(
                        xp,
                        (d)
                        < (xp.full(shape, 226492416, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (d)
                        > (xp.full(shape, -226492416, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            d=d,
        )
        cond_0_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4: cond_0_1_2_3_4,
            cond_0_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            cond_0_1_2_3_4=cond_0_1_2_3_4,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6):
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z: (z) * (z),
                z2,
                ...,
                shape=shape,
                z=z,
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (z2) * (z2),
                z4,
                ...,
                shape=shape,
                z2=z2,
            )
            z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z8 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z4: (z4) * (z4),
                z8,
                ...,
                shape=shape,
                z4=z4,
            )
            cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cn0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                2.506848521335565,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn0,
                ...,
                shape=shape,
                z2=z2,
            )
            cn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cn2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 2.2855336234350774, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.9227540611112051,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn2,
                ...,
                shape=shape,
                z2=z2,
            )
            cn4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cn4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 0.15965700667756133, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.0093982071883745,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn4,
                ...,
                shape=shape,
                z2=z2,
            )
            cn0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
                cn0,
                ...,
                shape=shape,
                cn0=cn0,
                z4=z4,
                cn2=cn2,
            )
            cn4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cn4, z4: (
                    (cn4)
                    + (
                        (z4)
                        * (
                            xp.full(
                                shape,
                                8.116266383809054e-5,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn4,
                ...,
                shape=shape,
                cn4=cn4,
                z4=z4,
            )
            cn0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
                cn0,
                ...,
                shape=shape,
                cn0=cn0,
                z8=z8,
                cn4=cn4,
            )
            cd0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cd0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                2.840181854668896,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd0,
                ...,
                shape=shape,
                z2=z2,
            )
            cd2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cd2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (
                    (xp.full(shape, 3.03226090832491, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                1.5083284691366383,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd2,
                ...,
                shape=shape,
                z2=z2,
            )
            cd4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cd4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 0.35061013533424623, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.03311601651598859,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd4,
                ...,
                shape=shape,
                z2=z2,
            )
            cd0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
                cd0,
                ...,
                shape=shape,
                cd0=cd0,
                z4=z4,
                cd2=cd2,
            )
            cd4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cd4, z4: (
                    (cd4)
                    + (
                        (z4)
                        * (
                            xp.full(
                                shape,
                                0.0008307046818566012,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd4,
                ...,
                shape=shape,
                cd4=cd4,
                z4=z4,
            )
            cd0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
                cd0,
                ...,
                shape=shape,
                cd0=cd0,
                z8=z8,
                cd4=cd4,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, cn0, cd0: (cn0) / (cd0),
                r,
                ...,
                shape=shape,
                cn0=cn0,
                cd0=cd0,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4: ~(cond_0_1_2_3_4),
            cond_0_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            cond_0_1_2_3_4=cond_0_1_2_3_4,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7):
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
                r,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, gt: (
                (z)
                * (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(gt, xp.uint64),
                    )
                )
            ),
            z,
            ...,
            shape=shape,
            z=z,
            gt=gt,
        )
        r = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, r, i_0: (
                ((z) * (r))
                + (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        + (xp.astype(i_0, xp.uint64)),
                    )
                )
            ),
            r,
            ...,
            shape=shape,
            z=z,
            r=r,
            i_0=i_0,
        )
        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        res = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r: r, res, ..., shape=shape, r=r
        )
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, res: utils._cast_bool(
                xp,
                (
                    (
                        (utils._view_float64_as_uint64(xp, res))
                        + (xp.full(shape, 8, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                <= (xp.full(shape, 16, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            res=res,
        )
        if xp.any(cond_0_1_2_3_4_5):
            cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, ay, ax: (
                    (utils._cast_bool(xp, (ay) < (ax)))
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                ((ax) - (ay))
                                >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
                            )
                            >= (xp.full(shape, 25, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                ay=ay,
                ax=ax,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                impure: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                impure = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape, y, x: cr_atan2f_tiny(xp, shape, device, y, x),
                    impure,
                    ...,
                    shape=shape,
                    y=y,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape, impure: impure,
                    out,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cond_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, gt: utils._cast_bool(
                    xp, (gt) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                gt=gt,
            )
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9: cond_0_0_1_2_3_4_5_6_7_8_9,
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
            )
            if xp.any(cond_0_1_0_1_2):
                zh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, zy, zx: (zy) / (zx),
                    zh,
                    ...,
                    shape=shape,
                    zy=zy,
                    zx=zx,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, zh, zx, zy: (
                        (utils.mul_add_float64(xp, zh, -(zx), zy)) / (zx)
                    ),
                    zl,
                    ...,
                    shape=shape,
                    zh=zh,
                    zx=zx,
                    zy=zy,
                )

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9: ~(cond_0_0_1_2_3_4_5_6_7_8_9),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
            )
            if xp.any(cond_0_1_0_1_2_3):
                zh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, zx, zy: (zx) / (zy),
                    zh,
                    ...,
                    shape=shape,
                    zx=zx,
                    zy=zy,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, zh, zy, zx: (
                        (utils.mul_add_float64(xp, zh, -(zy), zx)) / (zy)
                    ),
                    zl,
                    ...,
                    shape=shape,
                    zh=zh,
                    zy=zy,
                    zx=zx,
                )

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            z2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_z2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_z2l = [z2l]
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, zh, zl, l_z2l: muldd(
                    xp, shape, device, zh, zl, zh, zl, l_z2l
                ),
                impure_0,
                ...,
                shape=shape,
                zh=zh,
                zl=zl,
                l_z2l=l_z2l,
            )
            z2l = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, l_z2l: l_z2l[0],
                z2l,
                ...,
                shape=shape,
                l_z2l=l_z2l,
            )
            z2h = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0: impure_0,
                z2h,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_pl = [pl]
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2h, z2l, l_pl: polydd(
                    xp,
                    shape,
                    device,
                    z2h,
                    z2l,
                    xp.full(shape, 40, dtype=xp.int32, device=device),
                    xp.full(shape, 20, dtype=xp.uint64, device=device),
                    l_pl,
                ),
                impure_0_1,
                ...,
                shape=shape,
                z2h=z2h,
                z2l=z2l,
                l_pl=l_pl,
            )
            pl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, l_pl: l_pl[0],
                pl,
                ...,
                shape=shape,
                l_pl=l_pl,
            )
            ph = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0_1: impure_0_1,
                ph,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            zh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, zh, gt: (
                    (zh)
                    * (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(gt, xp.uint64),
                        )
                    )
                ),
                zh,
                ...,
                shape=shape,
                zh=zh,
                gt=gt,
            )
            zl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, zl, gt: (
                    (zl)
                    * (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(gt, xp.uint64),
                        )
                    )
                ),
                zl,
                ...,
                shape=shape,
                zl=zl,
                gt=gt,
            )
            impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_pl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_pl_0 = [pl]
            impure_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, zh, zl, ph, pl, l_pl_0: muldd(
                    xp, shape, device, zh, zl, ph, pl, l_pl_0
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                zh=zh,
                zl=zl,
                ph=ph,
                pl=pl,
                l_pl_0=l_pl_0,
            )
            pl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, l_pl_0: l_pl_0[0],
                pl,
                ...,
                shape=shape,
                l_pl_0=l_pl_0,
            )
            ph = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0_1_2: impure_0_1_2,
                ph,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, ph, i_0: (
                    (ph)
                    + (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            + (xp.astype(i_0, xp.uint64)),
                        )
                    )
                ),
                sh,
                ...,
                shape=shape,
                ph=ph,
                i_0=i_0,
            )
            sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, i_0, sh, ph, pl: (
                    (
                        (
                            (
                                (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                        + (xp.astype(i_0, xp.uint64)),
                                    )
                                )
                                - (sh)
                            )
                            + (ph)
                        )
                        + (pl)
                    )
                    + (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 10, dtype=xp.uint64, device=device))
                            + (xp.astype(i_0, xp.uint64)),
                        )
                    )
                ),
                sl,
                ...,
                shape=shape,
                i_0=i_0,
                sh=sh,
                ph=ph,
                pl=pl,
            )
            impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_sl = [sl]
            impure_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, sh, sl, e_sl: fasttwosum(xp, shape, device, sh, sl, e_sl),
                impure_0_1_2_3,
                ...,
                shape=shape,
                sh=sh,
                sl=sl,
                e_sl=e_sl,
            )
            sl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, e_sl: e_sl[0],
                sl,
                ...,
                shape=shape,
                e_sl=e_sl,
            )
            sh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                sh,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5, lambda shape, sh: sh, th, ..., shape=shape, sh=sh
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, sh: utils._cast_bool(
                    xp,
                    (
                        (sh)
                        + (
                            (sh)
                            * (
                                xp.full(
                                    shape,
                                    8.673617379884035e-19,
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
                                    shape,
                                    8.673617379884035e-19,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                sh=sh,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape, sh, sl: utils._cast_bool(
                        xp,
                        ((sh) * (sl))
                        < (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                    sh=sh,
                    sl=sl,
                )
                if xp.any(cond_0_1_0_1_2_3_4):
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, th: utils._view_uint64_as_float64(
                            xp,
                            (utils._view_float64_as_uint64(xp, th))
                            - (
                                xp.astype(
                                    utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, th))
                                            & (
                                                xp.full(
                                                    shape,
                                                    268435455,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (
                                            xp.full(
                                                shape, 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    xp.uint64,
                                )
                            ),
                        ),
                        th,
                        ...,
                        shape=shape,
                        th=th,
                    )

                cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape, sh, sl: utils._cast_bool(
                        xp,
                        ((sh) * (sl))
                        > (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    sh=sh,
                    sl=sl,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5):
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, th: utils._view_uint64_as_float64(
                            xp,
                            (utils._view_float64_as_uint64(xp, th))
                            | (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        ),
                        th,
                        ...,
                        shape=shape,
                        th=th,
                    )

                cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            r = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5, lambda shape, th: th, r, ..., shape=shape, th=th
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        rf: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        rf = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            rf,
            ...,
            shape=shape,
            r=r,
        )
        out = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, rf: rf, out, ..., shape=shape, rf=rf
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_atan2f\n", end="")
    raise RuntimeError()
