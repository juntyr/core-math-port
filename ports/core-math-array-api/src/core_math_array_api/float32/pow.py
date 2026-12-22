# Correctly-rounded power function for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/97f312067eacd1df352f2db7ca1d6944c2ebf44a/src/binary32/pow/powf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def is_signalingf[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    u: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    u = x
    u = utils._view_uint32_as_float32(
        xp,
        (utils._view_float32_as_uint32(xp, u))
        ^ (xp.full((), 4194304, dtype=xp.uint32, device=device)),
    )
    if True:  # scope
        out = xp.astype(
            utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, u))
                    & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
                )
                > (xp.full((), 2143289344, dtype=xp.uint32, device=device)),
            ),
            utils.uint32,
        )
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
    ch = ((c)[xp.astype(i, xp.uint64)])[0]
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = ((c)[xp.astype(i, xp.uint64)])[1]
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
            th = (ch) + (((c)[xp.astype(i, xp.uint64)])[0])
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tl = ((((c)[xp.astype(i, xp.uint64)])[0]) - (th)) + (ch)
            ch = th
            cl = (cl) + ((tl) + (((c)[xp.astype(i, xp.uint64)])[1]))

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def as_powf_accurate2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x0: utils.ShapedArray[Shape, Device, utils.float32],
    y0: utils.ShapedArray[Shape, Device, utils.float32],
    is_exact_0: utils.ShapedArray[Shape, Device, utils.int32],
    flag: utils.floating_exception,
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x0 = xp.asarray(x0, copy=True)
    y0 = xp.asarray(y0, copy=True)
    is_exact_0 = xp.asarray(is_exact_0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    o: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    o = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 2, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    ch: utils.ShapedArray[
        tuple[typing.Literal[13], typing.Literal[2]], Device, utils.float64
    ]
    ch = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 2.8853900817779268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004071054748191002,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9617966939259756, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005057761609823965,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5770780163555853, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000052552074957089844,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4121985831111324, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012966716928545934,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3205988979753255, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000022721007160373763,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.26230818925246924, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013180082845309455,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.22195308322397042, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000703730411210251,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19235933776779732, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013451966316321192,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16972889712828465, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004892356301506132,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.15185945002402543, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000011034764462533595,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13749878152691522, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010236531880234422,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.12347055433477307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000022899638320795317,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13806280141791244, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000812205453916993,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    ce: utils.ShapedArray[
        tuple[typing.Literal[18], typing.Literal[2]], Device, utils.float64
    ]
    ce = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000006210306603644812,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023190468138467075,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.24022650695910072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009493931257207092,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.05550410866482158, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000031658222912778202,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009618129107628477, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000028324649708472296,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0013333558146428443, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000001392811665254468,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001540353039338161, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000011765991431639673,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000015252733804059841, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000080442948550066915,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000013215486790144314, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000006293372509344185,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000010178086009239703, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000013006186993534895,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000007054911620796934, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000001659037271615654,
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
                        0.00000000044455382718682324,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000005296718261089315,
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
                        0.000000000025678436021925767,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000006132224146744111,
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
                        0.0000000000013691488868804127,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000028921457069199386,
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
                        0.00000000000006778715106350512,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000006174675424236808,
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
                        0.000000000000003132431569193972,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000019136583918642863,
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
                        0.00000000000000013594238037092167,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000823812497323582,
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
                        0.000000000000000005542771640076379,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000004787321441390354,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    x: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x = xp.astype(x0, utils.float64)
    y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    y = xp.astype(y0, utils.float64)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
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
        utils.int32,
    )
    xsgn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    xsgn = xp.astype(
        (utils._view_float64_as_uint64(xp, t))
        >> (xp.full((), 63, dtype=xp.uint64, device=device)),
        utils.int32,
    )
    t = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, t))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device)),
    )
    k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    k = xp.astype(
        utils._cast_bool(
            xp,
            (utils._view_float64_as_uint64(xp, t))
            > (xp.full((), 1865452045155277, dtype=xp.uint64, device=device)),
        ),
        utils.uint32,
    )
    e = (e) + (k)
    t = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, t))
        | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
    )
    x = t
    xm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xm = (x) - ((o)[xp.astype(k, xp.uint64)])
    r_xp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r_xp = (x) + ((o)[xp.astype(k, xp.uint64)])
    zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zh = (xm) / (r_xp)
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zl = (utils.mul_add_float64(xp, zh, -(r_xp), xm)) / (r_xp)
    z2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_z2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_z2l = [z2l]
            tmp = muldd(xp, device, zh, zl, zh, zl, l_z2l)
            z2l = l_z2l[0]

        z2h = tmp

    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_z2l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_z2l_0 = [z2l]
            tmp_0 = polydd(
                xp,
                device,
                z2h,
                z2l,
                xp.full((), 13, dtype=xp.int32, device=device),
                ch,
                l_z2l_0,
            )
            z2l = l_z2l_0[0]

        z2h = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_zl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_zl = [zl]
            tmp_0_1 = muldd(xp, device, zh, zl, z2h, z2l, l_zl)
            zl = l_zl[0]

        zh = tmp_0_1

    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_zl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_zl_0 = [zl]
            tmp_0_0 = mulddd(xp, device, zh, zl, y, l_zl_0)
            zl = l_zl_0[0]

        zh = tmp_0_0

    ey: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ey = (xp.astype(e, utils.float64)) * (y)
    eh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    eh = (ey) + (zh)
    el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    el = (((ey) - (eh)) + (zh)) + (zl)
    ee: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ee = xp.round(eh)
    eh = (eh) - (ee)
    if True:  # scope
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_el: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_el = [el]
            tmp_0_1_2 = polydd(
                xp,
                device,
                eh,
                el,
                xp.full((), 18, dtype=xp.int32, device=device),
                ce,
                l_el,
            )
            el = l_el[0]

        eh = tmp_0_1_2

    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = utils._view_uint64_as_float64(
        xp,
        (
            (xp.full((), 1023, dtype=xp.uint64, device=device))
            + (xp.astype(xp.astype(ee, utils.int64), utils.uint64))
        )
        << (xp.full((), 52, dtype=xp.uint64, device=device)),
    )
    ll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ll = el
    lh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    lh = eh
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = (
            (
                utils._cast_bool(
                    xp, (is_exact_0) == (xp.full((), 0, dtype=xp.int32, device=device))
                )
            )
            & (
                utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, lh))
                        & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                )
            )
        ) | (
            (
                utils._cast_bool(
                    xp, (is_exact_0) != (xp.full((), 0, dtype=xp.int32, device=device))
                )
            )
            & (
                utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, lh))
                            + (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                    )
                    <= (xp.full((), 2, dtype=xp.uint64, device=device)),
                )
            )
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ll: utils._cast_bool(
                        xp,
                        (xp.abs(ll))
                        > (
                            xp.full(
                                (),
                                0.00000000000000000000000000040389678347315804,
                                dtype=xp.float64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0,
                    ...,
                    ll=ll,
                )
                if xp.any(cond_0):
                    if True:  # scope
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda el: utils._cast_bool(
                                xp,
                                (el)
                                < (xp.full((), 0, dtype=xp.float64, device=device)),
                            ),
                            cond_0_1,
                            ...,
                            el=el,
                        )
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0,
                                lambda cond_0_1: cond_0_1,
                                cond_0_1_2,
                                ...,
                                cond_0_1=cond_0_1,
                            )
                            if xp.any(cond_0_1_2):
                                lh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda lh: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, lh))
                                        - (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    lh,
                                    ...,
                                    lh=lh,
                                )
                                eh = utils._apply_where_with_out(
                                    xp, cond_0_1_2, lambda lh: lh, eh, ..., lh=lh
                                )

                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0,
                                lambda cond_0_1: ~(cond_0_1),
                                cond_0_1_2_0,
                                ...,
                                cond_0_1=cond_0_1,
                            )
                            if xp.any(cond_0_1_2_0):
                                lh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda lh: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, lh))
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    lh,
                                    ...,
                                    lh=lh,
                                )
                                eh = utils._apply_where_with_out(
                                    xp, cond_0_1_2_0, lambda lh: lh, eh, ..., lh=lh
                                )

    eh = (eh) * (r)
    if True:  # scope
        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        tmp_0_0_1 = utils._cast_bool(
            xp, (xsgn) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_1_2_3 = isodd(xp, device, y0)
        if True:  # scope
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = (tmp_0_0_1) & (
                utils._cast_bool(
                    xp, (tmp_0_1_2_3) != (xp.full((), 0, dtype=xp.int32, device=device))
                )
            )
            if xp.any(cond_0_1_2_3):
                eh = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda eh: -(eh), eh, ..., eh=eh
                )

    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    res = xp.astype(eh, utils.float32)
    if True:  # scope
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._cast_bool(
            xp, (is_exact_0) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2_3_4):
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda flag: set_flag(xp, device, flag),
                0,
                ...,
                flag=flag,
            )

    if True:  # scope
        out = res
        return out

    return out


def isint[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    y0 = xp.asarray(y0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    wy: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    wy = y0
    ey: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, wy))
                >> (xp.full((), 23, dtype=xp.uint32, device=device))
            )
            & (xp.full((), 255, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 127, dtype=xp.uint32, device=device)),
        utils.int32,
    )
    s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full((), 9, dtype=xp.int32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (ey) >= (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda s: utils._cast_bool(
                        xp, (s) >= (xp.full((), 32, dtype=xp.int32, device=device))
                    ),
                    cond_0,
                    ...,
                    s=s,
                )
                if xp.any(cond_0):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), 1, dtype=xp.int32, device=device),
                            out,
                            ...,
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
                out = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda wy, s: xp.astype(
                        utils._cast_bool(
                            xp,
                            (
                                (utils._view_float32_as_uint32(xp, wy))
                                << (xp.astype(s, utils.uint32))
                            )
                            == (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        utils.uint32,
                    ),
                    out,
                    ...,
                    wy=wy,
                    s=s,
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp,
            (
                (utils._view_float32_as_uint32(xp, wy))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            )
            == (xp.full((), 0, dtype=xp.uint32, device=device)),
        )
        if xp.any(cond_0_1):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda: xp.full((), 1, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                if True:  # scope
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

    if True:  # scope
        out = xp.full((), 0, dtype=xp.int32, device=device)
        return out

    return out


def isodd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    y0 = xp.asarray(y0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    wy: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    wy = y0
    ey: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, wy))
                >> (xp.full((), 23, dtype=xp.uint32, device=device))
            )
            & (xp.full((), 255, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 127, dtype=xp.uint32, device=device)),
        utils.int32,
    )
    s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full((), 9, dtype=xp.int32, device=device))
    odd: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    odd = xp.full((), 0, dtype=xp.int32, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (ey) >= (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda s, wy: (
                        (
                            utils._cast_bool(
                                xp,
                                (s) < (xp.full((), 32, dtype=xp.int32, device=device)),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float32_as_uint32(xp, wy))
                                    << (xp.astype(s, utils.uint32))
                                )
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            )
                        )
                    ),
                    cond_0,
                    ...,
                    s=s,
                    wy=wy,
                )
                if xp.any(cond_0):
                    odd = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda wy, s: xp.astype(
                            (
                                (utils._view_float32_as_uint32(xp, wy))
                                >> (
                                    xp.astype(
                                        (xp.full((), 32, dtype=xp.int32, device=device))
                                        - (s),
                                        utils.uint32,
                                    )
                                )
                            )
                            & (xp.full((), 1, dtype=xp.uint32, device=device)),
                            utils.int32,
                        ),
                        odd,
                        ...,
                        wy=wy,
                        s=s,
                    )

            if True:  # scope
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda s: utils._cast_bool(
                        xp, (s) == (xp.full((), 32, dtype=xp.int32, device=device))
                    ),
                    cond_0_0,
                    ...,
                    s=s,
                )
                if xp.any(cond_0_0):
                    odd = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda wy: xp.astype(
                            (utils._view_float32_as_uint32(xp, wy))
                            & (xp.full((), 1, dtype=xp.uint32, device=device)),
                            utils.int32,
                        ),
                        odd,
                        ...,
                        wy=wy,
                    )

    if True:  # scope
        out = odd
        return out

    return out


def get_flag[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device], device: Device
) -> utils.floating_exception:
    out: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    if True:  # scope
        out = flag
        return out

    return out


def set_flag[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    flag: utils.floating_exception,
) -> None:
    pass


def is_exact[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = x
    w: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    w = y
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = (
            utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, v))
                    << (xp.full((), 1, dtype=xp.uint32, device=device))
                )
                != (xp.full((), 2130706432, dtype=xp.uint32, device=device)),
            )
        ) & (
            utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, w))
                    << (xp.full((), 16, dtype=xp.uint32, device=device))
                )
                != (xp.full((), 0, dtype=xp.uint32, device=device)),
            )
        )
        if xp.any(cond):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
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

    if True:  # scope
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._cast_bool(
            xp,
            (
                (utils._view_float32_as_uint32(xp, v))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            )
            == (xp.full((), 2130706432, dtype=xp.uint32, device=device)),
        )
        if xp.any(cond_0):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda: xp.full((), 1, dtype=xp.int32, device=device),
                    out,
                    ...,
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

    xmax: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.uint32]
    xmax = xp.stack(
        [
            xp.full((), 0, dtype=xp.uint32, device=device),
            xp.full((), 16777215, dtype=xp.uint32, device=device),
            xp.full((), 4095, dtype=xp.uint32, device=device),
            xp.full((), 255, dtype=xp.uint32, device=device),
            xp.full((), 63, dtype=xp.uint32, device=device),
            xp.full((), 27, dtype=xp.uint32, device=device),
            xp.full((), 15, dtype=xp.uint32, device=device),
            xp.full((), 9, dtype=xp.uint32, device=device),
            xp.full((), 7, dtype=xp.uint32, device=device),
            xp.full((), 5, dtype=xp.uint32, device=device),
            xp.full((), 5, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
        ],
        axis=0,
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        tmp = utils._cast_bool(
            xp, (y) >= (xp.full((), 0, dtype=xp.float32, device=device))
        )
        tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0 = isint(xp, device, y)
        if True:  # scope
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1 = (tmp) & (
                utils._cast_bool(
                    xp, (tmp_0) != (xp.full((), 0, dtype=xp.int32, device=device))
                )
            )
            if xp.any(cond_0_1):
                m: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                m = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda v: (
                        (utils._view_float32_as_uint32(xp, v))
                        & (xp.full((), 8388607, dtype=xp.uint32, device=device))
                    ),
                    m,
                    ...,
                    v=v,
                )
                e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda v: xp.astype(
                        (
                            (
                                (utils._view_float32_as_uint32(xp, v))
                                << (xp.full((), 1, dtype=xp.uint32, device=device))
                            )
                            >> (xp.full((), 24, dtype=xp.uint32, device=device))
                        )
                        - (xp.full((), 150, dtype=xp.uint32, device=device)),
                        utils.int32,
                    ),
                    e,
                    ...,
                    v=v,
                )
                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda e: utils._cast_bool(
                            xp,
                            (e) >= (xp.full((), -149, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0,
                        ...,
                        e=e,
                    )
                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_0: cond_0_0,
                            cond_0_1_0,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1_0):
                            m = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda m: (
                                    (m)
                                    | (
                                        xp.full(
                                            (), 8388608, dtype=xp.uint32, device=device
                                        )
                                    )
                                ),
                                m,
                                ...,
                                m=m,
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
                        cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_0: ~(cond_0_0),
                            cond_0_1_0_1,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1_0_1):
                            e = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e: (
                                    (e)
                                    + (xp.full((), 1, dtype=xp.int32, device=device))
                                ),
                                e,
                                ...,
                                e=e,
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

                t: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda m: xp.astype(
                        utils.count_trailing_zeros_uint32(xp, m), utils.int32
                    ),
                    t,
                    ...,
                    m=m,
                )
                m = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda m, t: (m) >> (xp.astype(t, utils.uint32)),
                    m,
                    ...,
                    m=m,
                    t=t,
                )
                e = utils._apply_where_with_out(
                    xp, cond_0_1, lambda e, t: (e) + (t), e, ..., e=e, t=t
                )
                if True:  # scope
                    cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda y: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (y)
                                    == (
                                        xp.full((), 0, dtype=xp.float32, device=device)
                                    ),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (y)
                                    == (
                                        xp.full((), 1, dtype=xp.float32, device=device)
                                    ),
                                )
                            )
                        ),
                        cond_0_0_1,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1,
                                lambda: xp.full((), 1, dtype=xp.int32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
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
                    cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda m: utils._cast_bool(
                            xp, (m) == (xp.full((), 1, dtype=xp.uint32, device=device))
                        ),
                        cond_0_0_1_2,
                        ...,
                        m=m,
                    )
                    if xp.any(cond_0_0_1_2):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda y, e: xp.astype(
                                    (
                                        utils._cast_bool(
                                            xp,
                                            (
                                                xp.full(
                                                    (),
                                                    -149,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            )
                                            <= ((y) * (xp.astype(e, utils.float32))),
                                        )
                                    )
                                    & (
                                        utils._cast_bool(
                                            xp,
                                            ((y) * (xp.astype(e, utils.float32)))
                                            < (
                                                xp.full(
                                                    (),
                                                    128,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    ),
                                    utils.uint32,
                                ),
                                out,
                                ...,
                                y=y,
                                e=e,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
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
                    cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda y: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (y)
                                    < (xp.full((), 0, dtype=xp.float32, device=device)),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (xp.full((), 15, dtype=xp.float32, device=device))
                                    < (y),
                                )
                            )
                        ),
                        cond_0_0_1_2_3,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_0_1_2_3):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3,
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

                y_int: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                y_int = utils._apply_where_with_out(
                    xp, cond_0_1, lambda y: xp.astype(y, utils.int32), y_int, ..., y=y
                )
                if True:  # scope
                    cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda m, xmax, y_int: utils._cast_bool(
                            xp, (m) > ((xmax)[xp.astype(y_int, xp.uint64)])
                        ),
                        cond_0_0_1_2_3_4,
                        ...,
                        m=m,
                        xmax=xmax,
                        y_int=y_int,
                    )
                    if xp.any(cond_0_0_1_2_3_4):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4,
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

                my: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                my = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda m: xp.astype((m) * (m), utils.uint64),
                    my,
                    ...,
                    m=m,
                )
                if True:  # scope
                    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    i = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda: xp.full((), 2, dtype=xp.int32, device=device),
                        i,
                        ...,
                    )
                    if True:  # scope
                        r_break: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1: ~(cond_0_1),
                            r_break,
                            ...,
                            cond_0_1=cond_0_1,
                        )
                        while True:
                            if True:  # scope
                                cond_0_0_1_2_3_4_5: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda i, y_int: utils._cast_bool(
                                        xp, (i) >= (y_int)
                                    ),
                                    cond_0_0_1_2_3_4_5,
                                    ...,
                                    i=i,
                                    y_int=y_int,
                                )
                                if xp.any(cond_0_0_1_2_3_4_5):
                                    if True:  # scope
                                        r_break = utils._apply_where_with_out(
                                            xp,
                                            cond_0_0_1_2_3_4_5,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_break,
                                            ...,
                                        )
                                        if xp.all(r_break):
                                            break

                                        cond_0_0_1_2_3_4_5 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_0_1_2_3_4_5,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_0_1_2_3_4_5,
                                                ...,
                                            )
                                        )

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda cond_0_1, r_break: (cond_0_1) & (~(r_break)),
                                    cond_0_1,
                                    ...,
                                    cond_0_1=cond_0_1,
                                    r_break=r_break,
                                )

                            my = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda my, m: (my) * (xp.astype(m, utils.uint64)),
                                my,
                                ...,
                                my=my,
                                m=m,
                            )
                            i = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda i: (
                                    (i)
                                    + (xp.full((), 1, dtype=xp.int32, device=device))
                                ),
                                i,
                                ...,
                                i=i,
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
                    lambda m: (
                        (xp.full((), 32, dtype=xp.int32, device=device))
                        - (
                            xp.astype(
                                utils.count_leading_zeros_uint32(xp, m), utils.int32
                            )
                        )
                    ),
                    t,
                    ...,
                    m=m,
                )
                ez: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                ez = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda e, y_int, t: ((e) * (y_int)) + (t),
                    ez,
                    ...,
                    e=e,
                    y_int=y_int,
                    t=t,
                )
                if True:  # scope
                    cond_0_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ez: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (ez)
                                    <= (
                                        xp.full((), -149, dtype=xp.int32, device=device)
                                    ),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (xp.full((), 128, dtype=xp.int32, device=device))
                                    < (ez),
                                )
                            )
                        ),
                        cond_0_0_1_2_3_4_5_6,
                        ...,
                        ez=ez,
                    )
                    if xp.any(cond_0_0_1_2_3_4_5_6):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6,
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

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda e, y_int: xp.astype(
                            utils._cast_bool(
                                xp,
                                ((e) * (y_int))
                                >= (xp.full((), -149, dtype=xp.int32, device=device)),
                            ),
                            utils.uint32,
                        ),
                        out,
                        ...,
                        e=e,
                        y_int=y_int,
                    )
                    if True:  # scope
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

    n: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    n = (utils._view_float32_as_uint32(xp, w)) & (
        xp.full((), 8388607, dtype=xp.uint32, device=device)
    )
    f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    f = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, w))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            )
            >> (xp.full((), 24, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 150, dtype=xp.uint32, device=device)),
        utils.int32,
    )
    if True:  # scope
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(
            xp, (f) >= (xp.full((), -149, dtype=xp.int32, device=device))
        )
        if True:  # scope
            cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7 = cond_0_1_2
            if xp.any(cond_0_0_1_2_3_4_5_6_7):
                n = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda n: (
                        (n) | (xp.full((), 8388608, dtype=xp.uint32, device=device))
                    ),
                    n,
                    ...,
                    n=n,
                )

        if True:  # scope
            cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = ~(cond_0_1_2)
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda f: (f) + (xp.full((), 1, dtype=xp.int32, device=device)),
                    f,
                    ...,
                    f=f,
                )

    t_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    t_0 = xp.astype(utils.count_trailing_zeros_uint32(xp, n), utils.int32)
    n = (n) >> (xp.astype(t_0, utils.uint32))
    f = (f) + (t_0)
    m_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    m_0 = (utils._view_float32_as_uint32(xp, v)) & (
        xp.full((), 8388607, dtype=xp.uint32, device=device)
    )
    e_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e_0 = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, v))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            )
            >> (xp.full((), 24, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 150, dtype=xp.uint32, device=device)),
        utils.int32,
    )
    if True:  # scope
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._cast_bool(
            xp, (e_0) >= (xp.full((), -149, dtype=xp.int32, device=device))
        )
        if True:  # scope
            cond_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8_9 = cond_0_1_2_3
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
                m_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9,
                    lambda m_0: (
                        (m_0) | (xp.full((), 8388608, dtype=xp.uint32, device=device))
                    ),
                    m_0,
                    ...,
                    m_0=m_0,
                )

        if True:  # scope
            cond_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10 = ~(cond_0_1_2_3)
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                e_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda e_0: (e_0) + (xp.full((), 1, dtype=xp.int32, device=device)),
                    e_0,
                    ...,
                    e_0=e_0,
                )

    t_0 = xp.astype(utils.count_trailing_zeros_uint32(xp, m_0), utils.int32)
    m_0 = (m_0) >> (xp.astype(t_0, utils.uint32))
    e_0 = (e_0) + (t_0)
    if True:  # scope
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._cast_bool(
            xp, (y) < (xp.full((), 0, dtype=xp.float32, device=device))
        )
        if xp.any(cond_0_1_2_3_4):
            ez_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            if True:  # scope
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda m_0: utils._cast_bool(
                        xp, (m_0) != (xp.full((), 1, dtype=xp.uint32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    m_0=m_0,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                            lambda: xp.full((), 0, dtype=xp.int32, device=device),
                            out,
                            ...,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                                    ...,
                                )
                            )

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda cond_0_1_2_3_4, r_return: (cond_0_1_2_3_4) & (~(r_return)),
                    cond_0_1_2_3_4,
                    ...,
                    cond_0_1_2_3_4=cond_0_1_2_3_4,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda f: utils._cast_bool(
                        xp, (f) >= (xp.full((), 0, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    ...,
                    f=f,
                )
                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        ez_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda e_0, f, n: xp.astype(
                                (
                                    xp.astype(
                                        xp.where(
                                            utils._cast_bool(
                                                xp,
                                                (e_0)
                                                >= (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            -((e_0) << (f)),
                                            (-(e_0)) << (f),
                                        ),
                                        utils.uint32,
                                    )
                                )
                                * (n),
                                utils.int32,
                            ),
                            ez_0,
                            ...,
                            e_0=e_0,
                            f=f,
                            n=n,
                        )

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda cond_0_1_2_3_4, r_return: (
                            (cond_0_1_2_3_4) & (~(r_return))
                        ),
                        cond_0_1_2_3_4,
                        ...,
                        cond_0_1_2_3_4=cond_0_1_2_3_4,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                            ~(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12)
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        t_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda e_0: xp.astype(
                                utils.count_trailing_zeros_uint32(
                                    xp, xp.astype(e_0, utils.uint32)
                                ),
                                utils.int32,
                            ),
                            t_0,
                            ...,
                            e_0=e_0,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda f, t_0: utils._cast_bool(xp, (-(f)) > (t_0)),
                                cond_0_1_2_0,
                                ...,
                                f=f,
                                t_0=t_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (), 0, dtype=xp.int32, device=device
                                        ),
                                        out,
                                        ...,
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

                        ez_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda e_0, f, n: xp.astype(
                                (xp.astype((-(e_0)) >> (-(f)), utils.uint32)) * (n),
                                utils.int32,
                            ),
                            ez_0,
                            ...,
                            e_0=e_0,
                            f=f,
                            n=n,
                        )

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda cond_0_1_2_3_4, r_return: (
                            (cond_0_1_2_3_4) & (~(r_return))
                        ),
                        cond_0_1_2_3_4,
                        ...,
                        cond_0_1_2_3_4=cond_0_1_2_3_4,
                        r_return=r_return,
                    )

            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda ez_0: xp.astype(
                        (
                            utils._cast_bool(
                                xp,
                                (xp.full((), -149, dtype=xp.int32, device=device))
                                <= (ez_0),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (ez_0)
                                < (xp.full((), 128, dtype=xp.int32, device=device)),
                            )
                        ),
                        utils.uint32,
                    ),
                    out,
                    ...,
                    ez_0=ez_0,
                )
                if True:  # scope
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

    if True:  # scope
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        break_0 = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0_1 = (f := f + 1) - 1
                if True:  # scope
                    cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_4_5 = utils._cast_bool(
                        xp, (tmp_0_1) == (xp.full((), 0, dtype=xp.int32, device=device))
                    )
                    if xp.any(cond_0_1_2_3_4_5):
                        if True:  # scope
                            break_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                break_0,
                                ...,
                            )
                            if xp.all(break_0):
                                break

                            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5,
                                ...,
                            )

            if True:  # scope
                cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = utils._cast_bool(
                    xp,
                    ((e_0) & (xp.full((), 1, dtype=xp.int32, device=device)))
                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6,
                            lambda: xp.full((), 0, dtype=xp.int32, device=device),
                            out,
                            ...,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6,
                                ...,
                            )
                            break_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                break_0,
                                ...,
                            )

            e_0 = (e_0) // (xp.full((), 2, dtype=xp.int32, device=device))
            dm: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            dm = xp.astype(m_0, utils.float32)
            s: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            s = utils.round_ties_away_from_zero_float32(xp, xp.sqrt(dm))
            if True:  # scope
                cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7 = utils._cast_bool(xp, ((s) * (s)) != (dm))
                if xp.any(cond_0_1_2_3_4_5_6_7):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda: xp.full((), 0, dtype=xp.int32, device=device),
                            out,
                            ...,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6_7,
                                ...,
                            )
                            break_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                break_0,
                                ...,
                            )

            m_0 = xp.astype(s, utils.uint32)

    if True:  # scope
        cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7_8 = utils._cast_bool(
            xp, (m_0) > (xp.full((), 1, dtype=xp.uint32, device=device))
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8):
            if True:  # scope
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda n: utils._cast_bool(
                        xp, (xp.full((), 15, dtype=xp.uint32, device=device)) < (n)
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    ...,
                    n=n,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                            lambda: xp.full((), 0, dtype=xp.int32, device=device),
                            out,
                            ...,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                    ...,
                                )
                            )

                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda cond_0_1_2_3_4_5_6_7_8, r_return: (
                        (cond_0_1_2_3_4_5_6_7_8) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6_7_8,
                    ...,
                    cond_0_1_2_3_4_5_6_7_8=cond_0_1_2_3_4_5_6_7_8,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda m_0, xmax, n: utils._cast_bool(
                        xp, (m_0) > ((xmax)[xp.astype(n, xp.uint64)])
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    ...,
                    m_0=m_0,
                    xmax=xmax,
                    n=n,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                            lambda: xp.full((), 0, dtype=xp.int32, device=device),
                            out,
                            ...,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                    ...,
                                )
                            )

                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda cond_0_1_2_3_4_5_6_7_8, r_return: (
                        (cond_0_1_2_3_4_5_6_7_8) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6_7_8,
                    ...,
                    cond_0_1_2_3_4_5_6_7_8=cond_0_1_2_3_4_5_6_7_8,
                    r_return=r_return,
                )

    my_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    my_0 = m_0
    n0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    n0 = n
    if True:  # scope
        break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        break_0_1 = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                tmp_0_1_2 = (n0 := n0 - 1) + 1
                if True:  # scope
                    cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_9 = utils._cast_bool(
                        xp,
                        (tmp_0_1_2) <= (xp.full((), 1, dtype=xp.uint32, device=device)),
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                        if True:  # scope
                            break_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                break_0_1,
                                ...,
                            )
                            if xp.all(break_0_1):
                                break

                            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6_7_8_9,
                                ...,
                            )

            my_0 = (my_0) * (m_0)

    t_0 = (xp.full((), 32, dtype=xp.int32, device=device)) - (
        xp.astype(utils.count_leading_zeros_uint32(xp, my_0), utils.int32)
    )
    if True:  # scope
        out = xp.astype(
            (
                utils._cast_bool(
                    xp,
                    (xp.full((), -149, dtype=xp.int32, device=device))
                    <= ((e_0) * (xp.astype(n, utils.int32))),
                )
            )
            & (
                utils._cast_bool(
                    xp,
                    (((e_0) * (xp.astype(n, utils.int32))) + (t_0))
                    <= (xp.full((), 128, dtype=xp.int32, device=device)),
                )
            ),
            utils.uint32,
        )
        return out

    return out


def pow[Shape: tuple[int, ...], Device: utils.Device](
    x0: utils.ShapedArray[Shape, Device, utils.float32],
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded power function for binary32 values."""
    xp = utils.array_namespace(x0, y0)
    device = x0.device
    out = pow_impl(xp, device, x0, y0)
    return out


def pow_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x0: utils.ShapedArray[Shape, Device, utils.float32],
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x0 = xp.asarray(x0, copy=True)
    y0 = xp.asarray(y0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
            (), dtype=xp.uint8, device=device
        )
        tmp = get_flag(xp, device)
        flag = tmp

    ix: utils.ShapedArray[tuple[typing.Literal[33]], Device, utils.float64]
    ix = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.9696969696960878, dtype=xp.float64, device=device),
            xp.full((), 0.9411764705873793, dtype=xp.float64, device=device),
            xp.full((), 0.9142857142869616, dtype=xp.float64, device=device),
            xp.full((), 0.8888888888905058, dtype=xp.float64, device=device),
            xp.full((), 0.8648648648668313, dtype=xp.float64, device=device),
            xp.full((), 0.8421052631601924, dtype=xp.float64, device=device),
            xp.full((), 0.8205128205154324, dtype=xp.float64, device=device),
            xp.full((), 0.8000000000029104, dtype=xp.float64, device=device),
            xp.full((), 0.7804878048773389, dtype=xp.float64, device=device),
            xp.full((), 0.7619047619082266, dtype=xp.float64, device=device),
            xp.full((), 0.7441860465114587, dtype=xp.float64, device=device),
            xp.full((), 0.7272727272720658, dtype=xp.float64, device=device),
            xp.full((), 0.711111111108039, dtype=xp.float64, device=device),
            xp.full((), 0.6956521739120944, dtype=xp.float64, device=device),
            xp.full((), 0.6808510638293228, dtype=xp.float64, device=device),
            xp.full((), 0.6666666666642413, dtype=xp.float64, device=device),
            xp.full((), 0.6530612244896474, dtype=xp.float64, device=device),
            xp.full((), 0.6399999999994179, dtype=xp.float64, device=device),
            xp.full((), 0.6274509803915862, dtype=xp.float64, device=device),
            xp.full((), 0.6153846153829363, dtype=xp.float64, device=device),
            xp.full((), 0.6037735849022283, dtype=xp.float64, device=device),
            xp.full((), 0.5925925925912452, dtype=xp.float64, device=device),
            xp.full((), 0.5818181818176527, dtype=xp.float64, device=device),
            xp.full((), 0.571428571427532, dtype=xp.float64, device=device),
            xp.full((), 0.5614035087710363, dtype=xp.float64, device=device),
            xp.full((), 0.551724137927522, dtype=xp.float64, device=device),
            xp.full((), 0.5423728813548223, dtype=xp.float64, device=device),
            xp.full((), 0.5333333333328483, dtype=xp.float64, device=device),
            xp.full((), 0.5245901639354997, dtype=xp.float64, device=device),
            xp.full((), 0.5161290322575951, dtype=xp.float64, device=device),
            xp.full((), 0.5079365079363924, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    lix: utils.ShapedArray[
        tuple[typing.Literal[33], typing.Literal[2]], Device, utils.float64
    ]
    lix = xp.stack(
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
                    xp.full((), -0.04443359375, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000039474390234438854, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.08740234375, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00006049750165153175, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.12890625, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003767669429982701, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.169921875, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0000031264396881159154, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.208984375, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0004689906256694731, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.248046875, dtype=xp.float64, device=device),
                    xp.full((), 0.0001193615603508767, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.28515625, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002459688576559096, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.322265625, dtype=xp.float64, device=device),
                    xp.full((), 0.0003375301178861461, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.357421875, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00013012961939581666, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.392578125, dtype=xp.float64, device=device),
                    xp.full((), 0.0002607022278003286, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.42578125, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00048350470242596976, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.458984375, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0004472436386093797, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.4921875, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00033440366409270264, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4765625, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00012445605898105753, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4453125, dtype=xp.float64, device=device),
                    xp.full((), 0.0000986483213785352, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4140625, dtype=xp.float64, device=device),
                    xp.full((), 0.0009749992735953246, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.384765625, dtype=xp.float64, device=device),
                    xp.full((), 0.0005245308844637542, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.35546875, dtype=xp.float64, device=device),
                    xp.full((), 0.0006750602239631808, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.328125, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0005503419728077132, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.298828125, dtype=xp.float64, device=device),
                    xp.full((), 0.0007321568549714691, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.271484375, dtype=xp.float64, device=device),
                    xp.full((), 0.0005951704286000489, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2451171875, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000004689666748853101, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.21875, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00010971352597172757, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1923828125, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00026226543977164556, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1669921875, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00011779833296210864, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1416015625, dtype=xp.float64, device=device),
                    xp.full((), 0.0004174423632430148, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1171875, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00016945063520646333, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09326171875, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00015231435983065282, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0693359375, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0000732750599339986, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0458984375, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0000947478881873323, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.022705078125, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000014998374755498776, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    x: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x = xp.astype(x0, utils.float64)
    y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    y = xp.astype(y0, utils.float64)
    tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tx = x
    ty: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ty = y
    xsgn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    xsgn = xp.full((), 0, dtype=xp.int32, device=device)
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (
                (utils._view_float64_as_uint64(xp, tx))
                << (xp.full((), 1, dtype=xp.uint64, device=device))
            )
            == (xp.full((), 9214364837600034816, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda tx: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, tx))
                            >> (xp.full((), 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0,
                    ...,
                    tx=tx,
                )
                if xp.any(cond_0):
                    if True:  # scope
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda ty: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float64_as_uint64(xp, ty))
                                    << (xp.full((), 1, dtype=xp.uint64, device=device))
                                )
                                > (
                                    xp.full(
                                        (),
                                        18437736874454810624,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1,
                            ...,
                            ty=ty,
                        )
                        if xp.any(cond_0_1):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda y0: (y0) + (y0),
                                    out,
                                    ...,
                                    y0=y0,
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
                        tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        tmp_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda y0: isint(xp, device, y0),
                            tmp_0,
                            ...,
                            y0=y0,
                        )
                        if True:  # scope
                            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_0 = utils._apply_where_with_out(
                                xp,
                                cond_0,
                                lambda tmp_0: utils._cast_bool(
                                    xp,
                                    (tmp_0)
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_0,
                                ...,
                                tmp_0=tmp_0,
                            )
                            if xp.any(cond_0_1_0):
                                if True:  # scope
                                    tmp_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float32
                                    ] = xp.zeros((), dtype=xp.float32, device=device)
                                    tmp_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.int32
                                    ] = xp.zeros((), dtype=xp.int32, device=device)
                                    tmp_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda y0: isodd(xp, device, y0),
                                        tmp_0_1_2,
                                        ...,
                                        y0=y0,
                                    )
                                    if True:  # scope
                                        cond_0_1_2: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0,
                                            lambda tmp_0_1_2: utils._cast_bool(
                                                xp,
                                                (tmp_0_1_2)
                                                != (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2,
                                            ...,
                                            tmp_0_1_2=tmp_0_1_2,
                                        )
                                        if True:  # scope
                                            cond_0_1_2_3: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0,
                                                lambda cond_0_1_2: cond_0_1_2,
                                                cond_0_1_2_3,
                                                ...,
                                                cond_0_1_2=cond_0_1_2,
                                            )
                                            if xp.any(cond_0_1_2_3):
                                                tmp_0_1 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3,
                                                    lambda x0: x0,
                                                    tmp_0_1,
                                                    ...,
                                                    x0=x0,
                                                )

                                            cond_0_1_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0,
                                                lambda cond_0_1_0, r_return: (
                                                    (cond_0_1_0) & (~(r_return))
                                                ),
                                                cond_0_1_0,
                                                ...,
                                                cond_0_1_0=cond_0_1_0,
                                                r_return=r_return,
                                            )

                                        if True:  # scope
                                            cond_0_1_2_3_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_0 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_0,
                                                    lambda cond_0_1_2: ~(cond_0_1_2),
                                                    cond_0_1_2_3_0,
                                                    ...,
                                                    cond_0_1_2=cond_0_1_2,
                                                )
                                            )
                                            if xp.any(cond_0_1_2_3_0):
                                                tmp_0_1 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda x0: -(x0),
                                                    tmp_0_1,
                                                    ...,
                                                    x0=x0,
                                                )

                                            cond_0_1_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0,
                                                lambda cond_0_1_0, r_return: (
                                                    (cond_0_1_0) & (~(r_return))
                                                ),
                                                cond_0_1_0,
                                                ...,
                                                cond_0_1_0=cond_0_1_0,
                                                r_return=r_return,
                                            )

                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0,
                                            lambda tmp_0_1: tmp_0_1,
                                            out,
                                            ...,
                                            tmp_0_1=tmp_0_1,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0,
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

                                            cond_0_1_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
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
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda x: xp.astype(
                                ((x) - (x)) / ((x) - (x)), utils.float32
                            ),
                            out,
                            ...,
                            x=x,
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
                tmp_0_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda y0: is_signalingf(xp, device, y0),
                    tmp_0_1_0,
                    ...,
                    y0=y0,
                )
                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda tmp_0_1_0: utils._cast_bool(
                            xp,
                            (tmp_0_1_0)
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0,
                        ...,
                        tmp_0_1_0=tmp_0_1_0,
                    )
                    if True:  # scope
                        cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond_0_0: cond_0_0,
                            cond_0_1_0_1,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1_0_1):
                            tmp_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda x0, y0: (x0) + (y0),
                                tmp_0_0,
                                ...,
                                x0=x0,
                                y0=y0,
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
                        cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond_0_0: ~(cond_0_0),
                            cond_0_1_0_1_2,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1_0_1_2):
                            tmp_0_0 = utils._apply_where_with_out(
                                xp, cond_0_1_0_1_2, lambda x0: x0, tmp_0_0, ..., x0=x0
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
                        xp, cond, lambda tmp_0_0: tmp_0_0, out, ..., tmp_0_0=tmp_0_0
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
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._cast_bool(
            xp,
            (
                (utils._view_float64_as_uint64(xp, ty))
                << (xp.full((), 1, dtype=xp.uint64, device=device))
            )
            == (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1_2_3_4):
            if True:  # scope
                tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                tmp_0_1_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda x0: is_signalingf(xp, device, x0),
                    tmp_0_1_0_1,
                    ...,
                    x0=x0,
                )
                if True:  # scope
                    cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda tmp_0_1_0_1: utils._cast_bool(
                            xp,
                            (tmp_0_1_0_1)
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0_1,
                        ...,
                        tmp_0_1_0_1=tmp_0_1_0_1,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda cond_0_0_1: cond_0_0_1,
                            cond_0_1_0_1_2_3,
                            ...,
                            cond_0_0_1=cond_0_0_1,
                        )
                        if xp.any(cond_0_1_0_1_2_3):
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda x0, y0: (x0) + (y0),
                                tmp_0_0_1,
                                ...,
                                x0=x0,
                                y0=y0,
                            )

                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda cond_0_1_2_3_4, r_return: (
                                (cond_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_1_2_3_4,
                            ...,
                            cond_0_1_2_3_4=cond_0_1_2_3_4,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda cond_0_0_1: ~(cond_0_0_1),
                            cond_0_1_0_1_2_3_4,
                            ...,
                            cond_0_0_1=cond_0_0_1,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4):
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda: xp.full((), 1, dtype=xp.float32, device=device),
                                tmp_0_0_1,
                                ...,
                            )

                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda cond_0_1_2_3_4, r_return: (
                                (cond_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_1_2_3_4,
                            ...,
                            cond_0_1_2_3_4=cond_0_1_2_3_4,
                            r_return=r_return,
                        )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda tmp_0_0_1: tmp_0_0_1,
                        out,
                        ...,
                        tmp_0_0_1=tmp_0_0_1,
                    )
                    if True:  # scope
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

    if True:  # scope
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._cast_bool(
            xp,
            (utils._view_float64_as_uint64(xp, ty))
            == (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1_2_3_4_5):
            if True:  # scope
                tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                tmp_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda x0: is_signalingf(xp, device, x0),
                    tmp_0_1_0_1_2,
                    ...,
                    x0=x0,
                )
                if True:  # scope
                    cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda tmp_0_1_0_1_2: utils._cast_bool(
                            xp,
                            (tmp_0_1_0_1_2)
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0_1_2,
                        ...,
                        tmp_0_1_0_1_2=tmp_0_1_0_1_2,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5,
                            lambda cond_0_0_1_2: cond_0_0_1_2,
                            cond_0_1_0_1_2_3_4_5,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5):
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda x0, y0: (x0) + (y0),
                                tmp_0_0_1_2,
                                ...,
                                x0=x0,
                                y0=y0,
                            )

                        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5,
                            lambda cond_0_1_2_3_4_5, r_return: (
                                (cond_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_1_2_3_4_5,
                            ...,
                            cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5,
                            lambda cond_0_0_1_2: ~(cond_0_0_1_2),
                            cond_0_1_0_1_2_3_4_5_6,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6):
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6,
                                lambda x0: x0,
                                tmp_0_0_1_2,
                                ...,
                                x0=x0,
                            )

                        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5,
                            lambda cond_0_1_2_3_4_5, r_return: (
                                (cond_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_1_2_3_4_5,
                            ...,
                            cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                            r_return=r_return,
                        )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda tmp_0_0_1_2: tmp_0_0_1_2,
                        out,
                        ...,
                        tmp_0_0_1_2=tmp_0_0_1_2,
                    )
                    if True:  # scope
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

    if True:  # scope
        cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = utils._cast_bool(
            xp,
            (
                (utils._view_float64_as_uint64(xp, ty))
                << (xp.full((), 1, dtype=xp.uint64, device=device))
            )
            >= (xp.full((), 18437736874454810624, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            if True:  # scope
                cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda tx: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, tx))
                            << (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        > (
                            xp.full(
                                (), 18437736874454810624, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_0_1_2_3,
                    ...,
                    tx=tx,
                )
                if xp.any(cond_0_0_1_2_3):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda x0, y0: (x0) + (y0),
                            out,
                            ...,
                            x0=x0,
                            y0=y0,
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3,
                                ...,
                            )

                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda cond_0_1_2_3_4_5_6, r_return: (
                        (cond_0_1_2_3_4_5_6) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    cond_0_1_2_3_4_5_6=cond_0_1_2_3_4_5_6,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda ty: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ty))
                            << (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        == (
                            xp.full(
                                (), 18437736874454810624, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_0_1_2_3_4,
                    ...,
                    ty=ty,
                )
                if xp.any(cond_0_0_1_2_3_4):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda tx, ty: utils._cast_bool(
                                xp,
                                (
                                    (
                                        xp.astype(
                                            utils._cast_bool(
                                                xp,
                                                (
                                                    (
                                                        utils._view_float64_as_uint64(
                                                            xp, tx
                                                        )
                                                    )
                                                    << (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                < (
                                                    xp.full(
                                                        (),
                                                        9214364837600034816,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            utils.uint64,
                                        )
                                    )
                                    ^ (
                                        (utils._view_float64_as_uint64(xp, ty))
                                        >> (
                                            xp.full(
                                                (), 63, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                != (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7,
                            ...,
                            tx=tx,
                            ty=ty,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4,
                                lambda cond_0_1_0_1_2_3_4_5_6_7: (
                                    cond_0_1_0_1_2_3_4_5_6_7
                                ),
                                cond_0_1_2_0,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7=cond_0_1_0_1_2_3_4_5_6_7,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (), 0, dtype=xp.float32, device=device
                                        ),
                                        out,
                                        ...,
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
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4,
                                lambda cond_0_1_0_1_2_3_4_5_6_7: (
                                    ~(cond_0_1_0_1_2_3_4_5_6_7)
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7=cond_0_1_0_1_2_3_4_5_6_7,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (),
                                            float("inf"),
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1,
                                            ...,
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

                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda cond_0_1_2_3_4_5_6, r_return: (
                        (cond_0_1_2_3_4_5_6) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    cond_0_1_2_3_4_5_6=cond_0_1_2_3_4_5_6,
                    r_return=r_return,
                )

            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda x0, y0: (x0) + (y0),
                    out,
                    ...,
                    x0=x0,
                    y0=y0,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6,
                        ...,
                    )

    if True:  # scope
        cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = utils._cast_bool(
            xp,
            (utils._view_float64_as_uint64(xp, tx))
            >= (xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            if True:  # scope
                cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda tx: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, tx))
                            << (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        == (
                            xp.full(
                                (), 18437736874454810624, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    tx=tx,
                )
                if xp.any(cond_0_0_1_2_3_4_5):
                    if True:  # scope
                        tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.int32] = (
                            xp.zeros((), dtype=xp.int32, device=device)
                        )
                        tmp_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda y0: isodd(xp, device, y0),
                            tmp_0_0_1_2_3,
                            ...,
                            y0=y0,
                        )
                        if True:  # scope
                            cond_0_1_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5,
                                lambda tmp_0_0_1_2_3: utils._cast_bool(
                                    xp,
                                    (tmp_0_0_1_2_3)
                                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8,
                                ...,
                                tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                            )
                            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                                x0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8,
                                    lambda x0: xp.abs(x0),
                                    x0,
                                    ...,
                                    x0=x0,
                                )

                            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5,
                                lambda cond_0_0_1_2_3_4_5, r_return: (
                                    (cond_0_0_1_2_3_4_5) & (~(r_return))
                                ),
                                cond_0_0_1_2_3_4_5,
                                ...,
                                cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                                r_return=r_return,
                            )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda ty: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float64_as_uint64(xp, ty))
                                    >> (xp.full((), 63, dtype=xp.uint64, device=device))
                                )
                                != (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            ty=ty,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5,
                                lambda cond_0_1_0_1_2_3_4_5_6_7_8_9: (
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9
                                ),
                                cond_0_1_2_0_1_2,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9=cond_0_1_0_1_2_3_4_5_6_7_8_9,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda x0: (
                                            (
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            )
                                            / (x0)
                                        ),
                                        out,
                                        ...,
                                        x0=x0,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2,
                                            ...,
                                        )

                            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5,
                                lambda cond_0_0_1_2_3_4_5, r_return: (
                                    (cond_0_0_1_2_3_4_5) & (~(r_return))
                                ),
                                cond_0_0_1_2_3_4_5,
                                ...,
                                cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5,
                                lambda cond_0_1_0_1_2_3_4_5_6_7_8_9: (
                                    ~(cond_0_1_0_1_2_3_4_5_6_7_8_9)
                                ),
                                cond_0_1_2_0_1_2_3,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9=cond_0_1_0_1_2_3_4_5_6_7_8_9,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda x0: x0,
                                        out,
                                        ...,
                                        x0=x0,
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

                                        cond_0_1_2_0_1_2_3 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2_0_1_2_3,
                                                ...,
                                            )
                                        )

                            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5,
                                lambda cond_0_0_1_2_3_4_5, r_return: (
                                    (cond_0_0_1_2_3_4_5) & (~(r_return))
                                ),
                                cond_0_0_1_2_3_4_5,
                                ...,
                                cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                                r_return=r_return,
                            )

                cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda cond_0_1_2_3_4_5_6_7, r_return: (
                        (cond_0_1_2_3_4_5_6_7) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_1_2_3_4_5_6_7=cond_0_1_2_3_4_5_6_7,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda tx: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, tx))
                            << (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        > (
                            xp.full(
                                (), 18437736874454810624, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_0_1_2_3_4_5_6,
                    ...,
                    tx=tx,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6,
                            lambda x0: (x0) + (x0),
                            out,
                            ...,
                            x0=x0,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6,
                                ...,
                            )

                cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda cond_0_1_2_3_4_5_6_7, r_return: (
                        (cond_0_1_2_3_4_5_6_7) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_1_2_3_4_5_6_7=cond_0_1_2_3_4_5_6_7,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda tx: utils._cast_bool(
                        xp,
                        (utils._view_float64_as_uint64(xp, tx))
                        > (
                            xp.full(
                                (), 9218868437227405312, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_0_1_2_3_4_5_6_7,
                    ...,
                    tx=tx,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7):
                    xsgn = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7,
                        lambda: xp.full((), 1, dtype=xp.int32, device=device),
                        xsgn,
                        ...,
                    )
                    if True:  # scope
                        tmp_0_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.int32
                        ] = xp.zeros((), dtype=xp.int32, device=device)
                        tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7,
                            lambda y0: isint(xp, device, y0),
                            tmp_0_0_1_2_3_4,
                            ...,
                            y0=y0,
                        )
                        tmp_0_1_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        tmp_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7,
                            lambda x: utils._cast_bool(
                                xp,
                                (x)
                                != (xp.full((), 0, dtype=xp.float64, device=device)),
                            ),
                            tmp_0_1_0_1_2_3,
                            ...,
                            x=x,
                        )
                        if True:  # scope
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7,
                                    lambda tmp_0_0_1_2_3_4, tmp_0_1_0_1_2_3: (
                                        (
                                            utils._cast_bool(
                                                xp,
                                                (tmp_0_0_1_2_3_4)
                                                == (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                        & (tmp_0_1_0_1_2_3)
                                    ),
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                    ...,
                                    tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
                                    tmp_0_1_0_1_2_3=tmp_0_1_0_1_2_3,
                                )
                            )
                            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                        lambda x: xp.astype(
                                            ((x) - (x)) / ((x) - (x)), utils.float32
                                        ),
                                        out,
                                        ...,
                                        x=x,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                                ...,
                                            )
                                        )

                            cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7,
                                lambda cond_0_0_1_2_3_4_5_6_7, r_return: (
                                    (cond_0_0_1_2_3_4_5_6_7) & (~(r_return))
                                ),
                                cond_0_0_1_2_3_4_5_6_7,
                                ...,
                                cond_0_0_1_2_3_4_5_6_7=cond_0_0_1_2_3_4_5_6_7,
                                r_return=r_return,
                            )

                cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda cond_0_1_2_3_4_5_6_7, r_return: (
                        (cond_0_1_2_3_4_5_6_7) & (~(r_return))
                    ),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_1_2_3_4_5_6_7=cond_0_1_2_3_4_5_6_7,
                    r_return=r_return,
                )

    if True:  # scope
        cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7_8 = utils._cast_bool(
            xp,
            (
                (utils._view_float64_as_uint64(xp, tx))
                << (xp.full((), 1, dtype=xp.uint64, device=device))
            )
            == (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8):
            if True:  # scope
                cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda ty: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ty))
                            >> (xp.full((), 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8,
                    ...,
                    ty=ty,
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda cond_0_0_1_2_3_4_5_6_7_8: cond_0_0_1_2_3_4_5_6_7_8,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                        cond_0_0_1_2_3_4_5_6_7_8=cond_0_0_1_2_3_4_5_6_7_8,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11):
                        if True:  # scope
                            tmp_0_0_1_2_3_4_5: utils.ShapedArray[
                                Shape, Device, utils.int32
                            ] = xp.zeros((), dtype=xp.int32, device=device)
                            tmp_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                lambda y0: isodd(xp, device, y0),
                                tmp_0_0_1_2_3_4_5,
                                ...,
                                y0=y0,
                            )
                            if True:  # scope
                                cond_0_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                    lambda tmp_0_0_1_2_3_4_5: utils._cast_bool(
                                        xp,
                                        (tmp_0_0_1_2_3_4_5)
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_0_0,
                                    ...,
                                    tmp_0_0_1_2_3_4_5=tmp_0_0_1_2_3_4_5,
                                )
                                if True:  # scope
                                    cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        lambda cond_0_0_0: cond_0_0_0,
                                        cond_0_1_2_0_1_2_3_4,
                                        ...,
                                        cond_0_0_0=cond_0_0_0,
                                    )
                                    if xp.any(cond_0_1_2_0_1_2_3_4):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4,
                                                lambda x0: (
                                                    (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.float32,
                                                            device=device,
                                                        )
                                                    )
                                                    / (
                                                        xp.copysign(
                                                            xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.float32,
                                                                device=device,
                                                            ),
                                                            x0,
                                                        )
                                                    )
                                                ),
                                                out,
                                                ...,
                                                x0=x0,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_0_1_2_3_4,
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

                                                cond_0_1_2_0_1_2_3_4 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0_1_2_3_4,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_0_1_2_3_4,
                                                        ...,
                                                    )
                                                )

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11, r_return: (
                                            (cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11)
                                            & (~(r_return))
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        ...,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11=cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        r_return=r_return,
                                    )

                                if True:  # scope
                                    cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0_1_2_3_4_5 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                            lambda cond_0_0_0: ~(cond_0_0_0),
                                            cond_0_1_2_0_1_2_3_4_5,
                                            ...,
                                            cond_0_0_0=cond_0_0_0,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_0_1_2_3_4_5):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5,
                                                lambda: xp.full(
                                                    (),
                                                    float("inf"),
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                out,
                                                ...,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_0_1_2_3_4_5,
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

                                                cond_0_1_2_0_1_2_3_4_5 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0_1_2_3_4_5,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_0_1_2_3_4_5,
                                                        ...,
                                                    )
                                                )

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11, r_return: (
                                            (cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11)
                                            & (~(r_return))
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        ...,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11=cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        r_return=r_return,
                                    )

                    cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda cond_0_1_2_3_4_5_6_7_8, r_return: (
                            (cond_0_1_2_3_4_5_6_7_8) & (~(r_return))
                        ),
                        cond_0_1_2_3_4_5_6_7_8,
                        ...,
                        cond_0_1_2_3_4_5_6_7_8=cond_0_1_2_3_4_5_6_7_8,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda cond_0_0_1_2_3_4_5_6_7_8: ~(cond_0_0_1_2_3_4_5_6_7_8),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        ...,
                        cond_0_0_1_2_3_4_5_6_7_8=cond_0_0_1_2_3_4_5_6_7_8,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12):
                        if True:  # scope
                            tmp_0_0_1_2_3_4_5_6: utils.ShapedArray[
                                Shape, Device, utils.int32
                            ] = xp.zeros((), dtype=xp.int32, device=device)
                            tmp_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                lambda y0: isodd(xp, device, y0),
                                tmp_0_0_1_2_3_4_5_6,
                                ...,
                                y0=y0,
                            )
                            if True:  # scope
                                cond_0_0_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_0_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                    lambda tmp_0_0_1_2_3_4_5_6: utils._cast_bool(
                                        xp,
                                        (tmp_0_0_1_2_3_4_5_6)
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_0_0_1,
                                    ...,
                                    tmp_0_0_1_2_3_4_5_6=tmp_0_0_1_2_3_4_5_6,
                                )
                                if True:  # scope
                                    cond_0_1_2_0_1_2_3_4_5_6: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0_1_2_3_4_5_6 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                            lambda cond_0_0_0_1: cond_0_0_0_1,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            ...,
                                            cond_0_0_0_1=cond_0_0_0_1,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6,
                                                lambda x0: (
                                                    (
                                                        xp.copysign(
                                                            xp.full(
                                                                (),
                                                                1,
                                                                dtype=xp.float32,
                                                                device=device,
                                                            ),
                                                            x0,
                                                        )
                                                    )
                                                    * (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.float32,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                                out,
                                                ...,
                                                x0=x0,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_0_1_2_3_4_5_6,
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

                                                cond_0_1_2_0_1_2_3_4_5_6 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0_1_2_3_4_5_6,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_0_1_2_3_4_5_6,
                                                        ...,
                                                    )
                                                )

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12, r_return: (
                                            (cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12)
                                            & (~(r_return))
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        ...,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        r_return=r_return,
                                    )

                                if True:  # scope
                                    cond_0_1_2_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0_1_2_3_4_5_6_7 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                            lambda cond_0_0_0_1: ~(cond_0_0_0_1),
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
                                            ...,
                                            cond_0_0_0_1=cond_0_0_0_1,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6_7,
                                                lambda: xp.full(
                                                    (),
                                                    0,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                out,
                                                ...,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_0_1_2_3_4_5_6_7,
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

                                                cond_0_1_2_0_1_2_3_4_5_6_7 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0_1_2_3_4_5_6_7,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_0_1_2_3_4_5_6_7,
                                                        ...,
                                                    )
                                                )

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12, r_return: (
                                            (cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12)
                                            & (~(r_return))
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        ...,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        r_return=r_return,
                                    )

                    cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda cond_0_1_2_3_4_5_6_7_8, r_return: (
                            (cond_0_1_2_3_4_5_6_7_8) & (~(r_return))
                        ),
                        cond_0_1_2_3_4_5_6_7_8,
                        ...,
                        cond_0_1_2_3_4_5_6_7_8=cond_0_1_2_3_4_5_6_7_8,
                        r_return=r_return,
                    )

    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m = (utils._view_float64_as_uint64(xp, tx)) & (
        xp.full((), 4503599627370495, dtype=xp.uint64, device=device)
    )
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (
                (utils._view_float64_as_uint64(xp, tx))
                >> (xp.full((), 52, dtype=xp.uint64, device=device))
            )
            & (xp.full((), 2047, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 1023, dtype=xp.uint64, device=device)),
        utils.int32,
    )
    j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    j = xp.astype(
        ((m) + (xp.full((), 70368744177664, dtype=xp.uint64, device=device)))
        >> (xp.full((), 47, dtype=xp.uint64, device=device)),
        utils.int32,
    )
    k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    k = xp.astype(
        utils._cast_bool(xp, (j) > (xp.full((), 13, dtype=xp.int32, device=device))),
        utils.uint32,
    )
    e = (e) + (k)
    xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xd = utils._view_uint64_as_float64(
        xp, (m) | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device))
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = utils.mul_add_float64(
        xp,
        xd,
        (ix)[xp.astype(j, xp.uint64)],
        xp.full((), -1, dtype=xp.float64, device=device),
    )
    c: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    c = xp.stack(
        [
            xp.full((), 1.4426950408889634, dtype=xp.float64, device=device),
            xp.full((), -0.7213475204444817, dtype=xp.float64, device=device),
            xp.full((), 0.4808983469635712, dtype=xp.float64, device=device),
            xp.full((), -0.36067376022317404, dtype=xp.float64, device=device),
            xp.full((), 0.28853899623008594, dtype=xp.float64, device=device),
            xp.full((), -0.24044915938489397, dtype=xp.float64, device=device),
            xp.full((), 0.20617758474822143, dtype=xp.float64, device=device),
            xp.full((), -0.1804151705675918, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c6 = ((c)[6]) + ((z) * ((c)[7]))
    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c4 = ((c)[4]) + ((z) * ((c)[5]))
    c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2 = ((c)[2]) + ((z) * ((c)[3]))
    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c0 = ((c)[0]) + ((z) * ((c)[1]))
    c0 = (c0) + ((z2) * (c2))
    c4 = (c4) + ((z2) * (c6))
    c0 = (c0) + ((z4) * (c4))
    l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l = ((z) * (c0)) - (((lix)[xp.astype(j, xp.uint64)])[1])
    y = (y) * (xp.full((), 16, dtype=xp.float64, device=device))
    zt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zt = ((xp.astype(e, utils.float64)) - (((lix)[xp.astype(j, xp.uint64)])[0])) * (y)
    z = ((l) * (y)) + (zt)
    if True:  # scope
        cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9 = utils._cast_bool(
            xp, (z) > (xp.full((), 2048, dtype=xp.float64, device=device))
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
            if True:  # scope
                tmp_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.int32] = (
                    xp.zeros((), dtype=xp.int32, device=device)
                )
                tmp_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9,
                    lambda y0: isodd(xp, device, y0),
                    tmp_0_0_1_2_3_4_5_6_7,
                    ...,
                    y0=y0,
                )
                if True:  # scope
                    cond_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda tmp_0_0_1_2_3_4_5_6_7: utils._cast_bool(
                            xp,
                            (tmp_0_0_1_2_3_4_5_6_7)
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9,
                        ...,
                        tmp_0_0_1_2_3_4_5_6_7=tmp_0_0_1_2_3_4_5_6_7,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda cond_0_0_1_2_3_4_5_6_7_8_9: (
                                    cond_0_0_1_2_3_4_5_6_7_8_9
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                ...,
                                cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                    lambda x0: (
                                        (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    170141180000000000000000000000000000000,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                x0,
                                            )
                                        )
                                        * (
                                            xp.full(
                                                (),
                                                170141180000000000000000000000000000000,
                                                dtype=xp.float32,
                                                device=device,
                                            )
                                        )
                                    ),
                                    out,
                                    ...,
                                    x0=x0,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                            ...,
                                        )
                                    )

                        cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9,
                            lambda cond_0_1_2_3_4_5_6_7_8_9, r_return: (
                                (cond_0_1_2_3_4_5_6_7_8_9) & (~(r_return))
                            ),
                            cond_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            cond_0_1_2_3_4_5_6_7_8_9=cond_0_1_2_3_4_5_6_7_8_9,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda cond_0_0_1_2_3_4_5_6_7_8_9: (
                                    ~(cond_0_0_1_2_3_4_5_6_7_8_9)
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                ...,
                                cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                    lambda: xp.full(
                                        (),
                                        float("inf"),
                                        dtype=xp.float32,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                            ...,
                                        )
                                    )

                        cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9,
                            lambda cond_0_1_2_3_4_5_6_7_8_9, r_return: (
                                (cond_0_1_2_3_4_5_6_7_8_9) & (~(r_return))
                            ),
                            cond_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            cond_0_1_2_3_4_5_6_7_8_9=cond_0_1_2_3_4_5_6_7_8_9,
                            r_return=r_return,
                        )

    if True:  # scope
        cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9_10 = utils._cast_bool(
            xp, (z) < (xp.full((), -2400, dtype=xp.float64, device=device))
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
            if True:  # scope
                tmp_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                    Shape, Device, utils.int32
                ] = xp.zeros((), dtype=xp.int32, device=device)
                tmp_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda y0: isodd(xp, device, y0),
                    tmp_0_0_1_2_3_4_5_6_7_8,
                    ...,
                    y0=y0,
                )
                if True:  # scope
                    cond_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda tmp_0_0_1_2_3_4_5_6_7_8: utils._cast_bool(
                            xp,
                            (tmp_0_0_1_2_3_4_5_6_7_8)
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                        tmp_0_0_1_2_3_4_5_6_7_8=tmp_0_0_1_2_3_4_5_6_7_8,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            lambda cond_0_0_1_2_3_4_5_6_7_8_9_10: (
                                cond_0_0_1_2_3_4_5_6_7_8_9_10
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10=cond_0_0_1_2_3_4_5_6_7_8_9_10,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                    lambda x0: (
                                        (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.000000000000000000000000000000000000011754944,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                x0,
                                            )
                                        )
                                        * (
                                            xp.full(
                                                (),
                                                0.000000000000000000000000000000000000011754944,
                                                dtype=xp.float32,
                                                device=device,
                                            )
                                        )
                                    ),
                                    out,
                                    ...,
                                    x0=x0,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                        ...,
                                    )

                        cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            lambda cond_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                (cond_0_1_2_3_4_5_6_7_8_9_10) & (~(r_return))
                            ),
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            ...,
                            cond_0_1_2_3_4_5_6_7_8_9_10=cond_0_1_2_3_4_5_6_7_8_9_10,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            lambda cond_0_0_1_2_3_4_5_6_7_8_9_10: (
                                ~(cond_0_0_1_2_3_4_5_6_7_8_9_10)
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10=cond_0_0_1_2_3_4_5_6_7_8_9_10,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                        ...,
                                    )

                        cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            lambda cond_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                (cond_0_1_2_3_4_5_6_7_8_9_10) & (~(r_return))
                            ),
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            ...,
                            cond_0_1_2_3_4_5_6_7_8_9_10=cond_0_1_2_3_4_5_6_7_8_9_10,
                            r_return=r_return,
                        )

    if True:  # scope
        cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._cast_bool(
            xp,
            (xp.abs(z))
            < (
                xp.full((), 0.000000014901161193847656, dtype=xp.float64, device=device)
            ),
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda z: xp.astype(
                        (xp.full((), 1, dtype=xp.float64, device=device)) + (z),
                        utils.float32,
                    ),
                    out,
                    ...,
                    z=z,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                    )

    ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ia = xp.floor(z)
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = utils.mul_add_float64(xp, l, y, (zt) - (ia))
    ce: utils.ShapedArray[tuple[typing.Literal[6]], Device, utils.float64]
    ce = xp.stack(
        [
            xp.full((), 0.043321698784995886, dtype=xp.float64, device=device),
            xp.full((), 0.0009383847928200837, dtype=xp.float64, device=device),
            xp.full((), 0.000013550807712983854, dtype=xp.float64, device=device),
            xp.full((), 0.00000014676119301623784, dtype=xp.float64, device=device),
            xp.full((), 0.000000001271309415715539, dtype=xp.float64, device=device),
            xp.full((), 0.000000000009382438953978075, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    tb: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.float64]
    tb = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    il: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    il = xp.astype(ia, utils.int64)
    jl: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    jl = (il) & (xp.full((), 15, dtype=xp.int64, device=device))
    el: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    el = (il) - (jl)
    el = (el) >> (xp.full((), 4, dtype=xp.int64, device=device))
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = (tb)[xp.astype(jl, xp.uint64)]
    su: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    su = utils._view_uint64_as_float64(
        xp,
        xp.astype(
            ((el) + (xp.full((), 1023, dtype=xp.int64, device=device)))
            << (xp.full((), 52, dtype=xp.int64, device=device)),
            utils.uint64,
        ),
    )
    s = (s) * (su)
    h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h2 = (h) * (h)
    c0 = ((ce)[0]) + ((h) * ((ce)[1]))
    c2 = ((ce)[2]) + ((h) * ((ce)[3]))
    c4 = ((ce)[4]) + ((h) * ((ce)[5]))
    c0 = (c0) + ((h2) * ((c2) + ((h2) * (c4))))
    w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    w = (s) * (h)
    rr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    rr = (s) + ((w) * (c0))
    off: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    off = xp.full((), 468, dtype=xp.uint64, device=device)
    if True:  # scope
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._cast_bool(
            xp,
            (
                ((utils._view_float64_as_uint64(xp, rr)) + (off))
                & (xp.full((), 268435455, dtype=xp.uint64, device=device))
            )
            <= ((xp.full((), 2, dtype=xp.uint64, device=device)) * (off)),
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
            if True:  # scope
                tmp_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                    Shape, Device, utils.float32
                ] = xp.zeros((), dtype=xp.float32, device=device)
                tmp_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda x0: x0,
                    tmp_0_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    x0=x0,
                )
                tmp_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float32] = (
                    xp.zeros((), dtype=xp.float32, device=device)
                )
                tmp_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda y0: y0,
                    tmp_0_1_0_1_2_3_4,
                    ...,
                    y0=y0,
                )
                tmp_0_0_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda x0, y0: is_exact(xp, device, x0, y0),
                    tmp_0_0_0,
                    ...,
                    x0=x0,
                    y0=y0,
                )
                tmp_0_1_0_0: utils.ShapedArray[
                    Shape, Device, utils.floating_exception
                ] = xp.zeros((), dtype=xp.uint8, device=device)
                tmp_0_1_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda flag: flag,
                    tmp_0_1_0_0,
                    ...,
                    flag=flag,
                )
                tmp_0_0_1_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                tmp_0_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda tmp_0_0_1_0, tmp_0_1_0_0: as_powf_accurate2(
                        xp, device, tmp_0_0_1_0, tmp_0_1_0_0, tmp_0_0_1_0, tmp_0_1_0_0
                    ),
                    tmp_0_0_1_0,
                    ...,
                    tmp_0_0_1_0=tmp_0_0_1_0,
                    tmp_0_1_0_0=tmp_0_1_0_0,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        lambda tmp_0_0_1_0: tmp_0_0_1_0,
                        out,
                        ...,
                        tmp_0_0_1_0=tmp_0_0_1_0,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                            ...,
                        )

    if True:  # scope
        tmp_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        tmp_0_0_1_2_3_4_5_6_7_8_9_10 = utils._cast_bool(
            xp, (xsgn) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_1_2_3 = isodd(xp, device, y0)
        if True:  # scope
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (tmp_0_0_1_2_3_4_5_6_7_8_9_10) & (
                utils._cast_bool(
                    xp, (tmp_0_1_2_3) != (xp.full((), 0, dtype=xp.int32, device=device))
                )
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                rr = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda rr: -(rr),
                    rr,
                    ...,
                    rr=rr,
                )

    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    res = xp.astype(rr, utils.float32)
    if True:  # scope
        out = res
        return out

    return out
