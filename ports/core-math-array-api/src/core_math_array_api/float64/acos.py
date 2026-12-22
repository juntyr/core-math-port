# Correctly-rounded arc cosine of binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/acos/acos.c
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


def twosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
    t: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = (a) + (b)
    a_prime: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    a_prime = (s) - (b)
    b_prime: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    b_prime = (s) - (a_prime)
    delta_a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    delta_a = (a) - (a_prime)
    delta_b: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    delta_b = (b) - (b_prime)
    t[0] = (delta_a) + (delta_b)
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


def sum[Shape: tuple[int, ...], Device: utils.Device](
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
            t_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            t_sl = [sl]
            tmp = twosum(xp, device, xh, ch, t_sl)
            sl = t_sl[0]

        sh = tmp

    l[0] = ((xl) + (cl)) + (sl)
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
    ahhh = (xh) * (ch)
    l[0] = (((xh) * (cl)) + ((xl) * (ch))) + (
        utils.mul_add_float64(xp, xh, ch, -(ahhh))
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
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = fasttwosum(
            xp,
            device,
            utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0),
            l[0],
            l,
        )
        ch = tmp

    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = (
        utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1)
    ) + (l[0])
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
                    e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_cl = [cl]
                    tmp_0_0 = fastsum(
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

                ch = tmp_0_0

            if xp.all(r_break):
                break

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def as_acos_refine[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    phi: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    phi = xp.asarray(phi, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s2 = (x) * (x)
    dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx2 = utils.mul_add_float64(xp, x, x, -(s2))
    c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_c2l = [c2l]
            tmp = fasttwosum(
                xp,
                device,
                xp.full((), 1, dtype=xp.float64, device=device),
                -(s2),
                e_c2l,
            )
            c2l = e_c2l[0]

        c2h = tmp

    c2l = (c2l) - (dx2)
    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_c2l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_c2l_0 = [c2l]
            tmp_0 = fasttwosum(xp, device, c2h, c2l, e_c2l_0)
            c2l = e_c2l_0[0]

        c2h = tmp_0

    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch = xp.sqrt(c2h)
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = ((c2l) - (utils.mul_add_float64(xp, ch, ch, -(c2h)))) * (
        (xp.full((), 0.5, dtype=xp.float64, device=device)) / (ch)
    )
    jf: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    jf = xp.astype(
        xp.round(
            (
                xp.abs(
                    (phi)
                    - (xp.full((), 1.5707963267948966, dtype=xp.float64, device=device))
                )
            )
            * (xp.full((), 20.371832715762604, dtype=xp.float64, device=device))
        ),
        xp.int32,
    )
    s: utils.ShapedArray[
        tuple[typing.Literal[33], typing.Literal[2]], Device, utils.float64
    ]
    s = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000000679610372051828,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.049067674327418015, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000001634582362244256,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0980171403295606, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000003726947147046568,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.14673047445536175, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000007991079068461731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19509032201612828, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000008751431529719663,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2429801799032639, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000001892797870777425,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2902846772544624, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000004200094003347509,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.33688985339222005, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000010050772696461588,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.3826834323650898, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000009411189816295473,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.4275550934302821, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000006516678136069013,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.47139673682599764, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000045712707523615624,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5141027441932218, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000004709410940561677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5555702330196022, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000013438641936579467,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5956993044924334, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000010420901929280035,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6343932841636455, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004048903774929669,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6715589548470184, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004833646656726457,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7071067811865476, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000014708616952297345,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7409511253549591, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003256590703364977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.773010453362737, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003306060980481491,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8032075314806449, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000014073856984728024,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8314696123025452, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004818344793633662,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8577286100002721, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000019843248405890562,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.881921264348355, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000006609754468748431,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9039892931234433, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000017645047084336677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9238795325112867, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002789637954769834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9415440651830208, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000405538698618757,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9569403357322088, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000018365300348428844,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.970031253194544, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000018546939997825006,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9807852804032304, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004098730993704711,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.989176509964781, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004248691367830441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9951847266721969, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012291693337075465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9987954562051724, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    Ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Ch = utils._index_flat(
        xp,
        utils._index_flat(
            xp,
            s,
            xp.astype(
                (xp.full((), 32, dtype=xp.int32, device=device)) - (jf), xp.uint64
            ),
        ),
        1,
    )
    Cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Cl = utils._index_flat(
        xp,
        utils._index_flat(
            xp,
            s,
            xp.astype(
                (xp.full((), 32, dtype=xp.int32, device=device)) - (jf), xp.uint64
            ),
        ),
        0,
    )
    Sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Sh = utils._index_flat(xp, utils._index_flat(xp, s, xp.astype(jf, xp.uint64)), 1)
    Sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Sl = utils._index_flat(xp, utils._index_flat(xp, s, xp.astype(jf, xp.uint64)), 0)
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    dsh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dsh = (ax) - (Sh)
    dsl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dsl = -(Sl)
    dch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dch = (ch) - (Ch)
    dcl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dcl = (cl) - (Cl)
    Sc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Sc = (
        utils.mul_add_float64(
            xp, Sh, dch, xp.full((), 0.09375, dtype=xp.float64, device=device)
        )
    ) - (xp.full((), 0.09375, dtype=xp.float64, device=device))
    dSc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dSc = utils.mul_add_float64(xp, Sh, dch, -(Sc))
    Cs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Cs = (
        utils.mul_add_float64(
            xp, Ch, dsh, xp.full((), 0.09375, dtype=xp.float64, device=device)
        )
    ) - (xp.full((), 0.09375, dtype=xp.float64, device=device))
    dCs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dCs = utils.mul_add_float64(xp, Ch, dsh, -(Cs))
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = (Cs) - (Sc)
    dv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dv = ((((Ch) * (dsl)) + ((Cl) * (dsh))) - (((Sh) * (dcl)) + ((Sl) * (dch)))) - (
        (dSc) - (dCs)
    )
    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_dv: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_dv = [dv]
            tmp_0_1 = fasttwosum(xp, device, v, dv, e_dv)
            dv = e_dv[0]

        v = tmp_0_1

    sgn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sgn = xp.copysign(xp.full((), 1, dtype=xp.float64, device=device), x)
    jt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    jt = (xp.full((), 32, dtype=xp.float64, device=device)) - (
        (xp.astype(jf, xp.float64)) * (sgn)
    )
    c: utils.ShapedArray[
        tuple[typing.Literal[5], typing.Literal[2]], Device, utils.float64
    ]
    c = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000006116918166452386,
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
                        0.000000000000000009251858539842912,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.075, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000027755122382264164,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.044642857142857144, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000003892844186564838,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.030381944444440517, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014675605165000499,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    ct: utils.ShapedArray[tuple[typing.Literal[3]], Device, utils.float64]
    ct = xp.stack(
        [
            xp.full((), 0.022372159104814857, dtype=xp.float64, device=device),
            xp.full((), 0.017352737142070387, dtype=xp.float64, device=device),
            xp.full((), 0.013992707164303743, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    dv2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_dv2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_dv2 = [dv2]
            tmp_0_0 = muldd(xp, device, v, dv, v, dv, l_dv2)
            dv2 = l_dv2[0]

        v2 = tmp_0_0

    v = (v) * (-(sgn))
    dv = (dv) * (-(sgn))
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fl = (v2) * (
        (utils._index_flat(xp, ct, 0))
        + (
            (v2)
            * ((utils._index_flat(xp, ct, 1)) + ((v2) * (utils._index_flat(xp, ct, 2))))
        )
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl = [fl]
            tmp_0_1_2 = polydd(
                xp,
                device,
                v2,
                dv2,
                xp.full((), 5, dtype=xp.int32, device=device),
                c,
                l_fl,
            )
            fl = l_fl[0]

        fh = tmp_0_1_2

    if True:  # scope
        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0 = [fl]
            tmp_0_0_1 = muldd(xp, device, v, dv, fh, fl, l_fl_0)
            fl = l_fl_0[0]

        fh = tmp_0_0_1

    ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ph = (jt) * (xp.full((), 0.04908738521234035, dtype=xp.float64, device=device))
    pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    pl = (
        xp.full((), 0.0000000000000001684469643174416, dtype=xp.float64, device=device)
    ) * (jt)
    ps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ps = (
        xp.full(
            (),
            -0.0000000000000000000000000000003917809439666406,
            dtype=xp.float64,
            device=device,
        )
    ) * (jt)
    if True:  # scope
        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_ps: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_ps = [ps]
            tmp_0_1_2_3 = sum(xp, device, fh, fl, pl, ps, l_ps)
            ps = l_ps[0]

        pl = tmp_0_1_2_3

    if True:  # scope
        tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_pl = [pl]
            tmp_0_0_1_2 = fasttwosum(xp, device, ph, pl, e_pl)
            pl = e_pl[0]

        ph = tmp_0_0_1_2

    if True:  # scope
        tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_ps: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_ps = [ps]
            tmp_0_1_2_3_4 = fasttwosum(xp, device, pl, ps, e_ps)
            ps = e_ps[0]

        pl = tmp_0_1_2_3_4

    if True:  # scope
        tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_pl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_pl_0 = [pl]
            tmp_0_0_1_2_3 = fasttwosum(xp, device, ph, pl, e_pl_0)
            pl = e_pl_0[0]

        ph = tmp_0_0_1_2_3

    if True:  # scope
        tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_ps_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_ps_0 = [ps]
            tmp_0_1_2_3_4_5 = fasttwosum(xp, device, pl, ps, e_ps_0)
            ps = e_ps_0[0]

        pl = tmp_0_1_2_3_4_5

    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = pl
    e: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    e = xp.astype(
        (
            (
                (utils._view_float64_as_uint64(xp, t))
                >> (xp.full((), 52, dtype=xp.uint64, device=device))
            )
            & (xp.full((), 2047, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 1023, dtype=xp.uint64, device=device)),
        xp.int64,
    )
    e = (xp.full((), 52, dtype=xp.int64, device=device)) - (
        (xp.full((), 107, dtype=xp.int64, device=device)) + (e)
    )
    e = xp.where(
        utils._cast_bool(xp, (e) < (xp.full((), 0, dtype=xp.int64, device=device))),
        xp.full((), 0, dtype=xp.int64, device=device),
        e,
    )
    e = xp.where(
        utils._cast_bool(xp, (e) > (xp.full((), 52, dtype=xp.int64, device=device))),
        xp.full((), 52, dtype=xp.int64, device=device),
        e,
    )
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m = (xp.full((), 4503599627370496, dtype=xp.uint64, device=device)) - (
        (xp.full((), 1, dtype=xp.uint64, device=device)) << (xp.astype(e, xp.uint64))
    )
    e = xp.where(
        utils._cast_bool(xp, (e) == (xp.full((), 0, dtype=xp.int64, device=device))),
        xp.full((), 64, dtype=xp.int64, device=device),
        e,
    )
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
                lambda t, e, m: utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, t))
                            + (
                                (xp.full((), 1, dtype=xp.uint64, device=device))
                                << (
                                    xp.astype(
                                        (e)
                                        - (
                                            xp.full(
                                                (), 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                )
                            )
                        )
                        & (m)
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0,
                ...,
                t=t,
                e=e,
                m=m,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (x)
                            == (
                                xp.full(
                                    (),
                                    0.999999999999936,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full(
                                    (),
                                    0.00000035762786865234566,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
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
                        lambda x: utils._cast_bool(
                            xp,
                            (x)
                            == (
                                xp.full(
                                    (),
                                    0.08298723566019295,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full(
                                    (),
                                    1.4877135408445967,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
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
                        lambda x: utils._cast_bool(
                            xp,
                            (x)
                            == (
                                xp.full(
                                    (),
                                    0.0009717008771394217,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0_1,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (),
                                    1.5698246257648434,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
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
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (x)
                            == (
                                xp.full(
                                    (),
                                    0.999999999999984,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full(
                                    (),
                                    0.0000001788139343261721,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2,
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
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (x)
                            == (
                                xp.full(
                                    (),
                                    0.038214879531014476,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda: xp.full(
                                    (),
                                    1.5325721397906955,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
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

                w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                w = utils._apply_where_with_out(
                    xp, cond_0, lambda ps: ps, w, ..., ps=ps
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0,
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
                        cond_0_1_0_1_2_3_4,
                        ...,
                        w=w,
                        t=t,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda cond_0_1_0_1_2_3_4: cond_0_1_0_1_2_3_4,
                            cond_0_1_2,
                            ...,
                            cond_0_1_0_1_2_3_4=cond_0_1_0_1_2_3_4,
                        )
                        if xp.any(cond_0_1_2):
                            t = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda t: utils._view_uint64_as_float64(
                                    xp,
                                    (utils._view_float64_as_uint64(xp, t))
                                    - (xp.full((), 1, dtype=xp.uint64, device=device)),
                                ),
                                t,
                                ...,
                                t=t,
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
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda cond_0_1_0_1_2_3_4: ~(cond_0_1_0_1_2_3_4),
                            cond_0_1_2_0,
                            ...,
                            cond_0_1_0_1_2_3_4=cond_0_1_0_1_2_3_4,
                        )
                        if xp.any(cond_0_1_2_0):
                            t = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda t: utils._view_uint64_as_float64(
                                    xp,
                                    (utils._view_float64_as_uint64(xp, t))
                                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                                ),
                                t,
                                ...,
                                t=t,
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

                pl = utils._apply_where_with_out(xp, cond_0, lambda t: t, pl, ..., t=t)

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
                xp, cond, lambda ph, pl: (ph) + (pl), out, ..., ph=ph, pl=pl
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


def acos[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded arc cosine of binary64 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = acos_impl(xp, device, x)
    return out


def acos_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cc: utils.ShapedArray[
        tuple[typing.Literal[33], typing.Literal[8]], Device, utils.float64
    ]
    cc = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
                    xp.full((), 0.07500000000000245, dtype=xp.float64, device=device),
                    xp.full((), 0.04464285713908024, dtype=xp.float64, device=device),
                    xp.full((), 0.030381947204790895, dtype=xp.float64, device=device),
                    xp.full((), 0.022371123953315995, dtype=xp.float64, device=device),
                    xp.full((), 0.017545030634765875, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.001306682371262, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010272312753221834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.16784677438667686, dtype=xp.float64, device=device),
                    xp.full((), 0.07605755082168193, dtype=xp.float64, device=device),
                    xp.full((), 0.04560611511468846, dtype=xp.float64, device=device),
                    xp.full((), 0.03127197994665597, dtype=xp.float64, device=device),
                    xp.full((), 0.023204175080719345, dtype=xp.float64, device=device),
                    xp.full((), 0.01813702727720864, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0026226493445232, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010324808391048493,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.16904358442931514, dtype=xp.float64, device=device),
                    xp.full((), 0.07713800795263458, dtype=xp.float64, device=device),
                    xp.full((), 0.04659770185494099, dtype=xp.float64, device=device),
                    xp.full((), 0.032195230967127425, dtype=xp.float64, device=device),
                    xp.full((), 0.02407353478002872, dtype=xp.float64, device=device),
                    xp.full((), 0.018962819849856524, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0039480328184027, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004880658832674078,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17025745995687916, dtype=xp.float64, device=device),
                    xp.full((), 0.07824204769439795, dtype=xp.float64, device=device),
                    xp.full((), 0.04761867877111798, dtype=xp.float64, device=device),
                    xp.full((), 0.033153209921377505, dtype=xp.float64, device=device),
                    xp.full((), 0.02498263659298405, dtype=xp.float64, device=device),
                    xp.full((), 0.019833136635432416, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0052829675705146, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005363981194877168,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1714887748961512, dtype=xp.float64, device=device),
                    xp.full((), 0.07937037178898688, dtype=xp.float64, device=device),
                    xp.full((), 0.04867015579810387, dtype=xp.float64, device=device),
                    xp.full((), 0.03414751078016791, dtype=xp.float64, device=device),
                    xp.full((), 0.025933632038683794, dtype=xp.float64, device=device),
                    xp.full((), 0.02075075895904277, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0066275913431422, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000025043560802184795,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1727379143449484, dtype=xp.float64, device=device),
                    xp.full((), 0.08052370858666096, dtype=xp.float64, device=device),
                    xp.full((), 0.049753294022480216, dtype=xp.float64, device=device),
                    xp.full((), 0.03517981415984476, dtype=xp.float64, device=device),
                    xp.full((), 0.026928807591782303, dtype=xp.float64, device=device),
                    xp.full((), 0.02171866611847143, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0079820449321606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000051752227787916015,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17400527499741067, dtype=xp.float64, device=device),
                    xp.full((), 0.08170281427717771, dtype=xp.float64, device=device),
                    xp.full((), 0.050869308474490754, dtype=xp.float64, device=device),
                    xp.full((), 0.03625189277972148, dtype=xp.float64, device=device),
                    xp.full((), 0.02797059432865489, dtype=xp.float64, device=device),
                    xp.full((), 0.02274005123199257, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.009346472279358, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007629540267778587,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17529126558904862, dtype=xp.float64, device=device),
                    xp.full((), 0.08290847418852791, dtype=xp.float64, device=device),
                    xp.full((), 0.05201947109659118, dtype=xp.float64, device=device),
                    xp.full((), 0.03736561731116814, dtype=xp.float64, device=device),
                    xp.full((), 0.02906157834900464, dtype=xp.float64, device=device),
                    xp.full((), 0.02381833849793686, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0107210205683146, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002633607878967623,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17659630736263912, dtype=xp.float64, device=device),
                    xp.full((), 0.08414150415743897, dtype=xp.float64, device=device),
                    xp.full((), 0.053205113901311565, dtype=xp.float64, device=device),
                    xp.full((), 0.03852296265002882, dtype=xp.float64, device=device),
                    xp.full((), 0.030204512042283655, dtype=xp.float64, device=device),
                    xp.full((), 0.024957202004750934, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.012105840324008, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007582727232984953,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1779208345561254, dtype=xp.float64, device=device),
                    xp.full((), 0.08540275197624252, dtype=xp.float64, device=device),
                    xp.full((), 0.054427632332191146, dtype=xp.float64, device=device),
                    xp.full((), 0.03972601464683018, dtype=xp.float64, device=device),
                    xp.full((), 0.031402326275148516, dtype=xp.float64, device=device),
                    xp.full((), 0.02616058624522311, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0135010855163171, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000008705804407322068,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17926529491375298, dtype=xp.float64, device=device),
                    xp.full((), 0.08669309892103778, dtype=xp.float64, device=device),
                    xp.full((), 0.05568848884267018, dtype=xp.float64, device=device),
                    xp.full((), 0.04097697733236641, dtype=xp.float64, device=device),
                    xp.full((), 0.032658143583756905, dtype=xp.float64, device=device),
                    xp.full((), 0.027432728505230583, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0149069136676179, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005584635415072094,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18063015022175238, dtype=xp.float64, device=device),
                    xp.full((), 0.08801346136644568, dtype=xp.float64, device=device),
                    xp.full((), 0.05698921670905097, dtype=xp.float64, device=device),
                    xp.full((), 0.04227818067968124, dtype=xp.float64, device=device),
                    xp.full((), 0.03397529246312682, dtype=xp.float64, device=device),
                    xp.full((), 0.028778183316017197, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.016323485964662, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004943036930497581,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18201587686996573, dtype=xp.float64, device=device),
                    xp.full((), 0.08936479249264101, dtype=xp.float64, device=device),
                    xp.full((), 0.05833142409498014, dtype=xp.float64, device=device),
                    xp.full((), 0.043632088947248356, dtype=xp.float64, device=device),
                    xp.full((), 0.03535732285511971, dtype=xp.float64, device=device),
                    xp.full((), 0.030201849179888156, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.01775096737495, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000007704611664224385,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1834229664409061, dtype=xp.float64, device=device),
                    xp.full((), 0.0907480840907769, dtype=xp.float64, device=device),
                    xp.full((), 0.05971679838636836, dtype=xp.float64, device=device),
                    xp.full((), 0.04504130965231789, dtype=xp.float64, device=device),
                    xp.full((), 0.03680802294698516, dtype=xp.float64, device=device),
                    xp.full((), 0.03170899780259637, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0191895267678206, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010613869097246791,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18485192632783798, dtype=xp.float64, device=device),
                    xp.full((), 0.09216436847337668, dtype=xp.float64, device=device),
                    xp.full((), 0.06114711081726455, dtype=xp.float64, device=device),
                    xp.full((), 0.04650860322798978, dtype=xp.float64, device=device),
                    xp.full((), 0.03833143740394233, dtype=xp.float64, device=device),
                    xp.full((), 0.03330530609192075, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.020639337040483, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005046596408196905,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18630328038357294, dtype=xp.float64, device=device),
                    xp.full((), 0.09361472049676994, dtype=xp.float64, device=device),
                    xp.full((), 0.06262422140895323, dtype=xp.float64, device=device),
                    xp.full((), 0.04803689342264397, dtype=xp.float64, device=device),
                    xp.full((), 0.0399318871721141, dtype=xp.float64, device=device),
                    xp.full((), 0.034996891211373504, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0221005752492498, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002632985627554085,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18777756960179107, dtype=xp.float64, device=device),
                    xp.full((), 0.09510025970319369, dtype=xp.float64, device=device),
                    xp.full((), 0.06415008424646194, dtype=xp.float64, device=device),
                    xp.full((), 0.04962927850595579, dtype=xp.float64, device=device),
                    xp.full((), 0.041613991002434146, dtype=xp.float64, device=device),
                    xp.full((), 0.03679034901104606, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.023573422746221, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004986625487259925,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1892753528328202, dtype=xp.float64, device=device),
                    xp.full((), 0.09662215259076998, dtype=xp.float64, device=device),
                    xp.full((), 0.06572675311876787, dtype=xp.float64, device=device),
                    xp.full((), 0.05128904335191378, dtype=xp.float64, device=device),
                    xp.full((), 0.04338268886209552, dtype=xp.float64, device=device),
                    xp.full((), 0.03869279619479937, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0250580653217043, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007113659424223031,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19079720753593998, dtype=xp.float64, device=device),
                    xp.full((), 0.098181615020215, dtype=xp.float64, device=device),
                    xp.full((), 0.06735638755129844, dtype=xp.float64, device=device),
                    xp.full((), 0.05301967247610405, dtype=xp.float64, device=device),
                    xp.full((), 0.045243267417909905, dtype=xp.float64, device=device),
                    xp.full((), 0.040711916624879975, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0265546933526606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004741503323356409,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19234373057042067, dtype=xp.float64, device=device),
                    xp.full((), 0.09977991476783336, dtype=xp.float64, device=device),
                    xp.full((), 0.06904125926185173, dtype=xp.float64, device=device),
                    xp.full((), 0.05482486411210767, dtype=xp.float64, device=device),
                    xp.full((), 0.047201387795830774, dtype=xp.float64, device=device),
                    xp.full((), 0.04285601221223663, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0280635019574904, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000006544150189403774,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19391553902766198, dtype=xp.float64, device=device),
                    xp.full((), 0.10141837423511331, dtype=xp.float64, device=device),
                    xp.full((), 0.07078375907384295, dtype=xp.float64, device=device),
                    xp.full((), 0.05670854542026126, dtype=xp.float64, device=device),
                    xp.full((), 0.04926311584312992, dtype=xp.float64, device=device),
                    xp.full((), 0.04513405889405559, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0295846911574884, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018862205210991434,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19551327110696476, dtype=xp.float64, device=device),
                    xp.full((), 0.10309837332606804, dtype=xp.float64, device=device),
                    xp.full((), 0.07258640432384057, dtype=xp.float64, device=device),
                    xp.full((), 0.058674888931353975, dtype=xp.float64, device=device),
                    xp.full((), 0.051434955144605846, dtype=xp.float64, device=device),
                    xp.full((), 0.047555768260165374, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.03111846604532, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000010973504492523829,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19713758703764944, dtype=xp.float64, device=device),
                    xp.full((), 0.10482135250437417, dtype=xp.float64, device=device),
                    xp.full((), 0.07445184680371966, dtype=xp.float64, device=device),
                    xp.full((), 0.060728330338186684, dtype=xp.float64, device=device),
                    xp.full((), 0.05372388307209112, dtype=xp.float64, device=device),
                    xp.full((), 0.0501316554579512, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.032665036960893, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005777325521136841,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19878917005043129, dtype=xp.float64, device=device),
                    xp.full((), 0.1065888160433455, dtype=xp.float64, device=device),
                    xp.full((), 0.07638288128146625, dtype=xp.float64, device=device),
                    xp.full((), 0.06287358775942568, dtype=xp.float64, device=device),
                    xp.full((), 0.05613739017780643, dtype=xp.float64, device=device),
                    xp.full((), 0.05287311408237694, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.034224619675018, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023661883234451118,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20046872740117394, dtype=xp.float64, device=device),
                    xp.full((), 0.10840233548285985, dtype=xp.float64, device=device),
                    xp.full((), 0.07838245464875056, dtype=xp.float64, device=device),
                    xp.full((), 0.06511568261298507, dtype=xp.float64, device=device),
                    xp.full((), 0.05868352327723228, dtype=xp.float64, device=device),
                    xp.full((), 0.05579249884492122, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0357974355812862, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000065788579651732,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20217699145037338, dtype=xp.float64, device=device),
                    xp.full((), 0.11026355330853643, dtype=xp.float64, device=device),
                    xp.full((), 0.08045367574789515, dtype=xp.float64, device=device),
                    xp.full((), 0.06745996225042895, dtype=xp.float64, device=device),
                    xp.full((), 0.061370932606649074, dtype=xp.float64, device=device),
                    xp.full((), 0.058903216914174855, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0373837118966067, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006207970775472474,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20391472080197204, dtype=xp.float64, device=device),
                    xp.full((), 0.11217418686975172, dtype=xp.float64, device=device),
                    xp.full((), 0.08259982593584134, dtype=xp.float64, device=device),
                    xp.full((), 0.06991212451977759, dtype=xp.float64, device=device),
                    xp.full((), 0.06420892348492202, dtype=xp.float64, device=device),
                    xp.full((), 0.06221982893322902, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.038983681870887, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002310007649575221,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20568270150537454, dtype=xp.float64, device=device),
                    xp.full((), 0.11413603255449556, dtype=xp.float64, device=device),
                    xp.full((), 0.08482437044822028, dtype=xp.float64, device=device),
                    xp.full((), 0.07247824444183808, dtype=xp.float64, device=device),
                    xp.full((), 0.06720751295915377, dtype=xp.float64, device=device),
                    xp.full((), 0.06575816084678915, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0405975850063638, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000040405187993459635,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20748174832482794, dtype=xp.float64, device=device),
                    xp.full((), 0.11615097024061834, dtype=xp.float64, device=device),
                    xp.full((), 0.08713097063272394, dtype=xp.float64, device=device),
                    xp.full((), 0.07516480320499243, dtype=xp.float64, device=device),
                    xp.full((), 0.07037749197027102, dtype=xp.float64, device=device),
                    xp.full((), 0.06953542781647264, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.042225667287128, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000010289845986206202,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20931270608064942, dtype=xp.float64, device=device),
                    xp.full((), 0.11822096804471938, dtype=xp.float64, device=device),
                    xp.full((), 0.08952349712771514, dtype=xp.float64, device=device),
                    xp.full((), 0.07797871970553213, dtype=xp.float64, device=device),
                    xp.full((), 0.07373049363834269, dtype=xp.float64, device=device),
                    xp.full((), 0.07357037166865335, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0438681814194257, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000027122202983822705,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.21117645106712987, dtype=xp.float64, device=device),
                    xp.full((), 0.12034808739179302, dtype=xp.float64, device=device),
                    xp.full((), 0.09200604406949214, dtype=xp.float64, device=device),
                    xp.full((), 0.08092738488543313, dtype=xp.float64, device=device),
                    xp.full((), 0.07727906833947219, dtype=xp.float64, device=device),
                    xp.full((), 0.0778834135085991, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0455253870833516, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007452575137576243,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.21307389255231884, dtype=xp.float64, device=device),
                    xp.full((), 0.1225344884307988, dtype=xp.float64, device=device),
                    xp.full((), 0.09458294441992197, dtype=xp.float64, device=device),
                    xp.full((), 0.08401869914726391, dtype=xp.float64, device=device),
                    xp.full((), 0.08103676632764859, dtype=xp.float64, device=device),
                    xp.full((), 0.08249682335111362, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0471975511965979, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000001072081766451091,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2150059743653076, dtype=xp.float64, device=device),
                    xp.full((), 0.12478243582357847, dtype=xp.float64, device=device),
                    xp.full((), 0.09725878651537391, dtype=xp.float64, device=device),
                    xp.full((), 0.08726111315711081, dtype=xp.float64, device=device),
                    xp.full((), 0.08501822874734656, dtype=xp.float64, device=device),
                    xp.full((), 0.08743490886564396, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ax = (utils._view_float64_as_uint64(xp, ix)) << (
        xp.full((), 1, dtype=xp.uint64, device=device)
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    jd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    f0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    f0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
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
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    > (
                        xp.full((), 9205357638345293824, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: cond_0, cond_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1):
                    off: utils.ShapedArray[
                        tuple[typing.Literal[2], typing.Literal[2]],
                        Device,
                        utils.float64,
                    ]
                    off = xp.stack(
                        [
                            xp.stack(
                                [
                                    xp.full((), 0, dtype=xp.float64, device=device),
                                    xp.full((), 0, dtype=xp.float64, device=device),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        3.141592653589793,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.00000000000000012246467991473532,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                        ],
                        axis=0,
                    )
                    k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    k = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ix: xp.astype(
                            (utils._view_float64_as_uint64(xp, ix))
                            >> (xp.full((), 63, dtype=xp.uint64, device=device)),
                            xp.int64,
                        ),
                        k,
                        ...,
                        ix=ix,
                    )
                    f0h = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda off, k: utils._index_flat(
                            xp, utils._index_flat(xp, off, xp.astype(k, xp.uint64)), 0
                        ),
                        f0h,
                        ...,
                        off=off,
                        k=k,
                    )
                    f0l = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda off, k: utils._index_flat(
                            xp, utils._index_flat(xp, off, xp.astype(k, xp.uint64)), 1
                        ),
                        f0l,
                        ...,
                        off=off,
                        k=k,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                >= (
                                    xp.full(
                                        (),
                                        9214364837600034816,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ax: utils._cast_bool(
                                        xp,
                                        (ax)
                                        == (
                                            xp.full(
                                                (),
                                                9214364837600034816,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    ax=ax,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda f0h, f0l: (f0h) + (f0l),
                                            out,
                                            ...,
                                            f0h=f0h,
                                            f0l=f0l,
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
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ax: utils._cast_bool(
                                        xp,
                                        (ax)
                                        > (
                                            xp.full(
                                                (),
                                                18437736874454810624,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0,
                                    ...,
                                    ax=ax,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda x: (x) + (x),
                                            out,
                                            ...,
                                            x=x,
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
                                    xp,
                                    cond_0_1_2,
                                    lambda: xp.full(
                                        (),
                                        float("nan"),
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    out,
                                    ...,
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

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                            cond_0_1,
                            ...,
                            cond_0_1=cond_0_1,
                            r_return=r_return,
                        )

                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x: (
                            (xp.full((), 2, dtype=xp.float64, device=device))
                            - (
                                (xp.full((), 2, dtype=xp.float64, device=device))
                                * (xp.abs(x))
                            )
                        ),
                        t,
                        ...,
                        x=x,
                    )
                    jd = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda t: xp.round(
                            (t) * (xp.full((), 32, dtype=xp.float64, device=device))
                        ),
                        jd,
                        ...,
                        t=t,
                    )
                    z = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda t, x: xp.copysign(xp.sqrt(t), x),
                        z,
                        ...,
                        t=t,
                        x=x,
                    )
                    zl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z, t: (
                            (utils.mul_add_float64(xp, z, z, -(t)))
                            * (
                                (
                                    (xp.full((), -0.5, dtype=xp.float64, device=device))
                                    / (t)
                                )
                                * (z)
                            )
                        ),
                        zl,
                        ...,
                        z=z,
                        t=t,
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda t, jd: (
                            ((xp.full((), 0.25, dtype=xp.float64, device=device)) * (t))
                            - (
                                (jd)
                                * (
                                    xp.full(
                                        (), 0.0078125, dtype=xp.float64, device=device
                                    )
                                )
                            )
                        ),
                        t,
                        ...,
                        t=t,
                        jd=jd,
                    )
                    eps = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z, t: (
                            (
                                (xp.abs((z) * (t)))
                                * (
                                    xp.full(
                                        (),
                                        0.0000000000000003434752482434078,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            + (
                                xp.full(
                                    (),
                                    0.00000000000000000000000000000002465190328815662,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        ),
                        eps,
                        ...,
                        z=z,
                        t=t,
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
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    f0h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (), 1.5707963267948966, dtype=xp.float64, device=device
                        ),
                        f0h,
                        ...,
                    )
                    f0l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (),
                            0.00000000000000006123233995736766,
                            dtype=xp.float64,
                            device=device,
                        ),
                        f0l,
                        ...,
                    )
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                <= (
                                    xp.full(
                                        (),
                                        9079256848778919936,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_0,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2_0):
                            c: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            c = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda: xp.full(
                                    (),
                                    -0.16666666666666666,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                c,
                                ...,
                            )
                            v: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            v = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda ax, x, c: xp.where(
                                    utils._cast_bool(
                                        xp,
                                        (ax)
                                        <= (
                                            xp.full(
                                                (),
                                                8726119445307494376,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    xp.full((), 0, dtype=xp.float64, device=device),
                                    ((x) * (x)) * ((c) * (x)),
                                ),
                                v,
                                ...,
                                ax=ax,
                                x=x,
                                c=c,
                            )
                            h: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            w: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            if True:  # scope
                                tmp: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    e_w: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_w = [w]
                                    tmp = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda f0h, x, e_w: fasttwosum(
                                            xp, device, f0h, -(x), e_w
                                        ),
                                        tmp,
                                        ...,
                                        f0h=f0h,
                                        x=x,
                                        e_w=e_w,
                                    )
                                    w = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda e_w: e_w[0],
                                        w,
                                        ...,
                                        e_w=e_w,
                                    )

                                h = utils._apply_where_with_out(
                                    xp, cond_0_1_2_0, lambda tmp: tmp, h, ..., tmp=tmp
                                )

                            l: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            l = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda v, w, f0l: (v) + ((w) + (f0l)),
                                l,
                                ...,
                                v=v,
                                w=w,
                                f0l=f0l,
                            )
                            eps1: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            eps1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda: xp.full(
                                    (),
                                    0.000000000000000000000001990403348955723,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                eps1,
                                ...,
                            )
                            lb: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            lb = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda h, l, eps1: (h) + ((l) - (eps1)),
                                lb,
                                ...,
                                h=h,
                                l=l,
                                eps1=eps1,
                            )
                            ub: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ub = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda h, l, eps1: (h) + ((l) + (eps1)),
                                ub,
                                ...,
                                h=h,
                                l=l,
                                eps1=eps1,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda lb, ub: utils._cast_bool(xp, (lb) != (ub)),
                                    cond_0_1_2_3_0_1,
                                    ...,
                                    lb=lb,
                                    ub=ub,
                                )
                                if xp.any(cond_0_1_2_3_0_1):
                                    if True:  # scope
                                        tmp_0: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        tmp_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda x, lb: as_acos_refine(
                                                xp, device, x, lb
                                            ),
                                            tmp_0,
                                            ...,
                                            x=x,
                                            lb=lb,
                                        )
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda tmp_0: tmp_0,
                                                out,
                                                ...,
                                                tmp_0=tmp_0,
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

                                cond_0_1_2_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda cond_0_1_2_0, r_return: (
                                        (cond_0_1_2_0) & (~(r_return))
                                    ),
                                    cond_0_1_2_0,
                                    ...,
                                    cond_0_1_2_0=cond_0_1_2_0,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_2_0, lambda lb: lb, out, ..., lb=lb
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    t = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda x: (x) * (x), t, ..., x=x
                    )
                    jd = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda t: xp.round(
                            (t) * (xp.full((), 128, dtype=xp.float64, device=device))
                        ),
                        jd,
                        ...,
                        t=t,
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda x, jd: utils.mul_add_float64(
                            xp,
                            x,
                            x,
                            (xp.full((), -0.0078125, dtype=xp.float64, device=device))
                            * (jd),
                        ),
                        t,
                        ...,
                        x=x,
                        jd=jd,
                    )
                    z = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda x: -(x), z, ..., x=x
                    )
                    zl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full((), 0, dtype=xp.float64, device=device),
                        zl,
                        ...,
                    )
                    eps = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda z, t: (
                            ((z) * (t))
                            * (
                                xp.full(
                                    (),
                                    0.00000000000000033393426912553537,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        ),
                        eps,
                        ...,
                        z=z,
                        t=t,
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

        j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j = utils._apply_where_with_out(
            xp, cond, lambda jd: xp.astype(jd, xp.int64), j, ..., jd=jd
        )
        c_0: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
        c_0 = utils._index_flat(xp, cc, xp.astype(j, xp.uint64))
        t2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t2 = utils._apply_where_with_out(xp, cond, lambda t: (t) * (t), t2, ..., t=t)
        d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d = utils._apply_where_with_out(
            xp,
            cond,
            lambda t, c_0, t2: (
                (t)
                * (
                    (
                        (utils._index_flat(xp, c_0, 2))
                        + ((t) * (utils._index_flat(xp, c_0, 3)))
                    )
                    + (
                        (t2)
                        * (
                            (
                                (utils._index_flat(xp, c_0, 4))
                                + ((t) * (utils._index_flat(xp, c_0, 5)))
                            )
                            + (
                                (t2)
                                * (
                                    (utils._index_flat(xp, c_0, 6))
                                    + ((t) * (utils._index_flat(xp, c_0, 7)))
                                )
                            )
                        )
                    )
                )
            ),
            d,
            ...,
            t=t,
            c_0=c_0,
            t2=t2,
        )
        fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fh = utils._apply_where_with_out(
            xp, cond, lambda c_0: utils._index_flat(xp, c_0, 0), fh, ..., c_0=c_0
        )
        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp,
            cond,
            lambda c_0, d: (utils._index_flat(xp, c_0, 1)) + (d),
            fl,
            ...,
            c_0=c_0,
            d=d,
        )
        if True:  # scope
            tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_fl = [fl]
                tmp_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda z, zl, fh, fl, l_fl: muldd(xp, device, z, zl, fh, fl, l_fl),
                    tmp_0_1,
                    ...,
                    z=z,
                    zl=zl,
                    fh=fh,
                    fl=fl,
                    l_fl=l_fl,
                )
                fl = utils._apply_where_with_out(
                    xp, cond, lambda l_fl: l_fl[0], fl, ..., l_fl=l_fl
                )

            fh = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1: tmp_0_1, fh, ..., tmp_0_1=tmp_0_1
            )

        if True:  # scope
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_fl = [fl]
                tmp_0_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda f0h, f0l, fh, fl, e_fl: fastsum(
                        xp, device, f0h, f0l, fh, fl, e_fl
                    ),
                    tmp_0_0,
                    ...,
                    f0h=f0h,
                    f0l=f0l,
                    fh=fh,
                    fl=fl,
                    e_fl=e_fl,
                )
                fl = utils._apply_where_with_out(
                    xp, cond, lambda e_fl: e_fl[0], fl, ..., e_fl=e_fl
                )

            fh = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0: tmp_0_0, fh, ..., tmp_0_0=tmp_0_0
            )

        lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        lb_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda fh, fl, eps: (fh) + ((fl) - (eps)),
            lb_0,
            ...,
            fh=fh,
            fl=fl,
            eps=eps,
        )
        ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ub_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda fh, fl, eps: (fh) + ((fl) + (eps)),
            ub_0,
            ...,
            fh=fh,
            fl=fl,
            eps=eps,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb_0, ub_0: utils._cast_bool(xp, (lb_0) != (ub_0)),
                cond_0_0,
                ...,
                lb_0=lb_0,
                ub_0=ub_0,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    tmp_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x, lb_0: as_acos_refine(xp, device, x, lb_0),
                        tmp_0_1_2,
                        ...,
                        x=x,
                        lb_0=lb_0,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda tmp_0_1_2: tmp_0_1_2,
                            out,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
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
                xp, cond, lambda lb_0: lb_0, out, ..., lb_0=lb_0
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
