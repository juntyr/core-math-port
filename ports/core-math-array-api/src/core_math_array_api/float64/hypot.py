# Correctly-rounded Euclidean distance function (hypot) for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/a0fce681ad2f73dcf4876a375ada09e0519dbf70/src/binary64/hypot/hypot.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def get_flags[Shape: tuple[int, ...], Device: utils.Device](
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


def set_flags[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    flag: utils.floating_exception,
) -> None:
    pass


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


def as_hypot_denorm[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    a: utils.ShapedArray[Shape, Device, utils.uint64],
    b: utils.ShapedArray[Shape, Device, utils.uint64],
    flag: utils.floating_exception,
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    af: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    af = xp.astype(xp.astype(a, xp.int64), xp.float64)
    bf: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    bf = xp.astype(xp.astype(b, xp.int64), xp.float64)
    underflow: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    underflow = xp.full((), 0, dtype=xp.int32, device=device)
    a = (a) << (xp.full((), 1, dtype=xp.uint64, device=device))
    b = (b) << (xp.full((), 1, dtype=xp.uint64, device=device))
    rm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    rm = xp.astype(xp.sqrt(((af) * (af)) + ((bf) * (bf))), xp.uint64)
    tm: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    tm = xp.astype((rm) << (xp.full((), 1, dtype=xp.uint64, device=device)), xp.int64)
    D: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    D = xp.astype(
        (((a) * (a)) + ((b) * (b)))
        - ((xp.astype(tm, xp.uint64)) * (xp.astype(tm, xp.uint64))),
        xp.int64,
    )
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
                cond = utils._cast_bool(
                    xp, (D) <= ((xp.full((), 2, dtype=xp.int64, device=device)) * (tm))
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond,
                            ...,
                        )

            D = (D) - (
                ((xp.full((), 2, dtype=xp.int64, device=device)) * (tm))
                + (xp.full((), 1, dtype=xp.int64, device=device))
            )
            tm = (tm) + (xp.full((), 1, dtype=xp.int64, device=device))
            if xp.all(r_break):
                break

    if True:  # scope
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        break_0 = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._cast_bool(
                    xp, (D) >= (xp.full((), 0, dtype=xp.int64, device=device))
                )
                if xp.any(cond_0):
                    if True:  # scope
                        break_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            break_0,
                            ...,
                        )
                        if xp.all(break_0):
                            break

                        cond_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0,
                            ...,
                        )

            D = (D) + (
                ((xp.full((), 2, dtype=xp.int64, device=device)) * (tm))
                - (xp.full((), 1, dtype=xp.int64, device=device))
            )
            tm = (tm) - (xp.full((), 1, dtype=xp.int64, device=device))
            if xp.all(break_0):
                break

    if True:  # scope
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp, (D) == (xp.full((), 0, dtype=xp.int64, device=device))
        )
        if xp.any(cond_0_1):
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda flag: set_flags(xp, device, flag),
                0,
                ...,
                flag=flag,
            )

    rb: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    rb = xp.astype((tm) & (xp.full((), 1, dtype=xp.int64, device=device)), xp.int32)
    rb2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    rb2 = xp.astype(utils._cast_bool(xp, (D) >= (tm)), xp.uint32)
    sb: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    sb = xp.astype(
        utils._cast_bool(xp, (D) != (xp.full((), 0, dtype=xp.int64, device=device))),
        xp.uint32,
    )
    rm = xp.astype((tm) >> (xp.full((), 1, dtype=xp.int64, device=device)), xp.uint64)
    underflow = xp.astype(
        utils._cast_bool(
            xp, (rm) < (xp.full((), 4503599627370496, dtype=xp.uint64, device=device))
        ),
        xp.uint32,
    )
    if True:  # scope
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(
            xp, (sb) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0_1_2):
            op: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            op = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), 1, dtype=xp.float64, device=device),
                op,
                ...,
            )
            om: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            om = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), 1, dtype=xp.float64, device=device),
                om,
                ...,
            )
            if True:  # scope
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda op, om: utils._cast_bool(xp, (op) == (om)),
                    cond_0_0,
                    ...,
                    op=op,
                    om=om,
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda cond_0_0: cond_0_0,
                        cond_0_1_0,
                        ...,
                        cond_0_0=cond_0_0,
                    )
                    if xp.any(cond_0_1_0):
                        rm = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda rm, rb: (rm) + (xp.astype(rb, xp.uint64)),
                            rm,
                            ...,
                            rm=rm,
                            rb=rb,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda rm, rb2: (
                                    (
                                        utils._cast_bool(
                                            xp,
                                            (
                                                (rm)
                                                >> (
                                                    xp.full(
                                                        (),
                                                        52,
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
                                        )
                                    )
                                    & (
                                        utils._cast_bool(
                                            xp,
                                            (rb2)
                                            != (
                                                xp.full(
                                                    (), 0, dtype=xp.int32, device=device
                                                )
                                            ),
                                        )
                                    )
                                ),
                                cond_0_1_2_0,
                                ...,
                                rm=rm,
                                rb2=rb2,
                            )
                            if xp.any(cond_0_1_2_0):
                                underflow = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.int32, device=device
                                    ),
                                    underflow,
                                    ...,
                                )

                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda cond_0_0: ~(cond_0_0),
                        cond_0_1_0_1,
                        ...,
                        cond_0_0=cond_0_0,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda op: utils._cast_bool(
                                    xp,
                                    (op)
                                    > (xp.full((), 1, dtype=xp.float64, device=device)),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                op=op,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                rm = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda rm: (
                                        (rm)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        )
                                    ),
                                    rm,
                                    ...,
                                    rm=rm,
                                )
                                if True:  # scope
                                    cond_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda rm, tm: (
                                            (
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        (rm)
                                                        >> (
                                                            xp.full(
                                                                (),
                                                                52,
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
                                                )
                                            )
                                            & (
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        (tm)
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
                                                )
                                            )
                                        ),
                                        cond_0_1_2_3,
                                        ...,
                                        rm=rm,
                                        tm=tm,
                                    )
                                    if xp.any(cond_0_1_2_3):
                                        underflow = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda: xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            ),
                                            underflow,
                                            ...,
                                        )

            if True:  # scope
                cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda underflow: utils._cast_bool(
                        xp,
                        (underflow) != (xp.full((), 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_0_1,
                    ...,
                    underflow=underflow,
                )
                if xp.any(cond_0_0_1):
                    trig_uf: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    trig_uf = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda: xp.full(
                            (),
                            0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022250738585072014,
                            dtype=xp.float64,
                            device=device,
                        ),
                        trig_uf,
                        ...,
                    )
                    trig_uf = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda trig_uf: (trig_uf) * (trig_uf),
                        trig_uf,
                        ...,
                        trig_uf=trig_uf,
                    )

    xi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xi = utils._view_uint64_as_float64(xp, rm)
    if True:  # scope
        out = xi
        return out

    return out


def as_hypot_hard[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
    flag: utils.floating_exception,
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    op: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    op = xp.full((), 1, dtype=xp.float64, device=device)
    om: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    om = xp.full((), 1, dtype=xp.float64, device=device)
    xi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xi = x
    yi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yi = y
    bm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    bm = (
        (utils._view_float64_as_uint64(xp, xi))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
    ) | (xp.full((), 4503599627370496, dtype=xp.uint64, device=device))
    lm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    lm = (
        (utils._view_float64_as_uint64(xp, yi))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
    ) | (xp.full((), 4503599627370496, dtype=xp.uint64, device=device))
    be: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    be = xp.astype(
        (utils._view_float64_as_uint64(xp, xi))
        >> (xp.full((), 52, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    le: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    le = xp.astype(
        (utils._view_float64_as_uint64(xp, yi))
        >> (xp.full((), 52, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    ri: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ri = xp.sqrt(((x) * (x)) + ((y) * (y)))
    bs: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    bs = xp.full((), 2, dtype=xp.int32, device=device)
    rm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    rm = (utils._view_float64_as_uint64(xp, ri)) & (
        xp.full((), 4503599627370495, dtype=xp.uint64, device=device)
    )
    re: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    re = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, ri))
            >> (xp.full((), 52, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    rm = (rm) | (xp.full((), 4503599627370496, dtype=xp.uint64, device=device))
    if True:  # scope
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = xp.full((), 0, dtype=xp.int32, device=device)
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
                    cond = utils._cast_bool(
                        xp, (i) >= (xp.full((), 3, dtype=xp.int32, device=device))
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
                    if True:  # scope
                        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                            (), dtype=xp.bool, device=device
                        )
                        cond_0 = utils._cast_bool(
                            xp,
                            (rm)
                            == (
                                xp.full(
                                    (), 4503599627370496, dtype=xp.uint64, device=device
                                )
                            ),
                        )
                        if True:  # scope
                            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0 = cond_0
                            if xp.any(cond_0_0):
                                rm = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0,
                                    lambda: xp.full(
                                        (),
                                        9007199254740991,
                                        dtype=xp.uint64,
                                        device=device,
                                    ),
                                    rm,
                                    ...,
                                )
                                re = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0,
                                    lambda re: (
                                        (re)
                                        - (
                                            xp.full(
                                                (), 1, dtype=xp.int32, device=device
                                            )
                                        )
                                    ),
                                    re,
                                    ...,
                                    re=re,
                                )

                        if True:  # scope
                            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0_1 = ~(cond_0)
                            if xp.any(cond_0_0_1):
                                rm = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda rm: (
                                        (rm)
                                        - (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        )
                                    ),
                                    rm,
                                    ...,
                                    rm=rm,
                                )

                i = (i) + (xp.full((), 1, dtype=xp.int32, device=device))
                if xp.all(r_break):
                    break

    bm = (bm) << (xp.astype(bs, xp.uint64))
    m2: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m2 = (bm) * (bm)
    de: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    de = (be) - (le)
    ls: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    ls = (bs) - (de)
    if True:  # scope
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp, (ls) >= (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = cond_0_1
            if xp.any(cond_0_0_1_2):
                lm = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda lm, ls: (lm) << (xp.astype(ls, xp.uint64)),
                    lm,
                    ...,
                    lm=lm,
                    ls=ls,
                )
                m2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda m2, lm: (m2) + ((lm) * (lm)),
                    m2,
                    ...,
                    m2=m2,
                    lm=lm,
                )

        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = ~(cond_0_1)
            if xp.any(cond_0_0_1_2_3):
                lm2: utils.ShapedArray[Shape, Device, utils.uint128] = (
                    utils.uint128_zero(xp, device)
                )
                lm2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda lm: utils.uint128_multiply(
                        xp,
                        utils.uint128_from_uint64(xp, lm),
                        utils.uint128_from_uint64(xp, lm),
                    ),
                    lm2,
                    ...,
                    lm=lm,
                )
                ls = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda ls: (ls) * (xp.full((), 2, dtype=xp.int32, device=device)),
                    ls,
                    ...,
                    ls=ls,
                )
                m2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda m2, lm2, ls: (
                        (m2)
                        + (
                            utils.uint128_as_uint64(
                                xp,
                                utils.uint128_shift_right(
                                    xp, lm2, utils.int32_as_uint128(xp, -(ls))
                                ),
                            )
                        )
                    ),
                    m2,
                    ...,
                    m2=m2,
                    lm2=lm2,
                    ls=ls,
                )
                m2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda m2, lm2, ls: (
                        (m2)
                        | (
                            xp.astype(
                                utils.uint128_not_equal(
                                    xp,
                                    utils.uint128_shift_left(
                                        xp,
                                        lm2,
                                        utils.int32_as_uint128(
                                            xp,
                                            (
                                                xp.full(
                                                    (),
                                                    128,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                            + (ls),
                                        ),
                                    ),
                                    utils.uint128_from_high_low(
                                        xp,
                                        xp.full(
                                            (),
                                            0x00000000000000,
                                            dtype=xp.uint64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0x00000000000000,
                                            dtype=xp.uint64,
                                            device=device,
                                        ),
                                    ),
                                ),
                                xp.uint64,
                            )
                        )
                    ),
                    m2,
                    ...,
                    m2=m2,
                    lm2=lm2,
                    ls=ls,
                )

    k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    k = (bs) + (re)
    D: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    if True:  # scope
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        break_0 = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            rm = (rm) + (
                xp.astype(
                    (xp.full((), 1, dtype=xp.int32, device=device))
                    + (
                        xp.astype(
                            utils._cast_bool(
                                xp,
                                (rm)
                                >= (
                                    xp.full(
                                        (),
                                        9007199254740992,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            xp.uint32,
                        )
                    ),
                    xp.uint64,
                )
            )
            tm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                (), dtype=xp.uint64, device=device
            )
            tm = (rm) << (xp.astype(k, xp.uint64))
            rm2: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                (), dtype=xp.uint64, device=device
            )
            rm2 = (tm) * (tm)
            D = xp.astype((m2) - (rm2), xp.int64)
            if True:  # scope
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._cast_bool(
                    xp, (D) <= (xp.full((), 0, dtype=xp.int64, device=device))
                )
                if xp.any(cond_0_1_2):
                    if True:  # scope
                        break_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            break_0,
                            ...,
                        )
                        if xp.all(break_0):
                            break

                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2,
                            ...,
                        )

            if xp.all(break_0):
                break

    if True:  # scope
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._cast_bool(
            xp, (D) == (xp.full((), 0, dtype=xp.int64, device=device))
        )
        if True:  # scope
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = cond_0_1_2_3
            if xp.any(cond_0_0_1_2_3_4):
                utils._apply_where_else_fill_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda flag: set_flags(xp, device, flag),
                    0,
                    ...,
                    flag=flag,
                )

        if True:  # scope
            cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4_5 = ~(cond_0_1_2_3)
            if xp.any(cond_0_0_1_2_3_4_5):
                if True:  # scope
                    cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda op, om: utils._cast_bool(xp, (op) == (om)),
                        cond_0_0_0,
                        ...,
                        op=op,
                        om=om,
                    )
                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_0_0: cond_0_0_0,
                            cond_0_1_0,
                            ...,
                            cond_0_0_0=cond_0_0_0,
                        )
                        if xp.any(cond_0_1_0):
                            tm_0: utils.ShapedArray[Shape, Device, utils.uint64] = (
                                xp.zeros((), dtype=xp.uint64, device=device)
                            )
                            tm_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda rm, k: (
                                    ((rm) << (xp.astype(k, xp.uint64)))
                                    - (
                                        xp.astype(
                                            (
                                                xp.full(
                                                    (), 1, dtype=xp.int32, device=device
                                                )
                                            )
                                            << (
                                                (k)
                                                - (
                                                    xp.astype(
                                                        utils._cast_bool(
                                                            xp,
                                                            (rm)
                                                            <= (
                                                                xp.full(
                                                                    (),
                                                                    9007199254740992,
                                                                    dtype=xp.uint64,
                                                                    device=device,
                                                                )
                                                            ),
                                                        ),
                                                        xp.uint32,
                                                    )
                                                )
                                            ),
                                            xp.uint64,
                                        )
                                    )
                                ),
                                tm_0,
                                ...,
                                rm=rm,
                                k=k,
                            )
                            D = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda m2, tm_0: xp.astype(
                                    (m2) - ((tm_0) * (tm_0)), xp.int64
                                ),
                                D,
                                ...,
                                m2=m2,
                                tm_0=tm_0,
                            )
                            if True:  # scope
                                cond_0_1_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda D: utils._cast_bool(
                                        xp,
                                        (D)
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_0_0,
                                    ...,
                                    D=D,
                                )
                                if True:  # scope
                                    cond_0_1_2_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda cond_0_1_0_0: cond_0_1_0_0,
                                        cond_0_1_2_0,
                                        ...,
                                        cond_0_1_0_0=cond_0_1_0_0,
                                    )
                                    if xp.any(cond_0_1_2_0):
                                        rm = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda rm, D: (
                                                (rm)
                                                + (
                                                    xp.astype(
                                                        (D)
                                                        >> (
                                                            xp.full(
                                                                (),
                                                                63,
                                                                dtype=xp.int64,
                                                                device=device,
                                                            )
                                                        ),
                                                        xp.uint64,
                                                    )
                                                )
                                            ),
                                            rm,
                                            ...,
                                            rm=rm,
                                            D=D,
                                        )

                                if True:  # scope
                                    cond_0_1_2_0_1: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                        cond_0_1_2_0_1,
                                        ...,
                                        cond_0_1_0_0=cond_0_1_0_0,
                                    )
                                    if xp.any(cond_0_1_2_0_1):
                                        rm = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda rm: (
                                                (rm)
                                                - (
                                                    (rm)
                                                    & (
                                                        xp.astype(
                                                            (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            )
                                                            << (
                                                                (
                                                                    xp.full(
                                                                        (),
                                                                        1,
                                                                        dtype=xp.int32,
                                                                        device=device,
                                                                    )
                                                                )
                                                                - (
                                                                    xp.astype(
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (rm)
                                                                            <= (
                                                                                xp.full(
                                                                                    (),
                                                                                    9007199254740992,
                                                                                    dtype=xp.uint64,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        ),
                                                                        xp.uint32,
                                                                    )
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        )
                                                    )
                                                )
                                            ),
                                            rm,
                                            ...,
                                            rm=rm,
                                        )

                    if True:  # scope
                        cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_0_0: ~(cond_0_0_0),
                            cond_0_1_0_1,
                            ...,
                            cond_0_0_0=cond_0_0_0,
                        )
                        if xp.any(cond_0_1_0_1):
                            rm = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda rm, op: (
                                    (rm)
                                    - (
                                        xp.astype(
                                            (
                                                xp.astype(
                                                    utils._cast_bool(
                                                        xp,
                                                        (op)
                                                        == (
                                                            xp.full(
                                                                (),
                                                                1,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    xp.uint32,
                                                )
                                            )
                                            << (
                                                xp.astype(
                                                    utils._cast_bool(
                                                        xp,
                                                        (rm)
                                                        > (
                                                            xp.full(
                                                                (),
                                                                9007199254740992,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    xp.uint32,
                                                )
                                            ),
                                            xp.uint64,
                                        )
                                    )
                                ),
                                rm,
                                ...,
                                rm=rm,
                                op=op,
                            )

    if True:  # scope
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._cast_bool(
            xp, (rm) >= (xp.full((), 9007199254740992, dtype=xp.uint64, device=device))
        )
        if xp.any(cond_0_1_2_3_4):
            rm = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda rm: (rm) >> (xp.full((), 1, dtype=xp.uint64, device=device)),
                rm,
                ...,
                rm=rm,
            )
            re = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda re: (re) + (xp.full((), 1, dtype=xp.int32, device=device)),
                re,
                ...,
                re=re,
            )

    e: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    e = xp.astype(
        ((be) - (xp.full((), 1, dtype=xp.int32, device=device))) + (re), xp.int64
    )
    xi = utils._view_uint64_as_float64(
        xp,
        xp.astype(
            ((e) << (xp.full((), 52, dtype=xp.int64, device=device)))
            + (xp.astype(rm, xp.int64)),
            xp.uint64,
        ),
    )
    if True:  # scope
        out = xi
        return out

    return out


def as_hypot_overflow[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device], device: Device
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.full(
        (),
        179769313486231570000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
        dtype=xp.float64,
        device=device,
    )
    f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    f = (z) + (z)
    if True:  # scope
        out = f
        return out

    return out


def hypot[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded Euclidean distance function (hypot) for binary64 values."""
    xp = utils.array_namespace(x, y)
    device = x.device
    out = hypot_impl(xp, device, x, y)
    return out


def hypot_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
            (), dtype=xp.uint8, device=device
        )
        tmp = get_flags(xp, device)
        flag = tmp

    xi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xi = x
    yi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yi = y
    emsk: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    emsk = xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
    ex: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ex = (utils._view_float64_as_uint64(xp, xi)) & (emsk)
    ey: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ey = (utils._view_float64_as_uint64(xp, yi)) & (emsk)
    x = xp.abs(x)
    y = xp.abs(y)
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
                lambda ex, emsk, ey: (
                    (utils._cast_bool(xp, (ex) == (emsk)))
                    | (utils._cast_bool(xp, (ey) == (emsk)))
                ),
                cond_0,
                ...,
                ex=ex,
                emsk=emsk,
                ey=ey,
            )
            if xp.any(cond_0):
                wx: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                wx = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda xi: (
                        (utils._view_float64_as_uint64(xp, xi))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    ),
                    wx,
                    ...,
                    xi=xi,
                )
                wy: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                wy = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda yi: (
                        (utils._view_float64_as_uint64(xp, yi))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    ),
                    wy,
                    ...,
                    yi=yi,
                )
                wm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                wm = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda emsk: (
                        (emsk) << (xp.full((), 1, dtype=xp.uint64, device=device))
                    ),
                    wm,
                    ...,
                    emsk=emsk,
                )
                ninf: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                ninf = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda wx, wm, wy: xp.astype(
                        (utils._cast_bool(xp, (wx) == (wm)))
                        ^ (utils._cast_bool(xp, (wy) == (wm))),
                        xp.uint32,
                    ),
                    ninf,
                    ...,
                    wx=wx,
                    wm=wm,
                    wy=wy,
                )
                nqnn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                nqnn = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda wx, wy: xp.astype(
                        (
                            utils._cast_bool(
                                xp,
                                (
                                    (wx)
                                    >> (xp.full((), 52, dtype=xp.uint64, device=device))
                                )
                                == (xp.full((), 4095, dtype=xp.uint64, device=device)),
                            )
                        )
                        ^ (
                            utils._cast_bool(
                                xp,
                                (
                                    (wy)
                                    >> (xp.full((), 52, dtype=xp.uint64, device=device))
                                )
                                == (xp.full((), 4095, dtype=xp.uint64, device=device)),
                            )
                        ),
                        xp.uint32,
                    ),
                    nqnn,
                    ...,
                    wx=wx,
                    wy=wy,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ninf, nqnn: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (ninf)
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (nqnn)
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            )
                        ),
                        cond_0_1,
                        ...,
                        ninf=ninf,
                        nqnn=nqnn,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda wx, wm, x, y: xp.where(
                                    utils._cast_bool(xp, (wx) == (wm)),
                                    (x) * (x),
                                    (y) * (y),
                                ),
                                out,
                                ...,
                                wx=wx,
                                wm=wm,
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
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda x, y: (x) + (y), out, ..., x=x, y=y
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

        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        u = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, y: xp.where(utils._cast_bool(xp, (x) > (y)), x, y),
            u,
            ...,
            x=x,
            y=y,
        )
        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, y: xp.where(utils._cast_bool(xp, (x) > (y)), y, x),
            v,
            ...,
            x=x,
            y=y,
        )
        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(xp, cond, lambda u: u, xd, ..., u=u)
        yd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        yd = utils._apply_where_with_out(xp, cond, lambda v: v, yd, ..., v=v)
        ey = utils._apply_where_with_out(
            xp, cond, lambda yd: utils._view_float64_as_uint64(xp, yd), ey, ..., yd=yd
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ey: utils._cast_bool(
                    xp,
                    ((ey) >> (xp.full((), 52, dtype=xp.uint64, device=device)))
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0,
                ...,
                ey=ey,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ey: utils._cast_bool(
                            xp, (ey) == (xp.full((), 0, dtype=xp.uint64, device=device))
                        ),
                        cond_0_1_0,
                        ...,
                        ey=ey,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda xd: xd, out, ..., xd=xd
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

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
                        r_return=r_return,
                    )

                ex = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda xd: utils._view_float64_as_uint64(xp, xd),
                    ex,
                    ...,
                    xd=xd,
                )
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ex: utils._cast_bool(
                            xp,
                            ((ex) >> (xp.full((), 52, dtype=xp.uint64, device=device)))
                            == (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        ex=ex,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda ex, ey, flag: as_hypot_denorm(
                                    xp, device, ex, ey, flag
                                ),
                                tmp_0,
                                ...,
                                ex=ex,
                                ey=ey,
                                flag=flag,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda tmp_0: tmp_0,
                                    out,
                                    ...,
                                    tmp_0=tmp_0,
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

                nz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                nz = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ey: xp.astype(
                        utils.count_leading_zeros_uint64(xp, ey), xp.int32
                    ),
                    nz,
                    ...,
                    ey=ey,
                )
                ey = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ey, nz: (
                        (ey)
                        << (
                            xp.astype(
                                (nz) - (xp.full((), 11, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        )
                    ),
                    ey,
                    ...,
                    ey=ey,
                    nz=nz,
                )
                ey = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ey: (
                        (ey)
                        & (
                            xp.full(
                                (), 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    ),
                    ey,
                    ...,
                    ey=ey,
                )
                ey = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ey, nz: (
                        (ey)
                        - (
                            xp.astype(
                                (
                                    (xp.astype(nz, xp.int64))
                                    - (xp.full((), 12, dtype=xp.int64, device=device))
                                )
                                << (xp.full((), 52, dtype=xp.int64, device=device)),
                                xp.uint64,
                            )
                        )
                    ),
                    ey,
                    ...,
                    ey=ey,
                    nz=nz,
                )
                t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ey: utils._view_uint64_as_float64(xp, ey),
                    t,
                    ...,
                    ey=ey,
                )
                yd = utils._apply_where_with_out(
                    xp, cond_0_0, lambda t: t, yd, ..., t=t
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

        de: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        de = utils._apply_where_with_out(
            xp,
            cond,
            lambda xd, yd: (
                (utils._view_float64_as_uint64(xp, xd))
                - (utils._view_float64_as_uint64(xp, yd))
            ),
            de,
            ...,
            xd=xd,
            yd=yd,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda de: utils._cast_bool(
                    xp,
                    (de)
                    > (xp.full((), 121597189939003392, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                de=de,
            )
            if xp.any(cond_0_0_1):
                r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda v, u: utils.mul_add_float64(
                        xp,
                        xp.full(
                            (),
                            0.000000007450580596923828,
                            dtype=xp.float64,
                            device=device,
                        ),
                        v,
                        u,
                    ),
                    r,
                    ...,
                    v=v,
                    u=u,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda r: r, out, ..., r=r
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

        off: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        off = utils._apply_where_with_out(
            xp,
            cond,
            lambda xd, emsk: xp.astype(
                (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device))
                - ((utils._view_float64_as_uint64(xp, xd)) & (emsk)),
                xp.int64,
            ),
            off,
            ...,
            xd=xd,
            emsk=emsk,
        )
        xd = utils._apply_where_with_out(
            xp,
            cond,
            lambda xd, off: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, xd)) + (xp.astype(off, xp.uint64)),
            ),
            xd,
            ...,
            xd=xd,
            off=off,
        )
        yd = utils._apply_where_with_out(
            xp,
            cond,
            lambda yd, off: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, yd)) + (xp.astype(off, xp.uint64)),
            ),
            yd,
            ...,
            yd=yd,
            off=off,
        )
        x = utils._apply_where_with_out(xp, cond, lambda xd: xd, x, ..., xd=xd)
        y = utils._apply_where_with_out(xp, cond, lambda yd: yd, y, ..., yd=yd)
        x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        x2 = utils._apply_where_with_out(xp, cond, lambda x: (x) * (x), x2, ..., x=x)
        dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, x2: utils.mul_add_float64(xp, x, x, -(x2)),
            dx2,
            ...,
            x=x,
            x2=x2,
        )
        y2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        y2 = utils._apply_where_with_out(xp, cond, lambda y: (y) * (y), y2, ..., y=y)
        dy2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dy2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda y, y2: utils.mul_add_float64(xp, y, y, -(y2)),
            dy2,
            ...,
            y=y,
            y2=y2,
        )
        r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r2 = utils._apply_where_with_out(
            xp, cond, lambda x2, y2: (x2) + (y2), r2, ..., x2=x2, y2=y2
        )
        ir2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ir2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda r2: (xp.full((), 0.5, dtype=xp.float64, device=device)) / (r2),
            ir2,
            ...,
            r2=r2,
        )
        dr2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dr2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda x2, r2, y2, dx2, dy2: (((x2) - (r2)) + (y2)) + ((dx2) + (dy2)),
            dr2,
            ...,
            x2=x2,
            r2=r2,
            y2=y2,
            dx2=dx2,
            dy2=dy2,
        )
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        th = utils._apply_where_with_out(
            xp, cond, lambda r2: xp.sqrt(r2), th, ..., r2=r2
        )
        rsqrt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rsqrt = utils._apply_where_with_out(
            xp, cond, lambda th, ir2: (th) * (ir2), rsqrt, ..., th=th, ir2=ir2
        )
        dz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dz = utils._apply_where_with_out(
            xp,
            cond,
            lambda dr2, th, r2: (dr2) - (utils.mul_add_float64(xp, th, th, -(r2))),
            dz,
            ...,
            dr2=dr2,
            th=th,
            r2=r2,
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl = utils._apply_where_with_out(
            xp, cond, lambda rsqrt, dz: (rsqrt) * (dz), tl, ..., rsqrt=rsqrt, dz=dz
        )
        if True:  # scope
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_tl = [tl]
                tmp_0_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda th, tl, e_tl: fasttwosum(xp, device, th, tl, e_tl),
                    tmp_0_0,
                    ...,
                    th=th,
                    tl=tl,
                    e_tl=e_tl,
                )
                tl = utils._apply_where_with_out(
                    xp, cond, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
                )

            th = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0: tmp_0_0, th, ..., tmp_0_0=tmp_0_0
            )

        thd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        thd = utils._apply_where_with_out(xp, cond, lambda th: th, thd, ..., th=th)
        tld: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tld = utils._apply_where_with_out(
            xp, cond, lambda tl: xp.abs(tl), tld, ..., tl=tl
        )
        ex = utils._apply_where_with_out(
            xp,
            cond,
            lambda thd: utils._view_float64_as_uint64(xp, thd),
            ex,
            ...,
            thd=thd,
        )
        ey = utils._apply_where_with_out(
            xp,
            cond,
            lambda tld: utils._view_float64_as_uint64(xp, tld),
            ey,
            ...,
            tld=tld,
        )
        ex = utils._apply_where_with_out(
            xp,
            cond,
            lambda ex: (
                (ex)
                & (xp.full((), 9218868437227405312, dtype=xp.uint64, device=device))
            ),
            ex,
            ...,
            ex=ex,
        )
        aidr: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        aidr = utils._apply_where_with_out(
            xp,
            cond,
            lambda ey, ex: (
                (
                    (ey)
                    + (xp.full((), 4602678819172646912, dtype=xp.uint64, device=device))
                )
                - (ex)
            ),
            aidr,
            ...,
            ey=ey,
            ex=ex,
        )
        mid: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        mid = utils._apply_where_with_out(
            xp,
            cond,
            lambda aidr: (
                (
                    (
                        (aidr)
                        - (
                            xp.full(
                                (), 4363988038922010624, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    + (xp.full((), 16, dtype=xp.uint64, device=device))
                )
                >> (xp.full((), 5, dtype=xp.uint64, device=device))
            ),
            mid,
            ...,
            aidr=aidr,
        )
        midm: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        midm = utils._apply_where_with_out(
            xp,
            cond,
            lambda aidr: (
                (
                    (
                        (aidr)
                        - (
                            xp.full(
                                (), 4359484439294640128, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    + (xp.full((), 16, dtype=xp.uint64, device=device))
                )
                >> (xp.full((), 5, dtype=xp.uint64, device=device))
            ),
            midm,
            ...,
            aidr=aidr,
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda mid, midm, aidr: (
                    (
                        (
                            (
                                utils._cast_bool(
                                    xp,
                                    (mid)
                                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (midm)
                                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                                )
                            )
                        )
                        | (
                            utils._cast_bool(
                                xp,
                                (aidr)
                                < (
                                    xp.full(
                                        (),
                                        4156822456062967808,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            )
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (aidr)
                            > (
                                xp.full(
                                    (),
                                    4368491638549380992,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    )
                ),
                cond_0_0_1_2,
                ...,
                mid=mid,
                midm=midm,
                aidr=aidr,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda x, y, flag: as_hypot_hard(xp, device, x, y, flag),
                        tmp_0_1,
                        ...,
                        x=x,
                        y=y,
                        flag=flag,
                    )
                    thd = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda tmp_0_1: tmp_0_1,
                        thd,
                        ...,
                        tmp_0_1=tmp_0_1,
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

        thd = utils._apply_where_with_out(
            xp,
            cond,
            lambda thd, off: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, thd)) - (xp.astype(off, xp.uint64)),
            ),
            thd,
            ...,
            thd=thd,
            off=off,
        )
        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda thd: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, thd))
                    >= (
                        xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1_2_3,
                ...,
                thd=thd,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    tmp_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda: as_hypot_overflow(xp, device),
                        tmp_0_1_2,
                        ...,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda tmp_0_1_2: tmp_0_1_2,
                            out,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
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
                xp, cond, lambda thd: thd, out, ..., thd=thd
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
