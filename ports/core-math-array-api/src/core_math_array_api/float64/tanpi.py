# Correctly-rounded tangent function for binary64 half-revolution arguments
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanpi/tanpi.c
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


def fasttwosub[Shape: tuple[int, ...], Device: utils.Device](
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
    s = (x) - (y)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (x) - (s)
    e[0] = (z) - (y)
    if True:  # scope
        out = s
        return out

    return out


def muldd_acc[Shape: tuple[int, ...], Device: utils.Device](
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
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = fasttwosum(xp, device, ahhh, ahhl, l)
        if True:  # scope
            out = tmp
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
    ahlh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhl = utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + (ahlh)
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    if True:  # scope
        out = ch
        return out

    return out


def fastsumddd[Shape: tuple[int, ...], Device: utils.Device](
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
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_tl = [tl]
            tmp = fasttwosum(xp, device, xh, ch, e_tl)
            tl = e_tl[0]

        th = tmp

    l[0] = (xl) + (tl)
    if True:  # scope
        out = th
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
    ch = (
        utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0)
    ) + (l[0])
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = (
        (
            (
                utils._index_flat(
                    xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                )
            )
            - (ch)
        )
        + (l[0])
    ) + (utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1))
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
                    tmp_0 = muldd_acc(xp, device, xh, xl, ch, cl, l_cl)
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


def as_tanpi_database[Shape: tuple[int, ...], Device: utils.Device](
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
        tuple[typing.Literal[49], typing.Literal[3]], Device, utils.float64
    ]
    db = xp.stack(
        [
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000047300152614670414,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000014859781196792462,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000006162975822039155,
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
                        0.00000000000000007053019709321352,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000002215771490442798,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000006162975822039155,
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
                        0.00000000000000009292017791417242,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000029191734830542063,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000001232595164407831,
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
                        0.00000000000000009460030522934083,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000029719562393584925,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000001232595164407831,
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
                        0.0000000000000003044756190499533,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000009565383680045377,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000004930380657631324,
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
                        0.000000000000005154596998034989,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000016193644061242723,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000007888609052210118,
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
                        0.000000000000006324804587121192,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000019869959626290963,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000007888609052210118,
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
                        0.000000000000053227224240105025,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000001672182566436905,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000006310887241768095,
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
                        0.00000000000006598483836318183,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000207297483450082,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000006310887241768095,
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
                        0.00000000000007230876666481243,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000022716469014431327,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000006310887241768095,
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
                        0.0000000000002152311206172029,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000006761685073549034,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000002524354896707238,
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
                        0.0000000000003683189778661054,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000011571081950418585,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000005048709793414476,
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
                        0.0000000000005063144104335874,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000015906336322248056,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000005048709793414476,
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
                        0.000000000003720782895071451,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000011689184208759033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000040389678347315804,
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
                        0.000000000026600735696506734,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000008356867584422933,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000032311742677852644,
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
                        0.00000000009416418299130756,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000029582550551677683,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000012924697071141057,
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
                        0.00000000028415272826066846,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000008926921236012129, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000025849394142282115,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000012298183289334222, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000003863588227427315, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000020679515313825692,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000019638891552115813, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006169739742478152, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000026469779601696886,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000022980997412817642, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007219693264428649, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000026469779601696886,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000032361236028460906, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000010166582136813314, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000005293955920339377,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000007924172683468177, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002489452268821197, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000010587911840678754,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000005652446997294825, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00001775768596337365, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000008470329472543003,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000024971583686115285, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007845054401774347, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000033881317890172014,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00005889727046057379, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00018503123430704056, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000006776263578034403,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00005891887614015306, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001850991105536073, dtype=xp.float64, device=device),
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
                    xp.full(
                        (), 0.00013550697375431335, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00042570773897332296, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000013552527156068805,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00017833292991614478, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0005602494811346317, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000002710505431213761,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00040192521437566866, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0012626859718398071, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000005421010862427522,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0008034084128252969, dtype=xp.float64, device=device),
                    xp.full((), 0.002523987327240911, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000010842021724855044,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0009068602941416568, dtype=xp.float64, device=device),
                    xp.full((), 0.0028489933460715097, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000010842021724855044,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0013333836111766196, dtype=xp.float64, device=device),
                    xp.full((), 0.0041889726590195195, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002168404344971009,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010396726272931965, dtype=xp.float64, device=device),
                    xp.full((), 0.03267389881171746, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001734723475976807,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0118869508517391, dtype=xp.float64, device=device),
                    xp.full((), 0.03736132676057837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001734723475976807,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01690579768975447, dtype=xp.float64, device=device),
                    xp.full((), 0.05316112472139383, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001734723475976807,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03718418268553021, dtype=xp.float64, device=device),
                    xp.full((), 0.11735184921280624, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003469446951953614,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.05412630294955446, dtype=xp.float64, device=device),
                    xp.full((), 0.17170087922733931, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006938893903907228,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.06987851294171177, dtype=xp.float64, device=device),
                    xp.full((), 0.2231257847757009, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006938893903907228,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09966711869753327, dtype=xp.float64, device=device),
                    xp.full((), 0.3237639054241983, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013877787807814457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10234483371468589, dtype=xp.float64, device=device),
                    xp.full((), 0.3330836001897263, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013877787807814457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1023476186079835, dtype=xp.float64, device=device),
                    xp.full((), 0.3330933198734586, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013877787807814457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10973245167988503, dtype=xp.float64, device=device),
                    xp.full((), 0.35907296645266135, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013877787807814457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.22378711739814902, dtype=xp.float64, device=device),
                    xp.full((), 0.8475121486047265, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000027755575615628914,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.23400189847406203, dtype=xp.float64, device=device),
                    xp.full((), 0.9042144342912691, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000027755575615628914,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.24478471169419852, dtype=xp.float64, device=device),
                    xp.full((), 0.9677567749487057, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000027755575615628914,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3863368970269599, dtype=xp.float64, device=device),
                    xp.full((), 2.680416060023711, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251565,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4280124558427595, dtype=xp.float64, device=device),
                    xp.full((), 4.34609210855004, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000002220446049250313,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4664196791119597, dtype=xp.float64, device=device),
                    xp.full((), 9.443868939328663, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000004440892098500626,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.48292704243799284, dtype=xp.float64, device=device),
                    xp.full((), 18.62621535668404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000008881784197001252,
                        dtype=xp.float64,
                        device=device,
                    ),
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
    aix: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    aix = (utils._view_float64_as_uint64(xp, ix)) & (
        xp.full((), 9223372036854775807, dtype=xp.uint64, device=device)
    )
    p: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    p = xp.full((), 0, dtype=xp.uint64, device=device)
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        ((aix) >> (xp.full((), 52, dtype=xp.uint64, device=device)))
        - (xp.full((), 1022, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (e) >= (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            t = utils._apply_where_with_out(
                xp,
                cond,
                lambda aix, e: utils._view_uint64_as_float64(
                    xp,
                    (aix)
                    & (
                        ~(
                            (
                                xp.full(
                                    (),
                                    18446744073709551615,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            )
                            >> (
                                xp.astype(
                                    (xp.full((), 12, dtype=xp.int32, device=device))
                                    + (e),
                                    xp.uint64,
                                )
                            )
                        )
                    ),
                ),
                t,
                ...,
                aix=aix,
                e=e,
            )
            ax = utils._apply_where_with_out(
                xp, cond, lambda ax, t: (ax) - (t), ax, ..., ax=ax, t=t
            )
            p = utils._apply_where_with_out(
                xp,
                cond,
                lambda aix, e: (
                    (
                        (
                            (aix)
                            | (
                                xp.full(
                                    (), 4503599627370496, dtype=xp.uint64, device=device
                                )
                            )
                        )
                        >> (
                            xp.astype(
                                (xp.full((), 52, dtype=xp.int32, device=device)) - (e),
                                xp.uint64,
                            )
                        )
                    )
                    & (xp.full((), 1, dtype=xp.uint64, device=device))
                ),
                p,
                ...,
                aix=aix,
                e=e,
            )
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda p: utils._cast_bool(
                        xp, (p) != (xp.full((), 0, dtype=xp.uint64, device=device))
                    ),
                    cond_0,
                    ...,
                    p=p,
                )
                if xp.any(cond_0):
                    ax = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ax: (
                            (xp.full((), 0.5, dtype=xp.float64, device=device)) - (ax)
                        ),
                        ax,
                        ...,
                        ax=ax,
                    )

    sgn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sgn = xp.full((), 1, dtype=xp.float64, device=device)
    if True:  # scope
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp,
            (
                (p)
                ^ (
                    (utils._view_float64_as_uint64(xp, ix))
                    >> (xp.full((), 63, dtype=xp.uint64, device=device))
                )
            )
            != (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1):
            sgn = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), -1, dtype=xp.float64, device=device),
                sgn,
                ...,
            )

    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 48, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._cast_bool(xp, (a) > (b))
                if xp.any(cond_0_1_2):
                    if True:  # scope
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_break,
                            ...,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2,
                            ...,
                        )

            if True:  # scope
                cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = utils._cast_bool(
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
                    cond_0_0 = cond_0_1_2_3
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
                    cond_0_0_1 = ~(cond_0_1_2_3)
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
                                cond_0_1_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda cond_0_0_0: cond_0_0_0,
                                    cond_0_1_0,
                                    ...,
                                    cond_0_0_0=cond_0_0_0,
                                )
                                if xp.any(cond_0_1_0):
                                    f = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda sgn, db, m: (
                                            (
                                                (sgn)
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
                                                (sgn)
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
                                        sgn=sgn,
                                        db=db,
                                        m=m,
                                    )
                                    if True:  # scope
                                        r_break = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_break,
                                            ...,
                                        )
                                        if xp.all(r_break):
                                            break

                                        cond_0_1_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_0,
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
                                cond_0_1_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda cond_0_0_0: ~(cond_0_0_0),
                                    cond_0_1_0_1,
                                    ...,
                                    cond_0_0_0=cond_0_0_0,
                                )
                                if xp.any(cond_0_1_0_1):
                                    b = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1,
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


def divdd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    nh: utils.ShapedArray[Shape, Device, utils.float64],
    nl: utils.ShapedArray[Shape, Device, utils.float64],
    mh: utils.ShapedArray[Shape, Device, utils.float64],
    ml: utils.ShapedArray[Shape, Device, utils.float64],
    tl: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    nh = xp.asarray(nh, copy=True)
    nl = xp.asarray(nl, copy=True)
    mh = xp.asarray(mh, copy=True)
    ml = xp.asarray(ml, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    imh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    imh = (xp.full((), 1, dtype=xp.float64, device=device)) / (mh)
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th = (nh) * (imh)
    tl[0] = (utils.mul_add_float64(xp, nh, imh, -(th))) + (
        (
            (nl)
            + (
                (nh)
                * (
                    (
                        utils.mul_add_float64(
                            xp,
                            -(mh),
                            imh,
                            xp.full((), 1, dtype=xp.float64, device=device),
                        )
                    )
                    - ((ml) * (imh))
                )
            )
        )
        * (imh)
    )
    if True:  # scope
        out = th
        return out

    return out


def tanpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded tangent function for binary64 half-revolution arguments"""
    xp = utils.array_namespace(x)
    device = x.device
    out = tanpi_impl(xp, device, x)
    return out


def tanpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    T: utils.ShapedArray[
        tuple[typing.Literal[32], typing.Literal[2]], Device, utils.float64
    ]
    T = xp.stack(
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
                        0.00000000000000000009097765655528944,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.049126849769467254, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000053100671162822435,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.09849140335716425, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000004079064681800001,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.14833598753834742, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000008391794477636538,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.198912367379658, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000009389934381474096,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.25048696019130545, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012766990847826405,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.3033466836073424, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000010216199149473033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.3578057213145241, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000014349369327986523,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.41421356237309503, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001741884799204787,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.4729647758913199, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000052626469389262167,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5345111359507917, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000029566641441253576,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5993769336819238, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000041042270233610004,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6681786379192989, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004623665809492506,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7416505462720354, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000022923147594675738,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8206787908286604, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000021564367263640407,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9063471690191471, dtype=xp.float64, device=device),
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
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008769565272746272,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1033299757334756, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000021244788699148428,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2185035255879764, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000039251662671937787,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3483439134867201, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006974100888958305,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.496605762665489, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000023797277757262252,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.668399205583507, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002945807107795785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8708684117893895, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008259485526521204,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 2.1143223575486405, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000012537167179050217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 2.414213562373095, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000023237772982434003,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 2.7948127724904768, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000953295779936916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 3.2965582089383205, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004271622592512587,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 3.9922237837700845, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000295379181037367,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 5.027339492125848, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000018658009130558321,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 6.7414524054149885, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000005362306887894472,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 10.15317038760886, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000023792881581892444,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 20.355467624987188, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    c: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
    c = xp.stack(
        [
            xp.full(
                (),
                0.000000000000000000000000000000000000000000000000000000000000006281006949579927,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001779055995675284,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005099053215602634,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000014640479742404237,
                dtype=xp.float64,
                device=device,
            ),
        ],
        axis=0,
    )
    ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ph = xp.full(
        (), 0.0000000000000000000026610324844426207, dtype=xp.float64, device=device
    )
    pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    pl = xp.full(
        (),
        0.00000000000000000000000000000000000010373161876273278,
        dtype=xp.float64,
        device=device,
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ax = (utils._view_float64_as_uint64(xp, ix)) & (
        xp.full((), 9223372036854775807, dtype=xp.uint64, device=device)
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
                    >= (
                        xp.full((), 4553139223271571456, dtype=xp.uint64, device=device)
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
                                        4814348001659060224,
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
                                        >= (
                                            xp.full(
                                                (),
                                                9218868437227405312,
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
                                        cond_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda ax: utils._cast_bool(
                                                xp,
                                                (ax)
                                                > (
                                                    xp.full(
                                                        (),
                                                        9218868437227405312,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2_3_4,
                                            ...,
                                            ax=ax,
                                        )
                                        if xp.any(cond_0_1_2_3_4):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4,
                                                    lambda x: (x) + (x),
                                                    out,
                                                    ...,
                                                    x=x,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                True,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            r_return,
                                                            ...,
                                                        )
                                                    )
                                                    if xp.all(r_return):
                                                        return out

                                                    cond_0_1_2_3_4 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda cond_0_1_2_3, r_return: (
                                                (cond_0_1_2_3) & (~(r_return))
                                            ),
                                            cond_0_1_2_3,
                                            ...,
                                            cond_0_1_2_3=cond_0_1_2_3,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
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

                            e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                                (), dtype=xp.int32, device=device
                            )
                            e = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ax: xp.astype(
                                    (ax)
                                    >> (
                                        xp.full((), 52, dtype=xp.uint64, device=device)
                                    ),
                                    xp.int32,
                                ),
                                e,
                                ...,
                                ax=ax,
                            )
                            s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                                (), dtype=xp.int32, device=device
                            )
                            s = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda e: (
                                    (e)
                                    - (xp.full((), 1069, dtype=xp.int32, device=device))
                                ),
                                s,
                                ...,
                                e=e,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda s: utils._cast_bool(
                                        xp,
                                        (s)
                                        > (
                                            xp.full(
                                                (), 6, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0,
                                    ...,
                                    s=s,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda x: xp.copysign(
                                                xp.full(
                                                    (),
                                                    0,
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

                            m: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                                (), dtype=xp.int64, device=device
                            )
                            m = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ax: xp.astype(ax, xp.int64),
                                m,
                                ...,
                                ax=ax,
                            )
                            sgn: utils.ShapedArray[Shape, Device, utils.int64] = (
                                xp.zeros((), dtype=xp.int64, device=device)
                            )
                            sgn = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ix: (
                                    (
                                        xp.astype(
                                            utils._view_float64_as_uint64(xp, ix),
                                            xp.int64,
                                        )
                                    )
                                    >> (xp.full((), 63, dtype=xp.int64, device=device))
                                ),
                                sgn,
                                ...,
                                ix=ix,
                            )
                            iq: utils.ShapedArray[Shape, Device, utils.uint64] = (
                                xp.zeros((), dtype=xp.uint64, device=device)
                            )
                            iq = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda m, sgn, s: (
                                    (
                                        (xp.astype(((m) ^ (sgn)) - (sgn), xp.uint64))
                                        << (xp.astype(s, xp.uint64))
                                    )
                                    & (xp.full((), 127, dtype=xp.uint64, device=device))
                                ),
                                iq,
                                ...,
                                m=m,
                                sgn=sgn,
                                s=s,
                            )
                            if True:  # scope
                                cond_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda iq: utils._cast_bool(
                                        xp,
                                        (
                                            (iq)
                                            & (
                                                xp.full(
                                                    (),
                                                    31,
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
                                    cond_0_0,
                                    ...,
                                    iq=iq,
                                )
                                if True:  # scope
                                    cond_0_1_2_3_0_1: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda cond_0_0: cond_0_0,
                                        cond_0_1_2_3_0_1,
                                        ...,
                                        cond_0_0=cond_0_0,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1):
                                        jq: utils.ShapedArray[
                                            Shape, Device, utils.int64
                                        ] = xp.zeros((), dtype=xp.int64, device=device)
                                        jq = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda iq: xp.astype(
                                                (iq)
                                                >> (
                                                    xp.full(
                                                        (),
                                                        5,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                                xp.int64,
                                            ),
                                            jq,
                                            ...,
                                            iq=iq,
                                        )
                                        if True:  # scope
                                            cond_0_1_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda jq: utils._cast_bool(
                                                    xp,
                                                    (
                                                        (jq)
                                                        & (
                                                            xp.full(
                                                                (),
                                                                1,
                                                                dtype=xp.int64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    != (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_0,
                                                ...,
                                                jq=jq,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda cond_0_1_0: cond_0_1_0,
                                                        cond_0_1_2_3_4_0,
                                                        ...,
                                                        cond_0_1_0=cond_0_1_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0):
                                                    if True:  # scope
                                                        cond_0_1_2_0: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_0 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda jq: utils._cast_bool(
                                                                xp,
                                                                (
                                                                    (jq)
                                                                    & (
                                                                        xp.full(
                                                                            (),
                                                                            2,
                                                                            dtype=xp.int64,
                                                                            device=device,
                                                                        )
                                                                    )
                                                                )
                                                                != (
                                                                    xp.full(
                                                                        (),
                                                                        0,
                                                                        dtype=xp.int64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            cond_0_1_2_0,
                                                            ...,
                                                            jq=jq,
                                                        )
                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda cond_0_1_2_0: (
                                                                    cond_0_1_2_0
                                                                ),
                                                                cond_0_1_2_3_4_5,
                                                                ...,
                                                                cond_0_1_2_0=cond_0_1_2_0,
                                                            )
                                                            if xp.any(cond_0_1_2_3_4_5):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            float(
                                                                                "-inf"
                                                                            ),
                                                                            dtype=xp.float64,
                                                                            device=device,
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    True,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            r_return,
                                                                            ...,
                                                                        )
                                                                        if xp.all(
                                                                            r_return
                                                                        ):
                                                                            return out

                                                                        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5,
                                                                            ...,
                                                                        )

                                                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda cond_0_1_2_3_4_0, r_return: (
                                                                    (cond_0_1_2_3_4_0)
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0,
                                                                ...,
                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                r_return=r_return,
                                                            )

                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5_0: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda cond_0_1_2_0: (
                                                                    ~(cond_0_1_2_0)
                                                                ),
                                                                cond_0_1_2_3_4_5_0,
                                                                ...,
                                                                cond_0_1_2_0=cond_0_1_2_0,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0
                                                            ):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            float(
                                                                                "inf"
                                                                            ),
                                                                            dtype=xp.float64,
                                                                            device=device,
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    True,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            r_return,
                                                                            ...,
                                                                        )
                                                                        if xp.all(
                                                                            r_return
                                                                        ):
                                                                            return out

                                                                        cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_0,
                                                                            ...,
                                                                        )

                                                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda cond_0_1_2_3_4_0, r_return: (
                                                                    (cond_0_1_2_3_4_0)
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0,
                                                                ...,
                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                r_return=r_return,
                                                            )

                                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_1_2_3_0_1, r_return: (
                                                        (cond_0_1_2_3_0_1)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                    cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                    r_return=r_return,
                                                )

                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda cond_0_1_0: (
                                                            ~(cond_0_1_0)
                                                        ),
                                                        cond_0_1_2_3_4_0_1,
                                                        ...,
                                                        cond_0_1_0=cond_0_1_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0_1):
                                                    if True:  # scope
                                                        cond_0_1_2_0_0: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_0_0 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1,
                                                            lambda jq, sgn: (
                                                                utils._cast_bool(
                                                                    xp,
                                                                    (
                                                                        ((jq) ^ (sgn))
                                                                        & (
                                                                            xp.full(
                                                                                (),
                                                                                2,
                                                                                dtype=xp.int64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                    )
                                                                    != (
                                                                        xp.full(
                                                                            (),
                                                                            0,
                                                                            dtype=xp.int64,
                                                                            device=device,
                                                                        )
                                                                    ),
                                                                )
                                                            ),
                                                            cond_0_1_2_0_0,
                                                            ...,
                                                            jq=jq,
                                                            sgn=sgn,
                                                        )
                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5_0_1: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1,
                                                                lambda cond_0_1_2_0_0: (
                                                                    cond_0_1_2_0_0
                                                                ),
                                                                cond_0_1_2_3_4_5_0_1,
                                                                ...,
                                                                cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0_1
                                                            ):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            -0,
                                                                            dtype=xp.float64,
                                                                            device=device,
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    True,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            r_return,
                                                                            ...,
                                                                        )
                                                                        if xp.all(
                                                                            r_return
                                                                        ):
                                                                            return out

                                                                        cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_0_1,
                                                                            ...,
                                                                        )

                                                            cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1,
                                                                lambda cond_0_1_2_3_4_0_1, r_return: (
                                                                    (cond_0_1_2_3_4_0_1)
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0_1,
                                                                ...,
                                                                cond_0_1_2_3_4_0_1=cond_0_1_2_3_4_0_1,
                                                                r_return=r_return,
                                                            )

                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1,
                                                                lambda cond_0_1_2_0_0: (
                                                                    ~(cond_0_1_2_0_0)
                                                                ),
                                                                cond_0_1_2_3_4_5_0_1_2,
                                                                ...,
                                                                cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0_1_2
                                                            ):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1_2,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            0,
                                                                            dtype=xp.float64,
                                                                            device=device,
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    True,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            r_return,
                                                                            ...,
                                                                        )
                                                                        if xp.all(
                                                                            r_return
                                                                        ):
                                                                            return out

                                                                        cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            ...,
                                                                        )

                                                            cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1,
                                                                lambda cond_0_1_2_3_4_0_1, r_return: (
                                                                    (cond_0_1_2_3_4_0_1)
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0_1,
                                                                ...,
                                                                cond_0_1_2_3_4_0_1=cond_0_1_2_3_4_0_1,
                                                                r_return=r_return,
                                                            )

                                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_1_2_3_0_1, r_return: (
                                                        (cond_0_1_2_3_0_1)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                    cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                    r_return=r_return,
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
                                    cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda cond_0_0: ~(cond_0_0),
                                        cond_0_1_2_3_0_1_2,
                                        ...,
                                        cond_0_0=cond_0_0,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2):
                                        nl: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        nh: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        if True:  # scope
                                            cond_0_1_0_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_0_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda iq: utils._cast_bool(
                                                    xp,
                                                    (
                                                        (iq)
                                                        & (
                                                            xp.full(
                                                                (),
                                                                32,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    != (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_0_0,
                                                ...,
                                                iq=iq,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1_2: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1_2 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2,
                                                        lambda cond_0_1_0_0: (
                                                            cond_0_1_0_0
                                                        ),
                                                        cond_0_1_2_3_4_0_1_2,
                                                        ...,
                                                        cond_0_1_0_0=cond_0_1_0_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0_1_2):
                                                    nl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2,
                                                        lambda T, iq: (
                                                            -(
                                                                utils._index_flat(
                                                                    xp,
                                                                    utils._index_flat(
                                                                        xp,
                                                                        T,
                                                                        (
                                                                            xp.full(
                                                                                (),
                                                                                32,
                                                                                dtype=xp.uint64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                        - (
                                                                            (iq)
                                                                            & (
                                                                                xp.full(
                                                                                    (),
                                                                                    31,
                                                                                    dtype=xp.uint64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        ),
                                                                    ),
                                                                    0,
                                                                )
                                                            )
                                                        ),
                                                        nl,
                                                        ...,
                                                        T=T,
                                                        iq=iq,
                                                    )
                                                    nh = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2,
                                                        lambda T, iq: (
                                                            -(
                                                                utils._index_flat(
                                                                    xp,
                                                                    utils._index_flat(
                                                                        xp,
                                                                        T,
                                                                        (
                                                                            xp.full(
                                                                                (),
                                                                                32,
                                                                                dtype=xp.uint64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                        - (
                                                                            (iq)
                                                                            & (
                                                                                xp.full(
                                                                                    (),
                                                                                    31,
                                                                                    dtype=xp.uint64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        ),
                                                                    ),
                                                                    1,
                                                                )
                                                            )
                                                        ),
                                                        nh,
                                                        ...,
                                                        T=T,
                                                        iq=iq,
                                                    )

                                                cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2,
                                                    lambda cond_0_1_2_3_0_1_2, r_return: (
                                                        (cond_0_1_2_3_0_1_2)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1_2,
                                                    ...,
                                                    cond_0_1_2_3_0_1_2=cond_0_1_2_3_0_1_2,
                                                    r_return=r_return,
                                                )

                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1_2_3: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1_2_3 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2,
                                                        lambda cond_0_1_0_0: (
                                                            ~(cond_0_1_0_0)
                                                        ),
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        ...,
                                                        cond_0_1_0_0=cond_0_1_0_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0_1_2_3):
                                                    nl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        lambda T, iq: utils._index_flat(
                                                            xp,
                                                            utils._index_flat(
                                                                xp,
                                                                T,
                                                                (iq)
                                                                & (
                                                                    xp.full(
                                                                        (),
                                                                        31,
                                                                        dtype=xp.uint64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            0,
                                                        ),
                                                        nl,
                                                        ...,
                                                        T=T,
                                                        iq=iq,
                                                    )
                                                    nh = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        lambda T, iq: utils._index_flat(
                                                            xp,
                                                            utils._index_flat(
                                                                xp,
                                                                T,
                                                                (iq)
                                                                & (
                                                                    xp.full(
                                                                        (),
                                                                        31,
                                                                        dtype=xp.uint64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            1,
                                                        ),
                                                        nh,
                                                        ...,
                                                        T=T,
                                                        iq=iq,
                                                    )

                                                cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2,
                                                    lambda cond_0_1_2_3_0_1_2, r_return: (
                                                        (cond_0_1_2_3_0_1_2)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1_2,
                                                    ...,
                                                    cond_0_1_2_3_0_1_2=cond_0_1_2_3_0_1_2,
                                                    r_return=r_return,
                                                )

                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda nh, nl: (nh) + (nl),
                                                out,
                                                ...,
                                                nh=nh,
                                                nl=nl,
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

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                            cond_0_1,
                            ...,
                            cond_0_1=cond_0_1,
                            r_return=r_return,
                        )

                    e_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    e_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ax: xp.astype(
                            (ax) >> (xp.full((), 52, dtype=xp.uint64, device=device)),
                            xp.int32,
                        ),
                        e_0,
                        ...,
                        ax=ax,
                    )
                    s_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    s_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda e_0: (
                            (xp.full((), 1068, dtype=xp.int32, device=device)) - (e_0)
                        ),
                        s_0,
                        ...,
                        e_0=e_0,
                    )
                    s1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    s1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda e_0: (
                            (e_0) - (xp.full((), 1011, dtype=xp.int32, device=device))
                        ),
                        s1,
                        ...,
                        e_0=e_0,
                    )
                    m_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    m_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ax: xp.astype(
                            (
                                (ax)
                                & (
                                    xp.full(
                                        (),
                                        4503599627370495,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                )
                            )
                            | (
                                xp.full(
                                    (), 4503599627370496, dtype=xp.uint64, device=device
                                )
                            ),
                            xp.int64,
                        ),
                        m_0,
                        ...,
                        ax=ax,
                    )
                    ms: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    ms = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda m_0, s1: (
                            (
                                xp.astype(
                                    (xp.astype(m_0, xp.uint64))
                                    << (xp.astype(s1, xp.uint64)),
                                    xp.int64,
                                )
                            )
                            >> (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        ms,
                        ...,
                        m_0=m_0,
                        s1=s1,
                    )
                    sgn_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    sgn_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ix: (
                            (xp.astype(utils._view_float64_as_uint64(xp, ix), xp.int64))
                            >> (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        sgn_0,
                        ...,
                        ix=ix,
                    )
                    iq_0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    iq_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda m_0, ms, s_0: xp.astype(
                            (((m_0) ^ (ms)) >> (xp.astype(s_0, xp.int64)))
                            & (xp.full((), 63, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                        iq_0,
                        ...,
                        m_0=m_0,
                        ms=ms,
                        s_0=s_0,
                    )
                    iq_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda iq_0: (
                            ((iq_0) + (xp.full((), 1, dtype=xp.uint64, device=device)))
                            >> (xp.full((), 1, dtype=xp.uint64, device=device))
                        ),
                        iq_0,
                        ...,
                        iq_0=iq_0,
                    )
                    ms = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ms, sgn_0: (ms) ^ (sgn_0),
                        ms,
                        ...,
                        ms=ms,
                        sgn_0=sgn_0,
                    )
                    sm: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    sm = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda m_0, sgn_0: ((m_0) ^ (sgn_0)) - (sgn_0),
                        sm,
                        ...,
                        m_0=m_0,
                        sgn_0=sgn_0,
                    )
                    k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    k = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda sm, e_0: xp.astype(
                            (xp.astype(sm, xp.uint64))
                            << (
                                xp.astype(
                                    (e_0)
                                    - (
                                        xp.full((), 1005, dtype=xp.int32, device=device)
                                    ),
                                    xp.uint64,
                                )
                            ),
                            xp.int64,
                        ),
                        k,
                        ...,
                        sm=sm,
                        e_0=e_0,
                    )
                    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z = utils._apply_where_with_out(
                        xp, cond_0_1, lambda k: xp.astype(k, xp.float64), z, ..., k=k
                    )
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda k: utils._cast_bool(
                                xp,
                                (
                                    (xp.astype(k, xp.uint64))
                                    << (xp.full((), 1, dtype=xp.uint64, device=device))
                                )
                                == (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            k=k,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda k: utils._cast_bool(
                                        xp,
                                        (k)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.int64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0_1_2_3,
                                    ...,
                                    k=k,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2_3):
                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1_2_3_4 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3,
                                                lambda iq_0: utils._cast_bool(
                                                    xp,
                                                    (
                                                        (iq_0)
                                                        & (
                                                            xp.full(
                                                                (),
                                                                31,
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
                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                ...,
                                                iq_0=iq_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4):
                                            jq_0: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            jq_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                lambda sm, s_0: (
                                                    (sm)
                                                    >> (
                                                        xp.astype(
                                                            (s_0)
                                                            + (
                                                                xp.full(
                                                                    (),
                                                                    6,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.int64,
                                                        )
                                                    )
                                                ),
                                                jq_0,
                                                ...,
                                                sm=sm,
                                                s_0=s_0,
                                            )
                                            if True:  # scope
                                                cond_0_0_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_0_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1_2_3_4,
                                                    lambda jq_0: utils._cast_bool(
                                                        xp,
                                                        (
                                                            (jq_0)
                                                            & (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.int64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                        != (
                                                            xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.int64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_0_0,
                                                    ...,
                                                    jq_0=jq_0,
                                                )
                                                if True:  # scope
                                                    cond_0_1_2_3_4_5_0_1_2_3: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4_5_0_1_2_3 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4,
                                                            lambda cond_0_0_0: (
                                                                cond_0_0_0
                                                            ),
                                                            cond_0_1_2_3_4_5_0_1_2_3,
                                                            ...,
                                                            cond_0_0_0=cond_0_0_0,
                                                        )
                                                    )
                                                    if xp.any(cond_0_1_2_3_4_5_0_1_2_3):
                                                        if True:  # scope
                                                            cond_0_1_0_0_1: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_0_0_1 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_5_0_1_2_3,
                                                                lambda jq_0: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            (jq_0)
                                                                            & (
                                                                                xp.full(
                                                                                    (),
                                                                                    2,
                                                                                    dtype=xp.int64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        )
                                                                        != (
                                                                            xp.full(
                                                                                (),
                                                                                0,
                                                                                dtype=xp.int64,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                ),
                                                                cond_0_1_0_0_1,
                                                                ...,
                                                                jq_0=jq_0,
                                                            )
                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                    lambda cond_0_1_0_0_1: (
                                                                        cond_0_1_0_0_1
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6,
                                                                    ...,
                                                                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    float(
                                                                                        "-inf"
                                                                                    ),
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        True,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                r_return,
                                                                                ...,
                                                                            )
                                                                            if xp.all(
                                                                                r_return
                                                                            ):
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2_3, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2_3
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2_3=cond_0_1_2_3_4_5_0_1_2_3,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                    lambda cond_0_1_0_0_1: (
                                                                        ~(
                                                                            cond_0_1_0_0_1
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0,
                                                                    ...,
                                                                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    float(
                                                                                        "inf"
                                                                                    ),
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        True,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                r_return,
                                                                                ...,
                                                                            )
                                                                            if xp.all(
                                                                                r_return
                                                                            ):
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2_3, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2_3
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2_3=cond_0_1_2_3_4_5_0_1_2_3,
                                                                    r_return=r_return,
                                                                )

                                                    cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4,
                                                        lambda cond_0_1_2_3_4_0_1_2_3_4, r_return: (
                                                            (cond_0_1_2_3_4_0_1_2_3_4)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_4_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_2_3_4_0_1_2_3_4=cond_0_1_2_3_4_0_1_2_3_4,
                                                        r_return=r_return,
                                                    )

                                                if True:  # scope
                                                    cond_0_1_2_3_4_5_0_1_2_3_4: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4_5_0_1_2_3_4 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4,
                                                            lambda cond_0_0_0: (
                                                                ~(cond_0_0_0)
                                                            ),
                                                            cond_0_1_2_3_4_5_0_1_2_3_4,
                                                            ...,
                                                            cond_0_0_0=cond_0_0_0,
                                                        )
                                                    )
                                                    if xp.any(
                                                        cond_0_1_2_3_4_5_0_1_2_3_4
                                                    ):
                                                        if True:  # scope
                                                            cond_0_1_0_0_1_2: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_0_0_1_2 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                lambda jq_0, sgn_0: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            (
                                                                                (jq_0)
                                                                                ^ (
                                                                                    sgn_0
                                                                                )
                                                                            )
                                                                            & (
                                                                                xp.full(
                                                                                    (),
                                                                                    2,
                                                                                    dtype=xp.int64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        )
                                                                        != (
                                                                            xp.full(
                                                                                (),
                                                                                0,
                                                                                dtype=xp.int64,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                ),
                                                                cond_0_1_0_0_1_2,
                                                                ...,
                                                                jq_0=jq_0,
                                                                sgn_0=sgn_0,
                                                            )
                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    lambda cond_0_1_0_0_1_2: (
                                                                        cond_0_1_0_0_1_2
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1,
                                                                    ...,
                                                                    cond_0_1_0_0_1_2=cond_0_1_0_0_1_2,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    -0,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        True,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                r_return,
                                                                                ...,
                                                                            )
                                                                            if xp.all(
                                                                                r_return
                                                                            ):
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2_3_4, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2_3_4
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4=cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    lambda cond_0_1_0_0_1_2: (
                                                                        ~(
                                                                            cond_0_1_0_0_1_2
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2,
                                                                    ...,
                                                                    cond_0_1_0_0_1_2=cond_0_1_0_0_1_2,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    0,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        True,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                r_return,
                                                                                ...,
                                                                            )
                                                                            if xp.all(
                                                                                r_return
                                                                            ):
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2_3_4, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2_3_4
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4=cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    r_return=r_return,
                                                                )

                                                    cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4,
                                                        lambda cond_0_1_2_3_4_0_1_2_3_4, r_return: (
                                                            (cond_0_1_2_3_4_0_1_2_3_4)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_4_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_2_3_4_0_1_2_3_4=cond_0_1_2_3_4_0_1_2_3_4,
                                                        r_return=r_return,
                                                    )

                                        cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                (cond_0_1_2_3_0_1_2_3) & (~(r_return))
                                            ),
                                            cond_0_1_2_3_0_1_2_3,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                            r_return=r_return,
                                        )

                                    kq: utils.ShapedArray[
                                        Shape, Device, utils.uint64
                                    ] = xp.zeros((), dtype=xp.uint64, device=device)
                                    kq = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_0_1_2_3,
                                        lambda m_0, s1: (
                                            (
                                                (xp.astype(m_0, xp.uint64))
                                                << (xp.astype(s1, xp.uint64))
                                            )
                                            >> (
                                                xp.full(
                                                    (),
                                                    58,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        ),
                                        kq,
                                        ...,
                                        m_0=m_0,
                                        s1=s1,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1_2_3_4_5: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1_2_3_4_5 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3,
                                                lambda kq: utils._cast_bool(
                                                    xp,
                                                    (kq)
                                                    == (
                                                        xp.full(
                                                            (),
                                                            16,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3_4_0_1_2_3_4_5,
                                                ...,
                                                kq=kq,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4_5):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1_2_3_4_5,
                                                    lambda x: xp.copysign(
                                                        xp.full(
                                                            (),
                                                            1,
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
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4_5,
                                                            lambda: xp.full(
                                                                (),
                                                                True,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            r_return,
                                                            ...,
                                                        )
                                                    )
                                                    if xp.all(r_return):
                                                        return out

                                                    cond_0_1_2_3_4_0_1_2_3_4_5 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4_5,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_0_1_2_3_4_5,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                (cond_0_1_2_3_0_1_2_3) & (~(r_return))
                                            ),
                                            cond_0_1_2_3_0_1_2_3,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1_2_3_4_5_6: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1_2_3_4_5_6 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3,
                                                lambda kq: utils._cast_bool(
                                                    xp,
                                                    (kq)
                                                    == (
                                                        xp.full(
                                                            (),
                                                            48,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3_4_0_1_2_3_4_5_6,
                                                ...,
                                                kq=kq,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4_5_6):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1_2_3_4_5_6,
                                                    lambda x: (
                                                        -(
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
                                                    ),
                                                    out,
                                                    ...,
                                                    x=x,
                                                )
                                                if True:  # scope
                                                    r_return = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6,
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

                                                    cond_0_1_2_3_4_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6,
                                                        ...,
                                                    )

                                        cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                (cond_0_1_2_3_0_1_2_3) & (~(r_return))
                                            ),
                                            cond_0_1_2_3_0_1_2_3,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                            r_return=r_return,
                                        )

                                cond_0_1_2_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda cond_0_1_2_0_1, r_return: (
                                        (cond_0_1_2_0_1) & (~(r_return))
                                    ),
                                    cond_0_1_2_0_1,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                    r_return=r_return,
                                )

                            z = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda x, z: (
                                    (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                    * (z)
                                ),
                                z,
                                ...,
                                x=x,
                                z=z,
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

                    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z2 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z: (z) * (z), z2, ..., z=z
                    )
                    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z4 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z2: (z2) * (z2), z4, ..., z2=z2
                    )
                    z3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z3 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z, z2: (z) * (z2), z3, ..., z=z, z2=z2
                    )
                    f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    f = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z3, c, z2, z4: (
                            (z3)
                            * (
                                (
                                    (utils._index_flat(xp, c, 0))
                                    + ((z2) * (utils._index_flat(xp, c, 1)))
                                )
                                + (
                                    (z4)
                                    * (
                                        (utils._index_flat(xp, c, 2))
                                        + ((z2) * (utils._index_flat(xp, c, 3)))
                                    )
                                )
                            )
                        ),
                        f,
                        ...,
                        z3=z3,
                        c=c,
                        z2=z2,
                        z4=z4,
                    )
                    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    eps = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z3, z: (
                            (
                                (z3)
                                * (
                                    xp.full(
                                        (),
                                        0.000000000000000000000000000000000000000000000000000000000000000000000000000008636168555094445,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            + (
                                xp.copysign(
                                    xp.full(
                                        (),
                                        0.00000000000000000000000000000004930380657631324,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    z,
                                )
                            )
                        ),
                        eps,
                        ...,
                        z3=z3,
                        z=z,
                    )
                    if True:  # scope
                        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        if True:  # scope
                            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_tl = [tl]
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda ph, pl, z, l_tl: mulddd(
                                    xp, device, ph, pl, z, l_tl
                                ),
                                tmp,
                                ...,
                                ph=ph,
                                pl=pl,
                                z=z,
                                l_tl=l_tl,
                            )
                            tl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda l_tl: l_tl[0], tl, ..., l_tl=l_tl
                            )

                        th = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp: tmp, th, ..., tmp=tmp
                        )

                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_tl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_tl_0 = [tl]
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda th, tl, f, l_tl_0: fastsumddd(
                                    xp, device, th, tl, f, l_tl_0
                                ),
                                tmp_0,
                                ...,
                                th=th,
                                tl=tl,
                                f=f,
                                l_tl_0=l_tl_0,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_tl_0: l_tl_0[0],
                                tl,
                                ...,
                                l_tl_0=l_tl_0,
                            )

                        th = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp_0: tmp_0, th, ..., tmp_0=tmp_0
                        )

                    if True:  # scope
                        cond_0_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda iq_0: utils._cast_bool(
                                xp,
                                (iq_0)
                                == (xp.full((), 32, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_0_0_1,
                            ...,
                            iq_0=iq_0,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0_0_1: cond_0_0_0_1,
                                cond_0_1_2_0_1_2,
                                ...,
                                cond_0_0_0_1=cond_0_0_0_1,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                ith: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                ith = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda th: (
                                        (
                                            xp.full(
                                                (), -1, dtype=xp.float64, device=device
                                            )
                                        )
                                        / (th)
                                    ),
                                    ith,
                                    ...,
                                    th=th,
                                )
                                tl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda ith, th, tl: (
                                        (
                                            (
                                                utils.mul_add_float64(
                                                    xp,
                                                    ith,
                                                    th,
                                                    xp.full(
                                                        (),
                                                        1,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                )
                                            )
                                            + ((tl) * (ith))
                                        )
                                        * (ith)
                                    ),
                                    tl,
                                    ...,
                                    ith=ith,
                                    th=th,
                                    tl=tl,
                                )
                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda ith: ith,
                                    th,
                                    ...,
                                    ith=ith,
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

                        if True:  # scope
                            cond_0_1_2_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0_0_1: ~(cond_0_0_0_1),
                                cond_0_1_2_0_1_2_3,
                                ...,
                                cond_0_0_0_1=cond_0_0_0_1,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3):
                                nl_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                nl_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda T, iq_0: utils._index_flat(
                                        xp, utils._index_flat(xp, T, iq_0), 0
                                    ),
                                    nl_0,
                                    ...,
                                    T=T,
                                    iq_0=iq_0,
                                )
                                nh_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                nh_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda T, iq_0: utils._index_flat(
                                        xp, utils._index_flat(xp, T, iq_0), 1
                                    ),
                                    nh_0,
                                    ...,
                                    T=T,
                                    iq_0=iq_0,
                                )
                                s2: utils.ShapedArray[
                                    tuple[typing.Literal[2]], Device, utils.float64
                                ]
                                s2 = xp.stack(
                                    [
                                        xp.full(
                                            (), -1, dtype=xp.float64, device=device
                                        ),
                                        xp.full((), 1, dtype=xp.float64, device=device),
                                    ],
                                    axis=0,
                                )
                                nh_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda nh_0, s2, ms: (
                                        (nh_0)
                                        * (
                                            utils._index_flat(
                                                xp,
                                                s2,
                                                xp.astype(
                                                    (ms)
                                                    + (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint64,
                                                ),
                                            )
                                        )
                                    ),
                                    nh_0,
                                    ...,
                                    nh_0=nh_0,
                                    s2=s2,
                                    ms=ms,
                                )
                                nl_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda nl_0, s2, ms: (
                                        (nl_0)
                                        * (
                                            utils._index_flat(
                                                xp,
                                                s2,
                                                xp.astype(
                                                    (ms)
                                                    + (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint64,
                                                ),
                                            )
                                        )
                                    ),
                                    nl_0,
                                    ...,
                                    nl_0=nl_0,
                                    s2=s2,
                                    ms=ms,
                                )
                                ml: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                mh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    tmp_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_ml: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_ml = [ml]
                                        tmp_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda th, tl, nh_0, nl_0, l_ml: muldd_acc(
                                                xp, device, th, tl, nh_0, nl_0, l_ml
                                            ),
                                            tmp_0_1,
                                            ...,
                                            th=th,
                                            tl=tl,
                                            nh_0=nh_0,
                                            nl_0=nl_0,
                                            l_ml=l_ml,
                                        )
                                        ml = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda l_ml: l_ml[0],
                                            ml,
                                            ...,
                                            l_ml=l_ml,
                                        )

                                    mh = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda tmp_0_1: tmp_0_1,
                                        mh,
                                        ...,
                                        tmp_0_1=tmp_0_1,
                                    )

                                dm: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                dn: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    tmp_0_1_0: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_dm: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_dm = [dm]
                                        tmp_0_1_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda mh, e_dm: fasttwosub(
                                                xp,
                                                device,
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                mh,
                                                e_dm,
                                            ),
                                            tmp_0_1_0,
                                            ...,
                                            mh=mh,
                                            e_dm=e_dm,
                                        )
                                        dm = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda e_dm: e_dm[0],
                                            dm,
                                            ...,
                                            e_dm=e_dm,
                                        )

                                    mh = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda tmp_0_1_0: tmp_0_1_0,
                                        mh,
                                        ...,
                                        tmp_0_1_0=tmp_0_1_0,
                                    )

                                ml = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda dm, ml: (dm) - (ml),
                                    ml,
                                    ...,
                                    dm=dm,
                                    ml=ml,
                                )
                                if True:  # scope
                                    tmp_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_dn: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_dn = [dn]
                                        tmp_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda nh_0, th, e_dn: fasttwosum(
                                                xp, device, nh_0, th, e_dn
                                            ),
                                            tmp_0_1_2,
                                            ...,
                                            nh_0=nh_0,
                                            th=th,
                                            e_dn=e_dn,
                                        )
                                        dn = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda e_dn: e_dn[0],
                                            dn,
                                            ...,
                                            e_dn=e_dn,
                                        )

                                    nh_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda tmp_0_1_2: tmp_0_1_2,
                                        nh_0,
                                        ...,
                                        tmp_0_1_2=tmp_0_1_2,
                                    )

                                nl_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda nl_0, dn, tl: (nl_0) + ((dn) + (tl)),
                                    nl_0,
                                    ...,
                                    nl_0=nl_0,
                                    dn=dn,
                                    tl=tl,
                                )
                                imh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                imh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda mh: (
                                        (
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            )
                                        )
                                        / (mh)
                                    ),
                                    imh,
                                    ...,
                                    mh=mh,
                                )
                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda nh_0, imh: (nh_0) * (imh),
                                    th,
                                    ...,
                                    nh_0=nh_0,
                                    imh=imh,
                                )
                                tl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda nh_0, imh, th, nl_0, mh, ml: (
                                        (utils.mul_add_float64(xp, nh_0, imh, -(th)))
                                        + (
                                            (
                                                (nl_0)
                                                + (
                                                    (nh_0)
                                                    * (
                                                        (
                                                            utils.mul_add_float64(
                                                                xp,
                                                                -(mh),
                                                                imh,
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                            )
                                                        )
                                                        - ((ml) * (imh))
                                                    )
                                                )
                                            )
                                            * (imh)
                                        )
                                    ),
                                    tl,
                                    ...,
                                    nh_0=nh_0,
                                    imh=imh,
                                    th=th,
                                    nl_0=nl_0,
                                    mh=mh,
                                    ml=ml,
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

                    eps = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda eps, th: (eps) + ((eps) * ((th) * (th))),
                        eps,
                        ...,
                        eps=eps,
                        th=th,
                    )
                    lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda th, tl, eps: (th) + ((tl) - (eps)),
                        lb,
                        ...,
                        th=th,
                        tl=tl,
                        eps=eps,
                    )
                    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda th, tl, eps: (th) + ((tl) + (eps)),
                        ub,
                        ...,
                        th=th,
                        tl=tl,
                        eps=eps,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                            cond_0_1_2_0_1_2_3_4,
                            ...,
                            lb=lb,
                            ub=ub,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda lb: lb,
                                    out,
                                    ...,
                                    lb=lb,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1_2_3_4,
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

                    z = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z: (
                            (z)
                            * (
                                xp.full(
                                    (),
                                    0.00000000000000000010842021724855044,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        ),
                        z,
                        ...,
                        z=z,
                    )
                    ch: utils.ShapedArray[
                        tuple[typing.Literal[5], typing.Literal[2]],
                        Device,
                        utils.float64,
                    ]
                    ch = xp.stack(
                        [
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.02454369260617026,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.0000000000000000009567553118338697,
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
                                        0.000004928314952897997,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.00000000000000000000021615622354208456,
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
                                        0.0000000011875126696551896,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.000000000000000000000000036931646863639206,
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
                                        0.00000000000028954607951315737,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.0000000000000000000000000000053513261844359426,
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
                                        0.00000000000000007068019738778885,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.0000000000000000000000000000000012048483746230456,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                        ],
                        axis=0,
                    )
                    cl: utils.ShapedArray[
                        tuple[typing.Literal[3]], Device, utils.float64
                    ]
                    cl = xp.stack(
                        [
                            xp.full(
                                (),
                                0.000000000000000000017255646049060546,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000000000000000000000004212795514202248,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000000000000000000010295197365311714,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ],
                        axis=0,
                    )
                    z2 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z: (z) * (z), z2, ..., z=z
                    )
                    dz2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dz2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z, z2: utils.mul_add_float64(xp, z, z, -(z2)),
                        dz2,
                        ...,
                        z=z,
                        z2=z2,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z2, cl: (
                            (z2)
                            * (
                                (utils._index_flat(xp, cl, 0))
                                + (
                                    (z2)
                                    * (
                                        (utils._index_flat(xp, cl, 1))
                                        + ((z2) * (utils._index_flat(xp, cl, 2)))
                                    )
                                )
                            )
                        ),
                        tl,
                        ...,
                        z2=z2,
                        cl=cl,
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
                                cond_0_1,
                                lambda z2, dz2, ch, l_tl_0_1: polydd(
                                    xp,
                                    device,
                                    z2,
                                    dz2,
                                    xp.full((), 5, dtype=xp.int32, device=device),
                                    ch,
                                    l_tl_0_1,
                                ),
                                tmp_0_1_2_3,
                                ...,
                                z2=z2,
                                dz2=dz2,
                                ch=ch,
                                l_tl_0_1=l_tl_0_1,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_tl_0_1: l_tl_0_1[0],
                                tl,
                                ...,
                                l_tl_0_1=l_tl_0_1,
                            )

                        th = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1_2_3: tmp_0_1_2_3,
                            th,
                            ...,
                            tmp_0_1_2_3=tmp_0_1_2_3,
                        )

                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_tl_0_1_2: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_tl_0_1_2 = [tl]
                            tmp_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda th, tl, z, l_tl_0_1_2: mulddd(
                                    xp, device, th, tl, z, l_tl_0_1_2
                                ),
                                tmp_0_0,
                                ...,
                                th=th,
                                tl=tl,
                                z=z,
                                l_tl_0_1_2=l_tl_0_1_2,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_tl_0_1_2: l_tl_0_1_2[0],
                                tl,
                                ...,
                                l_tl_0_1_2=l_tl_0_1_2,
                            )

                        th = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_0: tmp_0_0,
                            th,
                            ...,
                            tmp_0_0=tmp_0_0,
                        )

                    if True:  # scope
                        cond_0_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda iq_0: utils._cast_bool(
                                xp,
                                (iq_0)
                                == (xp.full((), 32, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_0_0_1_2,
                            ...,
                            iq_0=iq_0,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0_0_1_2: cond_0_0_0_1_2,
                                cond_0_1_2_0_1_2_3_4_5,
                                ...,
                                cond_0_0_0_1_2=cond_0_0_0_1_2,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5):
                                ith_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                ith_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda th: (
                                        (
                                            xp.full(
                                                (), -1, dtype=xp.float64, device=device
                                            )
                                        )
                                        / (th)
                                    ),
                                    ith_0,
                                    ...,
                                    th=th,
                                )
                                tl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda ith_0, th, tl: (
                                        (
                                            (
                                                utils.mul_add_float64(
                                                    xp,
                                                    ith_0,
                                                    th,
                                                    xp.full(
                                                        (),
                                                        1,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                )
                                            )
                                            + ((tl) * (ith_0))
                                        )
                                        * (ith_0)
                                    ),
                                    tl,
                                    ...,
                                    ith_0=ith_0,
                                    th=th,
                                    tl=tl,
                                )
                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda ith_0: ith_0,
                                    th,
                                    ...,
                                    ith_0=ith_0,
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

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0_0_1_2: ~(cond_0_0_0_1_2),
                                cond_0_1_2_0_1_2_3_4_5_6,
                                ...,
                                cond_0_0_0_1_2=cond_0_0_0_1_2,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                                nl_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                nl_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6,
                                    lambda T, iq_0: utils._index_flat(
                                        xp, utils._index_flat(xp, T, iq_0), 0
                                    ),
                                    nl_0_1,
                                    ...,
                                    T=T,
                                    iq_0=iq_0,
                                )
                                nh_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                nh_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6,
                                    lambda T, iq_0: utils._index_flat(
                                        xp, utils._index_flat(xp, T, iq_0), 1
                                    ),
                                    nh_0_1,
                                    ...,
                                    T=T,
                                    iq_0=iq_0,
                                )
                                s2_0: utils.ShapedArray[
                                    tuple[typing.Literal[2]], Device, utils.float64
                                ]
                                s2_0 = xp.stack(
                                    [
                                        xp.full(
                                            (), -1, dtype=xp.float64, device=device
                                        ),
                                        xp.full((), 1, dtype=xp.float64, device=device),
                                    ],
                                    axis=0,
                                )
                                nh_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6,
                                    lambda nh_0_1, s2_0, ms: (
                                        (nh_0_1)
                                        * (
                                            utils._index_flat(
                                                xp,
                                                s2_0,
                                                xp.astype(
                                                    (ms)
                                                    + (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint64,
                                                ),
                                            )
                                        )
                                    ),
                                    nh_0_1,
                                    ...,
                                    nh_0_1=nh_0_1,
                                    s2_0=s2_0,
                                    ms=ms,
                                )
                                nl_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6,
                                    lambda nl_0_1, s2_0, ms: (
                                        (nl_0_1)
                                        * (
                                            utils._index_flat(
                                                xp,
                                                s2_0,
                                                xp.astype(
                                                    (ms)
                                                    + (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint64,
                                                ),
                                            )
                                        )
                                    ),
                                    nl_0_1,
                                    ...,
                                    nl_0_1=nl_0_1,
                                    s2_0=s2_0,
                                    ms=ms,
                                )
                                ml_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                mh_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    tmp_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_ml_0: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_ml_0 = [ml_0]
                                        tmp_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda th, tl, nh_0_1, nl_0_1, l_ml_0: (
                                                muldd_acc(
                                                    xp,
                                                    device,
                                                    th,
                                                    tl,
                                                    nh_0_1,
                                                    nl_0_1,
                                                    l_ml_0,
                                                )
                                            ),
                                            tmp_0_1_2_3_4,
                                            ...,
                                            th=th,
                                            tl=tl,
                                            nh_0_1=nh_0_1,
                                            nl_0_1=nl_0_1,
                                            l_ml_0=l_ml_0,
                                        )
                                        ml_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda l_ml_0: l_ml_0[0],
                                            ml_0,
                                            ...,
                                            l_ml_0=l_ml_0,
                                        )

                                    mh_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6,
                                        lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                                        mh_0,
                                        ...,
                                        tmp_0_1_2_3_4=tmp_0_1_2_3_4,
                                    )

                                dm_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                dn_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    tmp_0_1_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_dm_0: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_dm_0 = [dm_0]
                                        tmp_0_1_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda mh_0, e_dm_0: fasttwosub(
                                                xp,
                                                device,
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                mh_0,
                                                e_dm_0,
                                            ),
                                            tmp_0_1_0_1,
                                            ...,
                                            mh_0=mh_0,
                                            e_dm_0=e_dm_0,
                                        )
                                        dm_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda e_dm_0: e_dm_0[0],
                                            dm_0,
                                            ...,
                                            e_dm_0=e_dm_0,
                                        )

                                    mh_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6,
                                        lambda tmp_0_1_0_1: tmp_0_1_0_1,
                                        mh_0,
                                        ...,
                                        tmp_0_1_0_1=tmp_0_1_0_1,
                                    )

                                ml_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6,
                                    lambda dm_0, ml_0: (dm_0) - (ml_0),
                                    ml_0,
                                    ...,
                                    dm_0=dm_0,
                                    ml_0=ml_0,
                                )
                                if True:  # scope
                                    tmp_0_1_2_3_4_5: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_dn_0: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_dn_0 = [dn_0]
                                        tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda nh_0_1, th, e_dn_0: fasttwosum(
                                                xp, device, nh_0_1, th, e_dn_0
                                            ),
                                            tmp_0_1_2_3_4_5,
                                            ...,
                                            nh_0_1=nh_0_1,
                                            th=th,
                                            e_dn_0=e_dn_0,
                                        )
                                        dn_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda e_dn_0: e_dn_0[0],
                                            dn_0,
                                            ...,
                                            e_dn_0=e_dn_0,
                                        )

                                    nh_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6,
                                        lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                                        nh_0_1,
                                        ...,
                                        tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
                                    )

                                nl_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6,
                                    lambda nl_0_1, dn_0, tl: (nl_0_1) + ((dn_0) + (tl)),
                                    nl_0_1,
                                    ...,
                                    nl_0_1=nl_0_1,
                                    dn_0=dn_0,
                                    tl=tl,
                                )
                                if True:  # scope
                                    tmp_0_1_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        tl_tl: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        tl_tl = [tl]
                                        tmp_0_1_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda nh_0_1, nl_0_1, mh_0, ml_0, tl_tl: (
                                                divdd(
                                                    xp,
                                                    device,
                                                    nh_0_1,
                                                    nl_0_1,
                                                    mh_0,
                                                    ml_0,
                                                    tl_tl,
                                                )
                                            ),
                                            tmp_0_1_0_1_2,
                                            ...,
                                            nh_0_1=nh_0_1,
                                            nl_0_1=nl_0_1,
                                            mh_0=mh_0,
                                            ml_0=ml_0,
                                            tl_tl=tl_tl,
                                        )
                                        tl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda tl_tl: tl_tl[0],
                                            tl,
                                            ...,
                                            tl_tl=tl_tl,
                                        )

                                    th = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6,
                                        lambda tmp_0_1_0_1_2: tmp_0_1_0_1_2,
                                        th,
                                        ...,
                                        tmp_0_1_0_1_2=tmp_0_1_0_1_2,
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

                    if True:  # scope
                        tmp_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_tl = [tl]
                            tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda th, tl, e_tl: fasttwosum(
                                    xp, device, th, tl, e_tl
                                ),
                                tmp_0_1_2_3_4_5_6,
                                ...,
                                th=th,
                                tl=tl,
                                e_tl=e_tl,
                            )
                            tl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
                            )

                        th = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                            th,
                            ...,
                            tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
                        )

                    res = utils._apply_where_with_out(
                        xp, cond_0_1, lambda th: th, res, ..., th=th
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
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0_1):
                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4_5_6_7: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                == (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1_2_3_4_5_6_7,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7,
                                    lambda x: x,
                                    out,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3_4_5_6_7 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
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

                    pi0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    pi0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda: xp.full(
                            (), 3.141592653589793, dtype=xp.float64, device=device
                        ),
                        pi0,
                        ...,
                    )
                    pi1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    pi1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda: xp.full(
                            (),
                            0.00000000000000012246467991473532,
                            dtype=xp.float64,
                            device=device,
                        ),
                        pi1,
                        ...,
                    )
                    if True:  # scope
                        cond_0_0_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        (),
                                        4368491638549381120,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_0_0_1_2_3,
                            ...,
                            ax=ax,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_0_0_1_2_3: cond_0_0_0_1_2_3,
                                cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                ...,
                                cond_0_0_0_1_2_3=cond_0_0_0_1_2_3,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7_8):
                                if True:  # scope
                                    cond_0_1_0_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            < (
                                                xp.full(
                                                    (),
                                                    481885160128643072,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0_1_2_3,
                                        ...,
                                        ax=ax,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                                lambda cond_0_1_0_0_1_2_3: (
                                                    cond_0_1_0_0_1_2_3
                                                ),
                                                cond_0_1_2_3_0_1_2_3_4,
                                                ...,
                                                cond_0_1_0_0_1_2_3=cond_0_1_0_0_1_2_3,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4):
                                            e_0_1: utils.ShapedArray[
                                                Shape, Device, utils.int32
                                            ] = xp.zeros(
                                                (), dtype=xp.int32, device=device
                                            )
                                            e_0_1 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                lambda ax: xp.astype(
                                                    (ax)
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            52,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.int32,
                                                ),
                                                e_0_1,
                                                ...,
                                                ax=ax,
                                            )
                                            sc: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            sc = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                lambda e_0_1: (
                                                    utils._view_uint64_as_float64(
                                                        xp,
                                                        (
                                                            xp.astype(
                                                                (
                                                                    xp.full(
                                                                        (),
                                                                        2045,
                                                                        dtype=xp.int64,
                                                                        device=device,
                                                                    )
                                                                )
                                                                - (
                                                                    xp.astype(
                                                                        e_0_1, xp.int64
                                                                    )
                                                                ),
                                                                xp.uint64,
                                                            )
                                                        )
                                                        << (
                                                            xp.full(
                                                                (),
                                                                52,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        ),
                                                    )
                                                ),
                                                sc,
                                                ...,
                                                e_0_1=e_0_1,
                                            )
                                            isc: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            isc = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                lambda e_0_1: (
                                                    utils._view_uint64_as_float64(
                                                        xp,
                                                        (
                                                            xp.astype(
                                                                (
                                                                    xp.full(
                                                                        (),
                                                                        1,
                                                                        dtype=xp.int64,
                                                                        device=device,
                                                                    )
                                                                )
                                                                + (
                                                                    xp.astype(
                                                                        e_0_1, xp.int64
                                                                    )
                                                                ),
                                                                xp.uint64,
                                                            )
                                                        )
                                                        << (
                                                            xp.full(
                                                                (),
                                                                52,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        ),
                                                    )
                                                ),
                                                isc,
                                                ...,
                                                e_0_1=e_0_1,
                                            )
                                            z_0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            z_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                lambda x, sc: (x) * (sc),
                                                z_0,
                                                ...,
                                                x=x,
                                                sc=sc,
                                            )
                                            if True:  # scope
                                                tmp_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    l_tl_0_1_2_3: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    l_tl_0_1_2_3 = [tl]
                                                    tmp_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3_4,
                                                        lambda pi0, pi1, z_0, l_tl_0_1_2_3: (
                                                            mulddd(
                                                                xp,
                                                                device,
                                                                pi0,
                                                                pi1,
                                                                z_0,
                                                                l_tl_0_1_2_3,
                                                            )
                                                        ),
                                                        tmp_0_1_2_3_4_5_6_7,
                                                        ...,
                                                        pi0=pi0,
                                                        pi1=pi1,
                                                        z_0=z_0,
                                                        l_tl_0_1_2_3=l_tl_0_1_2_3,
                                                    )
                                                    tl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3_4,
                                                        lambda l_tl_0_1_2_3: (
                                                            l_tl_0_1_2_3[0]
                                                        ),
                                                        tl,
                                                        ...,
                                                        l_tl_0_1_2_3=l_tl_0_1_2_3,
                                                    )

                                                th = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    lambda tmp_0_1_2_3_4_5_6_7: (
                                                        tmp_0_1_2_3_4_5_6_7
                                                    ),
                                                    th,
                                                    ...,
                                                    tmp_0_1_2_3_4_5_6_7=tmp_0_1_2_3_4_5_6_7,
                                                )

                                            res = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                lambda th, isc: (th) * (isc),
                                                res,
                                                ...,
                                                th=th,
                                                isc=isc,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    lambda res: utils._cast_bool(
                                                        xp,
                                                        (xp.abs(res))
                                                        < (
                                                            xp.full(
                                                                (),
                                                                0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022250738585072014,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                    ...,
                                                    res=res,
                                                )
                                                if xp.any(
                                                    cond_0_1_2_3_4_0_1_2_3_4_5_6_7
                                                ):
                                                    dummy: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    dummy = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                        lambda x: (x) * (x),
                                                        dummy,
                                                        ...,
                                                        x=x,
                                                    )
                                                    o: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    o = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                        lambda x: xp.copysign(
                                                            xp.full(
                                                                (),
                                                                0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022250738585072014,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            x,
                                                        ),
                                                        o,
                                                        ...,
                                                        x=x,
                                                    )
                                                    v0b: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    v0b = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                        lambda o, res, sc: (
                                                            ((o) + (res)) * (sc)
                                                        ),
                                                        v0b,
                                                        ...,
                                                        o=o,
                                                        res=res,
                                                        sc=sc,
                                                    )
                                                    v0h: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    v0h = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                        lambda res, sc: (res) * (sc),
                                                        v0h,
                                                        ...,
                                                        res=res,
                                                        sc=sc,
                                                    )
                                                    tl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                        lambda tl, th, v0h: (
                                                            (tl) + ((th) - (v0h))
                                                        ),
                                                        tl,
                                                        ...,
                                                        tl=tl,
                                                        th=th,
                                                        v0h=v0h,
                                                    )
                                                    v0b = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                        lambda v0b, tl: (v0b) + (tl),
                                                        v0b,
                                                        ...,
                                                        v0b=v0b,
                                                        tl=tl,
                                                    )
                                                    if True:  # scope
                                                        out = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                            lambda v0b, isc, o: (
                                                                ((v0b) * (isc)) - (o)
                                                            ),
                                                            out,
                                                            ...,
                                                            v0b=v0b,
                                                            isc=isc,
                                                            o=o,
                                                        )
                                                        if True:  # scope
                                                            r_return = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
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

                                                            cond_0_1_2_3_4_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                                lambda: xp.full(
                                                                    (),
                                                                    False,
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                ),
                                                                cond_0_1_2_3_4_0_1_2_3_4_5_6_7,
                                                                ...,
                                                            )

                                                cond_0_1_2_3_0_1_2_3_4 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    lambda cond_0_1_2_3_0_1_2_3_4, r_return: (
                                                        (cond_0_1_2_3_0_1_2_3_4)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    ...,
                                                    cond_0_1_2_3_0_1_2_3_4=cond_0_1_2_3_0_1_2_3_4,
                                                    r_return=r_return,
                                                )

                                        cond_0_1_2_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            lambda cond_0_1_2_0_1_2_3_4_5_6_7_8, r_return: (
                                                (cond_0_1_2_0_1_2_3_4_5_6_7_8)
                                                & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8=cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3_4_5: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4_5 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                                lambda cond_0_1_0_0_1_2_3: (
                                                    ~(cond_0_1_0_0_1_2_3)
                                                ),
                                                cond_0_1_2_3_0_1_2_3_4_5,
                                                ...,
                                                cond_0_1_0_0_1_2_3=cond_0_1_0_0_1_2_3,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                                            if True:  # scope
                                                tmp_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    l_tl_0_1_2_3_4: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    l_tl_0_1_2_3_4 = [tl]
                                                    tmp_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3_4_5,
                                                        lambda pi0, pi1, x, l_tl_0_1_2_3_4: (
                                                            mulddd(
                                                                xp,
                                                                device,
                                                                pi0,
                                                                pi1,
                                                                x,
                                                                l_tl_0_1_2_3_4,
                                                            )
                                                        ),
                                                        tmp_0_1_2_3_4_5_6_7_8,
                                                        ...,
                                                        pi0=pi0,
                                                        pi1=pi1,
                                                        x=x,
                                                        l_tl_0_1_2_3_4=l_tl_0_1_2_3_4,
                                                    )
                                                    tl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3_4_5,
                                                        lambda l_tl_0_1_2_3_4: (
                                                            l_tl_0_1_2_3_4[0]
                                                        ),
                                                        tl,
                                                        ...,
                                                        l_tl_0_1_2_3_4=l_tl_0_1_2_3_4,
                                                    )

                                                th = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4_5,
                                                    lambda tmp_0_1_2_3_4_5_6_7_8: (
                                                        tmp_0_1_2_3_4_5_6_7_8
                                                    ),
                                                    th,
                                                    ...,
                                                    tmp_0_1_2_3_4_5_6_7_8=tmp_0_1_2_3_4_5_6_7_8,
                                                )

                                            res = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4_5,
                                                lambda th: th,
                                                res,
                                                ...,
                                                th=th,
                                            )

                                        cond_0_1_2_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            lambda cond_0_1_2_0_1_2_3_4_5_6_7_8, r_return: (
                                                (cond_0_1_2_0_1_2_3_4_5_6_7_8)
                                                & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8=cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            r_return=r_return,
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
                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_0_0_1_2_3: ~(cond_0_0_0_1_2_3),
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    ...,
                                    cond_0_0_0_1_2_3=cond_0_0_0_1_2_3,
                                )
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7_8_9):
                                c2: utils.ShapedArray[
                                    tuple[typing.Literal[3]], Device, utils.float64
                                ]
                                c2 = xp.stack(
                                    [
                                        xp.full(
                                            (),
                                            10.33542556009994,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            40.80262463803622,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            163.0000102605464,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                    ],
                                    axis=0,
                                )
                                x2: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                x2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x: (x) * (x),
                                    x2,
                                    ...,
                                    x=x,
                                )
                                x3: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                x3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x, x2: (x) * (x2),
                                    x3,
                                    ...,
                                    x=x,
                                    x2=x2,
                                )
                                f_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                f_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x3, c2, x2: (
                                        (x3)
                                        * (
                                            (utils._index_flat(xp, c2, 0))
                                            + (
                                                (x2)
                                                * (
                                                    (utils._index_flat(xp, c2, 1))
                                                    + (
                                                        (x2)
                                                        * (utils._index_flat(xp, c2, 2))
                                                    )
                                                )
                                            )
                                        )
                                    ),
                                    f_0,
                                    ...,
                                    x3=x3,
                                    c2=c2,
                                    x2=x2,
                                )
                                px1: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                px0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    tmp_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_px1: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_px1 = [px1]
                                        tmp_0_1_2_3_4_5_6_7_8_9 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                                lambda pi0, pi1, x, l_px1: mulddd(
                                                    xp, device, pi0, pi1, x, l_px1
                                                ),
                                                tmp_0_1_2_3_4_5_6_7_8_9,
                                                ...,
                                                pi0=pi0,
                                                pi1=pi1,
                                                x=x,
                                                l_px1=l_px1,
                                            )
                                        )
                                        px1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda l_px1: l_px1[0],
                                            px1,
                                            ...,
                                            l_px1=l_px1,
                                        )

                                    px0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_1_2_3_4_5_6_7_8_9: (
                                            tmp_0_1_2_3_4_5_6_7_8_9
                                        ),
                                        px0,
                                        ...,
                                        tmp_0_1_2_3_4_5_6_7_8_9=tmp_0_1_2_3_4_5_6_7_8_9,
                                    )

                                if True:  # scope
                                    tmp_0_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_tl_0_1_2_3_4_5: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_tl_0_1_2_3_4_5 = [tl]
                                        tmp_0_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda px0, px1, f_0, l_tl_0_1_2_3_4_5: (
                                                fastsumddd(
                                                    xp,
                                                    device,
                                                    px0,
                                                    px1,
                                                    f_0,
                                                    l_tl_0_1_2_3_4_5,
                                                )
                                            ),
                                            tmp_0_0_1,
                                            ...,
                                            px0=px0,
                                            px1=px1,
                                            f_0=f_0,
                                            l_tl_0_1_2_3_4_5=l_tl_0_1_2_3_4_5,
                                        )
                                        tl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda l_tl_0_1_2_3_4_5: l_tl_0_1_2_3_4_5[
                                                0
                                            ],
                                            tl,
                                            ...,
                                            l_tl_0_1_2_3_4_5=l_tl_0_1_2_3_4_5,
                                        )

                                    th = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_0_1: tmp_0_0_1,
                                        th,
                                        ...,
                                        tmp_0_0_1=tmp_0_0_1,
                                    )

                                eps_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                eps_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x, x2: (
                                        (x)
                                        * (
                                            (
                                                (x2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.000000000000007549516567451064,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            + (
                                                xp.full(
                                                    (),
                                                    0.0000000000000000000000000000003944304526105059,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    ),
                                    eps_0,
                                    ...,
                                    x=x,
                                    x2=x2,
                                )
                                lb_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                lb_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda th, tl, eps_0: (th) + ((tl) - (eps_0)),
                                    lb_0,
                                    ...,
                                    th=th,
                                    tl=tl,
                                    eps_0=eps_0,
                                )
                                ub_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                ub_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda th, tl, eps_0: (th) + ((tl) + (eps_0)),
                                    ub_0,
                                    ...,
                                    th=th,
                                    tl=tl,
                                    eps_0=eps_0,
                                )
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3_4_5_6: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3_4_5_6 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda lb_0, ub_0: utils._cast_bool(
                                                xp, (lb_0) == (ub_0)
                                            ),
                                            cond_0_1_2_3_0_1_2_3_4_5_6,
                                            ...,
                                            lb_0=lb_0,
                                            ub_0=ub_0,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5_6):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4_5_6,
                                                lambda lb_0: lb_0,
                                                out,
                                                ...,
                                                lb_0=lb_0,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4_5_6,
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

                                                cond_0_1_2_3_0_1_2_3_4_5_6 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3_4_5_6,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_3_0_1_2_3_4_5_6,
                                                        ...,
                                                    )
                                                )

                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda cond_0_1_2_0_1_2_3_4_5_6_7_8_9, r_return: (
                                            (cond_0_1_2_0_1_2_3_4_5_6_7_8_9)
                                            & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        ...,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9=cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        r_return=r_return,
                                    )

                                ch_0: utils.ShapedArray[
                                    tuple[typing.Literal[3], typing.Literal[2]],
                                    Device,
                                    utils.float64,
                                ]
                                ch_0 = xp.stack(
                                    [
                                        xp.stack(
                                            [
                                                xp.full(
                                                    (),
                                                    10.33542556009994,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                xp.full(
                                                    (),
                                                    -0.0000000000000004533124565157889,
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
                                                    40.80262463803753,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                xp.full(
                                                    (),
                                                    -0.0000000000000012689610152651054,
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
                                                    162.99995197525544,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                xp.full(
                                                    (),
                                                    0.0000000000000029213955720341702,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                            ],
                                            axis=0,
                                        ),
                                    ],
                                    axis=0,
                                )
                                cl_0: utils.ShapedArray[
                                    tuple[typing.Literal[2]], Device, utils.float64
                                ]
                                cl_0 = xp.stack(
                                    [
                                        xp.full(
                                            (),
                                            651.9097561458326,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            2607.6010593946085,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                    ],
                                    axis=0,
                                )
                                dx2: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                dx2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x, x2: utils.mul_add_float64(
                                        xp, x, x, -(x2)
                                    ),
                                    dx2,
                                    ...,
                                    x=x,
                                    x2=x2,
                                )
                                dx3: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                dx3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x2, x, x3, dx2: (
                                        (utils.mul_add_float64(xp, x2, x, -(x3)))
                                        + ((dx2) * (x))
                                    ),
                                    dx3,
                                    ...,
                                    x2=x2,
                                    x=x,
                                    x3=x3,
                                    dx2=dx2,
                                )
                                dv: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                tl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda x2, cl_0: (
                                        (x2)
                                        * (
                                            (utils._index_flat(xp, cl_0, 0))
                                            + ((x2) * (utils._index_flat(xp, cl_0, 1)))
                                        )
                                    ),
                                    tl,
                                    ...,
                                    x2=x2,
                                    cl_0=cl_0,
                                )
                                if True:  # scope
                                    tmp_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_tl_0_1_2_3_4_5_6: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_tl_0_1_2_3_4_5_6 = [tl]
                                        tmp_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda x2, dx2, ch_0, l_tl_0_1_2_3_4_5_6: (
                                                polydd(
                                                    xp,
                                                    device,
                                                    x2,
                                                    dx2,
                                                    xp.full(
                                                        (),
                                                        3,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    ),
                                                    ch_0,
                                                    l_tl_0_1_2_3_4_5_6,
                                                )
                                            ),
                                            tmp_0_1_2_3_4_5_6_7_8_9_10,
                                            ...,
                                            x2=x2,
                                            dx2=dx2,
                                            ch_0=ch_0,
                                            l_tl_0_1_2_3_4_5_6=l_tl_0_1_2_3_4_5_6,
                                        )
                                        tl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda l_tl_0_1_2_3_4_5_6: (
                                                l_tl_0_1_2_3_4_5_6[0]
                                            ),
                                            tl,
                                            ...,
                                            l_tl_0_1_2_3_4_5_6=l_tl_0_1_2_3_4_5_6,
                                        )

                                    th = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_1_2_3_4_5_6_7_8_9_10: (
                                            tmp_0_1_2_3_4_5_6_7_8_9_10
                                        ),
                                        th,
                                        ...,
                                        tmp_0_1_2_3_4_5_6_7_8_9_10=tmp_0_1_2_3_4_5_6_7_8_9_10,
                                    )

                                if True:  # scope
                                    tmp_0_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_tl_0_1_2_3_4_5_6_7: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_tl_0_1_2_3_4_5_6_7 = [tl]
                                        tmp_0_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda x3, dx3, th, tl, l_tl_0_1_2_3_4_5_6_7: (
                                                muldd_acc(
                                                    xp,
                                                    device,
                                                    x3,
                                                    dx3,
                                                    th,
                                                    tl,
                                                    l_tl_0_1_2_3_4_5_6_7,
                                                )
                                            ),
                                            tmp_0_0_1_2,
                                            ...,
                                            x3=x3,
                                            dx3=dx3,
                                            th=th,
                                            tl=tl,
                                            l_tl_0_1_2_3_4_5_6_7=l_tl_0_1_2_3_4_5_6_7,
                                        )
                                        tl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda l_tl_0_1_2_3_4_5_6_7: (
                                                l_tl_0_1_2_3_4_5_6_7[0]
                                            ),
                                            tl,
                                            ...,
                                            l_tl_0_1_2_3_4_5_6_7=l_tl_0_1_2_3_4_5_6_7,
                                        )

                                    th = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_0_1_2: tmp_0_0_1_2,
                                        th,
                                        ...,
                                        tmp_0_0_1_2=tmp_0_0_1_2,
                                    )

                                if True:  # scope
                                    tmp_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_dv: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_dv = [dv]
                                        tmp_0_1_2_3_4_5_6_7_8_9_10_11 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                                lambda px0, th, e_dv: fasttwosum(
                                                    xp, device, px0, th, e_dv
                                                ),
                                                tmp_0_1_2_3_4_5_6_7_8_9_10_11,
                                                ...,
                                                px0=px0,
                                                th=th,
                                                e_dv=e_dv,
                                            )
                                        )
                                        dv = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda e_dv: e_dv[0],
                                            dv,
                                            ...,
                                            e_dv=e_dv,
                                        )

                                    th = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_1_2_3_4_5_6_7_8_9_10_11: (
                                            tmp_0_1_2_3_4_5_6_7_8_9_10_11
                                        ),
                                        th,
                                        ...,
                                        tmp_0_1_2_3_4_5_6_7_8_9_10_11=tmp_0_1_2_3_4_5_6_7_8_9_10_11,
                                    )

                                tl = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda tl, px1, dv: ((tl) + (px1)) + (dv),
                                    tl,
                                    ...,
                                    tl=tl,
                                    px1=px1,
                                    dv=dv,
                                )
                                if True:  # scope
                                    tmp_0_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_tl_0: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_tl_0 = [tl]
                                        tmp_0_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda th, tl, e_tl_0: fasttwosum(
                                                xp, device, th, tl, e_tl_0
                                            ),
                                            tmp_0_0_1_2_3,
                                            ...,
                                            th=th,
                                            tl=tl,
                                            e_tl_0=e_tl_0,
                                        )
                                        tl = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                            lambda e_tl_0: e_tl_0[0],
                                            tl,
                                            ...,
                                            e_tl_0=e_tl_0,
                                        )

                                    th = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                                        th,
                                        ...,
                                        tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                                    )

                                res = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    lambda th: th,
                                    res,
                                    ...,
                                    th=th,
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

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

        ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ul = utils._apply_where_with_out(xp, cond, lambda tl: tl, ul, ..., tl=tl)
        uh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        uh = utils._apply_where_with_out(xp, cond, lambda th: th, uh, ..., th=th)
        er: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        er = utils._apply_where_with_out(
            xp,
            cond,
            lambda ul: (
                (
                    (utils._view_float64_as_uint64(xp, ul))
                    + (xp.full((), 6, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
            ),
            er,
            ...,
            ul=ul,
        )
        de: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        de = utils._apply_where_with_out(
            xp,
            cond,
            lambda uh, ul: (
                (
                    (
                        (utils._view_float64_as_uint64(xp, uh))
                        - (utils._view_float64_as_uint64(xp, ul))
                    )
                    >> (xp.full((), 52, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 2047, dtype=xp.uint64, device=device))
            ),
            de,
            ...,
            uh=uh,
            ul=ul,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda er, de: (
                    (
                        utils._cast_bool(
                            xp,
                            (er) <= (xp.full((), 12, dtype=xp.uint64, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (de) > (xp.full((), 102, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                er=er,
                de=de,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    tmp_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    tmp_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x, res: as_tanpi_database(xp, device, x, res),
                        tmp_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        ...,
                        x=x,
                        res=res,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda tmp_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                                tmp_0_1_2_3_4_5_6_7_8_9_10_11_12
                            ),
                            out,
                            ...,
                            tmp_0_1_2_3_4_5_6_7_8_9_10_11_12=tmp_0_1_2_3_4_5_6_7_8_9_10_11_12,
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
                xp, cond, lambda res: res, out, ..., res=res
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
