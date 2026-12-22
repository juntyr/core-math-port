# Correctly rounded hyperbolic tangent function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanh/tanh.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def as_tanh_database[Shape: tuple[int, ...], Device: utils.Device](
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
        tuple[typing.Literal[12], typing.Literal[3]], Device, utils.float64
    ]
    db = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.2090839974007307, dtype=xp.float64, device=device),
                    xp.full((), 0.2060895682174111, dtype=xp.float64, device=device),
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
                    xp.full((), 0.25045124584266104, dtype=xp.float64, device=device),
                    xp.full((), 0.2453427932931634, dtype=xp.float64, device=device),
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
                    xp.full((), 0.2732616759729058, dtype=xp.float64, device=device),
                    xp.full((), 0.2666572131426731, dtype=xp.float64, device=device),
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
                    xp.full((), 0.29014730604948313, dtype=xp.float64, device=device),
                    xp.full((), 0.28227038751434835, dtype=xp.float64, device=device),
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
                    xp.full((), 0.30366226016540027, dtype=xp.float64, device=device),
                    xp.full((), 0.29466049539433053, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000001232595164407831,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.31632581559201983, dtype=xp.float64, device=device),
                    xp.full((), 0.3061809362935471, dtype=xp.float64, device=device),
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
                    xp.full((), 0.461477120447514, dtype=xp.float64, device=device),
                    xp.full((), 0.43128734008648434, dtype=xp.float64, device=device),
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
                    xp.full((), 0.47467676321215935, dtype=xp.float64, device=device),
                    xp.full((), 0.44197029676395017, dtype=xp.float64, device=device),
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
                    xp.full((), 0.503783454716579, dtype=xp.float64, device=device),
                    xp.full((), 0.4650874392328906, dtype=xp.float64, device=device),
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
                    xp.full((), 0.5312951816943817, dtype=xp.float64, device=device),
                    xp.full((), 0.4863705116640336, dtype=xp.float64, device=device),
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
                    xp.full((), 0.6013177353473791, dtype=xp.float64, device=device),
                    xp.full((), 0.5379865745157587, dtype=xp.float64, device=device),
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
                    xp.full((), 0.6444266668744435, dtype=xp.float64, device=device),
                    xp.full((), 0.5679060815628252, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000004930380657631324,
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
    b = xp.full((), 11, dtype=xp.int32, device=device)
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
    plh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    plh = (xl) * (ch)
    phl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    phl = (xh) * (cl)
    phh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    phh = (xh) * (ch)
    phh_rest: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    phh_rest = utils.mul_add_float64(xp, xh, ch, -(phh))
    phh_rest = (phh_rest) + ((phl) + (plh))
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = fasttwosum(xp, device, phh, phh_rest, l)
        if True:  # scope
            out = tmp
            return out

    return out


def mulddd_acc[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    c = xp.asarray(c, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    pl = (xl) * (c)
    ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ph = (xh) * (c)
    ph_rest: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ph_rest = utils.mul_add_float64(xp, xh, c, -(ph))
    ph_rest = (ph_rest) + (pl)
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = fasttwosum(xp, device, ph, ph_rest, l)
        if True:  # scope
            out = tmp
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
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_t = [t]
            tmp = fasttwosum(
                xp,
                device,
                utils._index_flat(
                    xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                ),
                l[0],
                e_t,
            )
            t = e_t[0]

        ch = tmp

    cl = (t) + (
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
                    tmp_0_1 = muldd_acc(xp, device, xh, xl, ch, cl, l_cl)
                    cl = l_cl[0]

                ch = tmp_0_1

            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_tl = [tl]
                    tmp_0_0 = fasttwosum(
                        xp,
                        device,
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                        ),
                        ch,
                        e_tl,
                    )
                    tl = e_tl[0]

                th = tmp_0_0

            ch = th
            cl = (
                (cl)
                + (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                    )
                )
            ) + (tl)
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
            tmp_0 = muldd_acc(xp, device, dxh, dxl, fh, fl, l_fl_0)
            fl = l_fl_0[0]

        fh = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1 = [fl]
            tmp_0_1 = muldd_acc(xp, device, th, tl, fh, fl, l_fl_0_1)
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


def as_tanh_zero[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch: utils.ShapedArray[
        tuple[typing.Literal[9], typing.Literal[2]], Device, utils.float64
    ]
    ch = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), -0.3333333333333333, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018503717077079184,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13333333333333333, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000018503716978873156,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.05396825396825397, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000002555280216203743,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021869488536155203, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000017506565827004166,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.008863235529902196, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000774871507811202,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0035921280365724616, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000390923225015485,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0014558343870500075, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000004528021102697416,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005900274408832999, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000050907881059533396,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00023912911212249058, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000011938491442160294,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    cl: utils.ShapedArray[tuple[typing.Literal[5]], Device, utils.float64]
    cl = xp.stack(
        [
            xp.full((), 0.00009691532755754035, dtype=xp.float64, device=device),
            xp.full((), -0.00003927741240271311, dtype=xp.float64, device=device),
            xp.full((), 0.00001590775186439605, dtype=xp.float64, device=device),
            xp.full((), -0.000006360840639260085, dtype=xp.float64, device=device),
            xp.full((), 0.0000021673633623487625, dtype=xp.float64, device=device),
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
        (utils._index_flat(xp, cl, 0))
        + (
            (x2)
            * (
                (utils._index_flat(xp, cl, 1))
                + (
                    (x2)
                    * (
                        (utils._index_flat(xp, cl, 2))
                        + (
                            (x2)
                            * (
                                (utils._index_flat(xp, cl, 3))
                                + ((x2) * (utils._index_flat(xp, cl, 4)))
                            )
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
                xp.full((), 9, dtype=xp.int32, device=device),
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
            tmp_0 = mulddd_acc(xp, device, y1, y2, x, l_y2_0)
            y2 = l_y2_0[0]

        y1 = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_y2_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_y2_0_1 = [y2]
            tmp_0_1 = muldd_acc(xp, device, y1, y2, x2, x2l, l_y2_0_1)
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
                lambda t: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, t))
                        & (xp.full((), 1048575, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0,
                ...,
                t=t,
            )
            if xp.any(cond_0):
                w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                w = utils._apply_where_with_out(
                    xp, cond_0, lambda y2: y2, w, ..., y2=y2
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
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
                        cond_0_1,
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
                            lambda cond_0_1: cond_0_1,
                            cond_0_1_2,
                            ...,
                            cond_0_1=cond_0_1,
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
                            lambda cond_0_1: ~(cond_0_1),
                            cond_0_1_2_0,
                            ...,
                            cond_0_1=cond_0_1,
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

                y1 = utils._apply_where_with_out(xp, cond_0, lambda t: t, y1, ..., t=t)
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (xp.abs(x))
                            == (
                                xp.full(
                                    (),
                                    0.2090839974007307,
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
                            tmp_0_0_1: utils.ShapedArray[
                                Shape, Device, utils.float64
                            ] = xp.zeros((), dtype=xp.float64, device=device)
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda x, y0, y1: as_tanh_database(
                                    xp, device, x, (y0) + (y1)
                                ),
                                tmp_0_0_1,
                                ...,
                                x=x,
                                y0=y0,
                                y1=y1,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda tmp_0_0_1: tmp_0_0_1,
                                    out,
                                    ...,
                                    tmp_0_0_1=tmp_0_0_1,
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
                xp, cond, lambda y0, y1: (y0) + (y1), out, ..., y0=y0, y1=y1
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


def tanh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded hyperbolic tangent function for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = tanh_impl(xp, device, x)
    return out


def tanh_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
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
                    >= (
                        xp.full((), 4626058566311021002, dtype=xp.uint64, device=device)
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
                            > (
                                xp.full(
                                    (),
                                    9218868437227405312,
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
                                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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

                f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x: xp.copysign(
                        xp.full((), 1, dtype=xp.float64, device=device), x
                    ),
                    f,
                    ...,
                    x=x,
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda aix: utils._cast_bool(
                            xp,
                            (aix)
                            == (
                                xp.full(
                                    (),
                                    9218868437227405312,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        aix=aix,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda f: f, out, ..., f=f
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

                df: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                df = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x: xp.copysign(
                        xp.full(
                            (),
                            0.000000000000000027755575615628914,
                            dtype=xp.float64,
                            device=device,
                        ),
                        x,
                    ),
                    df,
                    ...,
                    x=x,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda f, df: (f) - (df), out, ..., f=f, df=df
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), -11818.557774962388, dtype=xp.float64, device=device),
            s,
            ...,
        )
        v0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda ax, s: utils.mul_add_float64(
                xp, ax, s, xp.full((), 50331648.5, dtype=xp.float64, device=device)
            ),
            v0,
            ...,
            ax=ax,
            s=s,
        )
        jt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        jt = utils._apply_where_with_out(xp, cond, lambda v0: v0, jt, ..., v0=v0)
        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(xp, cond, lambda v0: v0, v, ..., v0=v0)
        tt: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        tt = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), 18446744073575333888, dtype=xp.uint64, device=device),
            tt,
            ...,
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda v, tt: utils._view_uint64_as_float64(
                xp, (utils._view_float64_as_uint64(xp, v)) & (tt)
            ),
            v,
            ...,
            v=v,
            tt=tt,
        )
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(
            xp,
            cond,
            lambda v: (v) - (xp.full((), 50331648, dtype=xp.float64, device=device)),
            t,
            ...,
            v=v,
        )
        i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, jt))
                    >> (xp.full((), 27, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 63, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            i1,
            ...,
            jt=jt,
        )
        i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, jt))
                    >> (xp.full((), 33, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 63, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            i0,
            ...,
            jt=jt,
        )
        ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ie = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: (
                (
                    xp.astype(
                        (utils._view_float64_as_uint64(xp, jt))
                        << (xp.full((), 13, dtype=xp.uint64, device=device)),
                        xp.int64,
                    )
                )
                >> (xp.full((), 52, dtype=xp.int64, device=device))
            ),
            ie,
            ...,
            jt=jt,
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
                        (xp.full((), 1023, dtype=xp.int64, device=device)) + (ie),
                        xp.uint64,
                    )
                )
                << (xp.full((), 52, dtype=xp.uint64, device=device)),
            ),
            sp,
            ...,
            ie=ie,
        )
        ch: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
        ch = xp.stack(
            [
                xp.full((), 2, dtype=xp.float64, device=device),
                xp.full((), 2, dtype=xp.float64, device=device),
                xp.full((), 1.3333333339299427, dtype=xp.float64, device=device),
                xp.full((), 0.6666666664683292, dtype=xp.float64, device=device),
            ],
            axis=0,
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
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        th = utils._apply_where_with_out(
            xp, cond, lambda t0h, t1h: (t0h) * (t1h), th, ..., t0h=t0h, t1h=t1h
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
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
                    < (
                        xp.full((), 4615475797513820176, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0,
                ...,
                aix=aix,
            )
            if True:  # scope
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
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
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda aix: utils._cast_bool(
                                xp,
                                (aix)
                                < (
                                    xp.full(
                                        (),
                                        4598175219545276416,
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
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda aix: utils._cast_bool(
                                        xp,
                                        (aix)
                                        <= (
                                            xp.full(
                                                (),
                                                4489265212858409599,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    aix=aix,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        cond_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda aix: utils._cast_bool(
                                                xp,
                                                (aix)
                                                == (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2_3_4,
                                            ...,
                                            aix=aix,
                                        )
                                        if xp.any(cond_0_1_2_3_4):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4,
                                                    lambda x: x,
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

                                    res: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    res = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3,
                                        lambda x: utils.mul_add_float64(
                                            xp,
                                            x,
                                            xp.full(
                                                (),
                                                -0.000000000000000027755575615628914,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            x,
                                        ),
                                        res,
                                        ...,
                                        x=x,
                                    )
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda res: res,
                                            out,
                                            ...,
                                            res=res,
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

                            c: utils.ShapedArray[
                                tuple[typing.Literal[8]], Device, utils.float64
                            ]
                            c = xp.stack(
                                [
                                    xp.full(
                                        (),
                                        -0.3333333333333333,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.13333333333332006,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.053968253965448285,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.021869488267393555,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.008863221769815069,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.003591725367929998,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.001449063961717272,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.0005287354884097332,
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
                                xp, cond_0_1_2, lambda x: (x) * (x), x2, ..., x=x
                            )
                            x3: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            x3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda x2, x: (x2) * (x),
                                x3,
                                ...,
                                x2=x2,
                                x=x,
                            )
                            x4: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            x4 = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda x2: (x2) * (x2), x4, ..., x2=x2
                            )
                            x8: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            x8 = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda x4: (x4) * (x4), x8, ..., x4=x4
                            )
                            p1: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            p1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda c, x2, x4: (
                                    (
                                        (utils._index_flat(xp, c, 4))
                                        + ((x2) * (utils._index_flat(xp, c, 5)))
                                    )
                                    + (
                                        (x4)
                                        * (
                                            (utils._index_flat(xp, c, 6))
                                            + ((x2) * (utils._index_flat(xp, c, 7)))
                                        )
                                    )
                                ),
                                p1,
                                ...,
                                c=c,
                                x2=x2,
                                x4=x4,
                            )
                            p0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            p0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda c, x2, x4: (
                                    (
                                        (utils._index_flat(xp, c, 0))
                                        + ((x2) * (utils._index_flat(xp, c, 1)))
                                    )
                                    + (
                                        (x4)
                                        * (
                                            (utils._index_flat(xp, c, 2))
                                            + ((x2) * (utils._index_flat(xp, c, 3)))
                                        )
                                    )
                                ),
                                p0,
                                ...,
                                c=c,
                                x2=x2,
                                x4=x4,
                            )
                            p0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda p0, x8, p1: (p0) + ((x8) * (p1)),
                                p0,
                                ...,
                                p0=p0,
                                x8=x8,
                                p1=p1,
                            )
                            p0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda p0, x3: (p0) * (x3),
                                p0,
                                ...,
                                p0=p0,
                                x3=x3,
                            )
                            rl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            rh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            if True:  # scope
                                tmp: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    e_rl: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_rl = [rl]
                                    tmp = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda x, p0, e_rl: fasttwosum(
                                            xp, device, x, p0, e_rl
                                        ),
                                        tmp,
                                        ...,
                                        x=x,
                                        p0=p0,
                                        e_rl=e_rl,
                                    )
                                    rl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda e_rl: e_rl[0],
                                        rl,
                                        ...,
                                        e_rl=e_rl,
                                    )

                                rh = utils._apply_where_with_out(
                                    xp, cond_0_1_2, lambda tmp: tmp, rh, ..., tmp=tmp
                                )

                            e: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            e = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda x3: (
                                    (x3)
                                    * (
                                        xp.full(
                                            (),
                                            0.0000000000000003885780586188048,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                ),
                                e,
                                ...,
                                x3=x3,
                            )
                            lb: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            lb = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda rh, rl, e: (rh) + ((rl) - (e)),
                                lb,
                                ...,
                                rh=rh,
                                rl=rl,
                                e=e,
                            )
                            ub: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ub = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda rh, rl, e: (rh) + ((rl) + (e)),
                                ub,
                                ...,
                                rh=rh,
                                rl=rl,
                                e=e,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                                    cond_0_1_2_3_0,
                                    ...,
                                    lb=lb,
                                    ub=ub,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda lb: lb,
                                            out,
                                            ...,
                                            lb=lb,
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
                                tmp_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda x: as_tanh_zero(xp, device, x),
                                    tmp_0,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda tmp_0: tmp_0,
                                        out,
                                        ...,
                                        tmp_0=tmp_0,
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

                    t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t0l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda t0, i0: utils._index_flat(
                            xp, utils._index_flat(xp, t0, xp.astype(i0, xp.uint64)), 0
                        ),
                        t0l,
                        ...,
                        t0=t0,
                        i0=i0,
                    )
                    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t1l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda t1, i1: utils._index_flat(
                            xp, utils._index_flat(xp, t1, xp.astype(i1, xp.uint64)), 0
                        ),
                        t1l,
                        ...,
                        t1=t1,
                        i1=i1,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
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
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda th, sp: (th) * (sp),
                        th,
                        ...,
                        th=th,
                        sp=sp,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda tl, sp: (tl) * (sp),
                        tl,
                        ...,
                        tl=tl,
                        sp=sp,
                    )
                    l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda: xp.full(
                            (), -0.00008461269294457452, dtype=xp.float64, device=device
                        ),
                        l2h,
                        ...,
                    )
                    l2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda: xp.full(
                            (),
                            -0.000000000000005128070157081402,
                            dtype=xp.float64,
                            device=device,
                        ),
                        l2l,
                        ...,
                    )
                    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda l2h, t, ax, l2l: (((l2h) * (t)) - (ax)) - ((l2l) * (t)),
                        dx,
                        ...,
                        l2h=l2h,
                        t=t,
                        ax=ax,
                        l2l=l2l,
                    )
                    dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx2 = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda dx: (dx) * (dx), dx2, ..., dx=dx
                    )
                    p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    p = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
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
                        p,
                        ...,
                        dx=dx,
                        ch=ch,
                        dx2=dx2,
                    )
                    rh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rh_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda th: th, rh_0, ..., th=th
                    )
                    rl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda tl, rh_0, p: (tl) + ((rh_0) * (p)),
                        rl_0,
                        ...,
                        tl=tl,
                        rh_0=rh_0,
                        p=p,
                    )
                    if True:  # scope
                        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_rl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_rl_0 = [rl_0]
                            tmp_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda rh_0, rl_0, e_rl_0: fasttwosum(
                                    xp, device, rh_0, rl_0, e_rl_0
                                ),
                                tmp_0_1,
                                ...,
                                rh_0=rh_0,
                                rl_0=rl_0,
                                e_rl_0=e_rl_0,
                            )
                            rl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_rl_0: e_rl_0[0],
                                rl_0,
                                ...,
                                e_rl_0=e_rl_0,
                            )

                        rh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_1: tmp_0_1,
                            rh_0,
                            ...,
                            tmp_0_1=tmp_0_1,
                        )

                    ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ph = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda rh_0: rh_0, ph, ..., rh_0=rh_0
                    )
                    pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    pl = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda rl_0: rl_0, pl, ..., rl_0=rl_0
                    )
                    qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    qh = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda rh_0: rh_0, qh, ..., rh_0=rh_0
                    )
                    ql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ql = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda rl_0: rl_0, ql, ..., rl_0=rl_0
                    )
                    qd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_qd: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_qd = [qd]
                            tmp_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda qh, e_qd: fasttwosum(
                                    xp,
                                    device,
                                    xp.full((), 1, dtype=xp.float64, device=device),
                                    qh,
                                    e_qd,
                                ),
                                tmp_0_0,
                                ...,
                                qh=qh,
                                e_qd=e_qd,
                            )
                            qd = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_qd: e_qd[0],
                                qd,
                                ...,
                                e_qd=e_qd,
                            )

                        qh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_0: tmp_0_0,
                            qh,
                            ...,
                            tmp_0_0=tmp_0_0,
                        )

                    ql = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda ql, qd: (ql) + (qd),
                        ql,
                        ...,
                        ql=ql,
                        qd=qd,
                    )
                    rqh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rqh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda qh: (
                            (xp.full((), 1, dtype=xp.float64, device=device)) / (qh)
                        ),
                        rqh,
                        ...,
                        qh=qh,
                    )
                    rql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rql = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda ql, rqh, qh: (
                            (
                                ((ql) * (rqh))
                                + (
                                    utils.mul_add_float64(
                                        xp,
                                        rqh,
                                        qh,
                                        xp.full(
                                            (), -1, dtype=xp.float64, device=device
                                        ),
                                    )
                                )
                            )
                            * (-(rqh))
                        ),
                        rql,
                        ...,
                        ql=ql,
                        rqh=rqh,
                        qh=qh,
                    )
                    if True:  # scope
                        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_pl = [pl]
                            tmp_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda ph, pl, rqh, rql, l_pl: muldd_acc(
                                    xp, device, ph, pl, rqh, rql, l_pl
                                ),
                                tmp_0_1_2,
                                ...,
                                ph=ph,
                                pl=pl,
                                rqh=rqh,
                                rql=rql,
                                l_pl=l_pl,
                            )
                            pl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda l_pl: l_pl[0],
                                pl,
                                ...,
                                l_pl=l_pl,
                            )

                        ph = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_1_2: tmp_0_1_2,
                            ph,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
                        )

                    e_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    e_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rh_0: (
                            (rh_0)
                            * (
                                xp.full(
                                    (),
                                    0.0000000000000000002278518628114068,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        ),
                        e_0,
                        ...,
                        rh_0=rh_0,
                    )
                    if True:  # scope
                        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_rl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_rl_0_1 = [rl_0]
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda ph, e_rl_0_1: fasttwosub(
                                    xp,
                                    device,
                                    xp.full((), 0.5, dtype=xp.float64, device=device),
                                    ph,
                                    e_rl_0_1,
                                ),
                                tmp_0_0_1,
                                ...,
                                ph=ph,
                                e_rl_0_1=e_rl_0_1,
                            )
                            rl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_rl_0_1: e_rl_0_1[0],
                                rl_0,
                                ...,
                                e_rl_0_1=e_rl_0_1,
                            )

                        rh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_0_1: tmp_0_0_1,
                            rh_0,
                            ...,
                            tmp_0_0_1=tmp_0_0_1,
                        )

                    rl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rl_0, pl: (rl_0) - (pl),
                        rl_0,
                        ...,
                        rl_0=rl_0,
                        pl=pl,
                    )
                    rh_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rh_0, x: (
                            (rh_0)
                            * (
                                xp.copysign(
                                    xp.full((), 2, dtype=xp.float64, device=device), x
                                )
                            )
                        ),
                        rh_0,
                        ...,
                        rh_0=rh_0,
                        x=x,
                    )
                    rl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rl_0, x: (
                            (rl_0)
                            * (
                                xp.copysign(
                                    xp.full((), 2, dtype=xp.float64, device=device), x
                                )
                            )
                        ),
                        rl_0,
                        ...,
                        rl_0=rl_0,
                        x=x,
                    )
                    lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rh_0, rl_0, e_0: (rh_0) + ((rl_0) - (e_0)),
                        lb_0,
                        ...,
                        rh_0=rh_0,
                        rl_0=rl_0,
                        e_0=e_0,
                    )
                    ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rh_0, rl_0, e_0: (rh_0) + ((rl_0) + (e_0)),
                        ub_0,
                        ...,
                        rh_0=rh_0,
                        rl_0=rl_0,
                        e_0=e_0,
                    )
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda lb_0, ub_0: utils._cast_bool(xp, (lb_0) == (ub_0)),
                            cond_0_1_2_0,
                            ...,
                            lb_0=lb_0,
                            ub_0=ub_0,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda lb_0: lb_0,
                                    out,
                                    ...,
                                    lb_0=lb_0,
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

            if True:  # scope
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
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
                    l2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda: xp.full(
                            (), -0.00008461269293944645, dtype=xp.float64, device=device
                        ),
                        l2,
                        ...,
                    )
                    dx_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda l2, t, ax: utils.mul_add_float64(xp, l2, t, -(ax)),
                        dx_0,
                        ...,
                        l2=l2,
                        t=t,
                        ax=ax,
                    )
                    dx2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda dx_0: (dx_0) * (dx_0),
                        dx2_0,
                        ...,
                        dx_0=dx_0,
                    )
                    p_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    p_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda dx_0, ch, dx2_0: (
                            (dx_0)
                            * (
                                (
                                    (utils._index_flat(xp, ch, 0))
                                    + ((dx_0) * (utils._index_flat(xp, ch, 1)))
                                )
                                + (
                                    (dx2_0)
                                    * (
                                        (utils._index_flat(xp, ch, 2))
                                        + ((dx_0) * (utils._index_flat(xp, ch, 3)))
                                    )
                                )
                            )
                        ),
                        p_0,
                        ...,
                        dx_0=dx_0,
                        ch=ch,
                        dx2_0=dx2_0,
                    )
                    rh_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rh_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda th, sp: (th) * (sp),
                        rh_0_1,
                        ...,
                        th=th,
                        sp=sp,
                    )
                    rh_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh_0_1, p_0, ax: (
                            (rh_0_1)
                            + (
                                (
                                    (p_0)
                                    + (
                                        (
                                            xp.full(
                                                (),
                                                0.00000000000000006591949208711867,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (ax)
                                    )
                                )
                                * (rh_0_1)
                            )
                        ),
                        rh_0_1,
                        ...,
                        rh_0_1=rh_0_1,
                        p_0=p_0,
                        ax=ax,
                    )
                    e_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    e_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh_0_1: (
                            (rh_0_1)
                            * (
                                xp.full(
                                    (),
                                    0.000000000000001887379141862766,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        ),
                        e_0_1,
                        ...,
                        rh_0_1=rh_0_1,
                    )
                    rh_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh_0_1: (
                            (
                                (xp.full((), 2, dtype=xp.float64, device=device))
                                * (rh_0_1)
                            )
                            / (
                                (xp.full((), 1, dtype=xp.float64, device=device))
                                + (rh_0_1)
                            )
                        ),
                        rh_0_1,
                        ...,
                        rh_0_1=rh_0_1,
                    )
                    one: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    one = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda x: xp.copysign(
                            xp.full((), 1, dtype=xp.float64, device=device), x
                        ),
                        one,
                        ...,
                        x=x,
                    )
                    rh_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda rh_0_1, x: xp.copysign(rh_0_1, x),
                        rh_0_1,
                        ...,
                        rh_0_1=rh_0_1,
                        x=x,
                    )
                    lb_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda one, rh_0_1, e_0_1: (one) - ((rh_0_1) + (e_0_1)),
                        lb_0_1,
                        ...,
                        one=one,
                        rh_0_1=rh_0_1,
                        e_0_1=e_0_1,
                    )
                    ub_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda one, rh_0_1, e_0_1: (one) - ((rh_0_1) - (e_0_1)),
                        ub_0_1,
                        ...,
                        one=one,
                        rh_0_1=rh_0_1,
                        e_0_1=e_0_1,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda lb_0_1, ub_0_1: utils._cast_bool(
                                xp, (lb_0_1) == (ub_0_1)
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            lb_0_1=lb_0_1,
                            ub_0_1=ub_0_1,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda lb_0_1: lb_0_1,
                                    out,
                                    ...,
                                    lb_0_1=lb_0_1,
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

                    t0l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t0l_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda t0, i0: utils._index_flat(
                            xp, utils._index_flat(xp, t0, xp.astype(i0, xp.uint64)), 0
                        ),
                        t0l_0,
                        ...,
                        t0=t0,
                        i0=i0,
                    )
                    t1l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t1l_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda t1, i1: utils._index_flat(
                            xp, utils._index_flat(xp, t1, xp.astype(i1, xp.uint64)), 0
                        ),
                        t1l_0,
                        ...,
                        t1=t1,
                        i1=i1,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda t0h, t1l_0, t1h, t0l_0, th: (
                            (((t0h) * (t1l_0)) + ((t1h) * (t0l_0)))
                            + (utils.mul_add_float64(xp, t0h, t1h, -(th)))
                        ),
                        tl,
                        ...,
                        t0h=t0h,
                        t1l_0=t1l_0,
                        t1h=t1h,
                        t0l_0=t0l_0,
                        th=th,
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

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

        rl_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rh_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_rl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_rl = [rl_0_1]
                tmp_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ax, t, th, tl, l_rl: as_exp_accurate(
                        xp,
                        device,
                        (xp.full((), -2, dtype=xp.float64, device=device)) * (ax),
                        t,
                        th,
                        tl,
                        l_rl,
                    ),
                    tmp_0_1_2_3,
                    ...,
                    ax=ax,
                    t=t,
                    th=th,
                    tl=tl,
                    l_rl=l_rl,
                )
                rl_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda l_rl: l_rl[0], rl_0_1, ..., l_rl=l_rl
                )

            rh_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3: tmp_0_1_2_3,
                rh_0_1_2,
                ...,
                tmp_0_1_2_3=tmp_0_1_2_3,
            )

        qd_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        qh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_qd_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_qd_0 = [qd_0]
                tmp_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda rh_0_1_2, e_qd_0: fasttwosum(
                        xp,
                        device,
                        xp.full((), 1, dtype=xp.float64, device=device),
                        rh_0_1_2,
                        e_qd_0,
                    ),
                    tmp_0_0_1_2,
                    ...,
                    rh_0_1_2=rh_0_1_2,
                    e_qd_0=e_qd_0,
                )
                qd_0 = utils._apply_where_with_out(
                    xp, cond, lambda e_qd_0: e_qd_0[0], qd_0, ..., e_qd_0=e_qd_0
                )

            qh_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_0_1_2: tmp_0_0_1_2,
                qh_0,
                ...,
                tmp_0_0_1_2=tmp_0_0_1_2,
            )

        ql_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ql_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda rl_0_1, qd_0: (rl_0_1) + (qd_0),
            ql_0,
            ...,
            rl_0_1=rl_0_1,
            qd_0=qd_0,
        )
        if True:  # scope
            tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_ql = [ql_0]
                tmp_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda qh_0, ql_0, e_ql: fasttwosum(xp, device, qh_0, ql_0, e_ql),
                    tmp_0_1_2_3_4,
                    ...,
                    qh_0=qh_0,
                    ql_0=ql_0,
                    e_ql=e_ql,
                )
                ql_0 = utils._apply_where_with_out(
                    xp, cond, lambda e_ql: e_ql[0], ql_0, ..., e_ql=e_ql
                )

            qh_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                qh_0,
                ...,
                tmp_0_1_2_3_4=tmp_0_1_2_3_4,
            )

        rqh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rqh_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda qh_0: (xp.full((), 1, dtype=xp.float64, device=device)) / (qh_0),
            rqh_0,
            ...,
            qh_0=qh_0,
        )
        rql_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rql_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda ql_0, rqh_0, qh_0: (
                (
                    ((ql_0) * (rqh_0))
                    + (
                        utils.mul_add_float64(
                            xp,
                            rqh_0,
                            qh_0,
                            xp.full((), -1, dtype=xp.float64, device=device),
                        )
                    )
                )
                * (-(rqh_0))
            ),
            rql_0,
            ...,
            ql_0=ql_0,
            rqh_0=rqh_0,
            qh_0=qh_0,
        )
        pl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ph_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_pl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_pl_0 = [pl_0]
                tmp_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda rh_0_1_2, rl_0_1, rqh_0, rql_0, l_pl_0: muldd_acc(
                        xp, device, rh_0_1_2, rl_0_1, rqh_0, rql_0, l_pl_0
                    ),
                    tmp_0_0_1_2_3,
                    ...,
                    rh_0_1_2=rh_0_1_2,
                    rl_0_1=rl_0_1,
                    rqh_0=rqh_0,
                    rql_0=rql_0,
                    l_pl_0=l_pl_0,
                )
                pl_0 = utils._apply_where_with_out(
                    xp, cond, lambda l_pl_0: l_pl_0[0], pl_0, ..., l_pl_0=l_pl_0
                )

            ph_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                ph_0,
                ...,
                tmp_0_0_1_2_3=tmp_0_0_1_2_3,
            )

        if True:  # scope
            tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_rl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_rl_0_1_2 = [rl_0_1]
                tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ph_0, e_rl_0_1_2: fasttwosub(
                        xp,
                        device,
                        xp.full((), 0.5, dtype=xp.float64, device=device),
                        ph_0,
                        e_rl_0_1_2,
                    ),
                    tmp_0_1_2_3_4_5,
                    ...,
                    ph_0=ph_0,
                    e_rl_0_1_2=e_rl_0_1_2,
                )
                rl_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda e_rl_0_1_2: e_rl_0_1_2[0],
                    rl_0_1,
                    ...,
                    e_rl_0_1_2=e_rl_0_1_2,
                )

            rh_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                rh_0_1_2,
                ...,
                tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
            )

        rl_0_1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda rl_0_1, pl_0: (rl_0_1) - (pl_0),
            rl_0_1,
            ...,
            rl_0_1=rl_0_1,
            pl_0=pl_0,
        )
        if True:  # scope
            tmp_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_rl_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_rl_0_1_2_3 = [rl_0_1]
                tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda rh_0_1_2, rl_0_1, e_rl_0_1_2_3: fasttwosum(
                        xp, device, rh_0_1_2, rl_0_1, e_rl_0_1_2_3
                    ),
                    tmp_0_0_1_2_3_4,
                    ...,
                    rh_0_1_2=rh_0_1_2,
                    rl_0_1=rl_0_1,
                    e_rl_0_1_2_3=e_rl_0_1_2_3,
                )
                rl_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda e_rl_0_1_2_3: e_rl_0_1_2_3[0],
                    rl_0_1,
                    ...,
                    e_rl_0_1_2_3=e_rl_0_1_2_3,
                )

            rh_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_0_1_2_3_4: tmp_0_0_1_2_3_4,
                rh_0_1_2,
                ...,
                tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
            )

        res_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        res_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, rh_0_1_2, rl_0_1: (
                (
                    (xp.copysign(xp.full((), 2, dtype=xp.float64, device=device), x))
                    * (rh_0_1_2)
                )
                + (
                    (xp.copysign(xp.full((), 2, dtype=xp.float64, device=device), x))
                    * (rl_0_1)
                )
            ),
            res_0,
            ...,
            x=x,
            rh_0_1_2=rh_0_1_2,
            rl_0_1=rl_0_1,
        )
        lu: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        lu = utils._apply_where_with_out(
            xp, cond, lambda rl_0_1: rl_0_1, lu, ..., rl_0_1=rl_0_1
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lu: utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, lu))
                            + (xp.full((), 32, dtype=xp.uint64, device=device))
                        )
                        & (xp.full((), 1048575, dtype=xp.uint64, device=device))
                    )
                    < (xp.full((), 65, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                lu=lu,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    tmp_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x, res_0: as_tanh_database(xp, device, x, res_0),
                        tmp_0_1_2_3_4_5_6,
                        ...,
                        x=x,
                        res_0=res_0,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                            out,
                            ...,
                            tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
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
                xp, cond, lambda res_0: res_0, out, ..., res_0=res_0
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
