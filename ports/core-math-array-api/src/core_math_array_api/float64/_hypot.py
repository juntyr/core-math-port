# Correctly-rounded Euclidean distance function (hypot) for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1f0aa4c472cacf2460e4d4f40f5a5e6cb7fa0ba8/src/binary64/hypot/hypot.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["hypot"]

from .. import _utils


def get_flags[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
) -> _utils.ShapedArray[Shape, Device, _utils.floating_exception]:
    out: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    out = flag
    return out
    return out


def set_flags[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    flag: _utils.floating_exception,
) -> None:
    return None


def fasttwosum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.float64],
    e: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    out = s
    return out
    return out


def as_hypot_denorm[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    a: _utils.ShapedArray[Shape, Device, _utils.uint64],
    b: _utils.ShapedArray[Shape, Device, _utils.uint64],
    flag: _utils.floating_exception,
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    a = _utils._copy_array(xp, a)
    b = _utils._copy_array(xp, b)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    af: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    af = xp.astype(xp.astype(a, xp.int64), xp.float64)
    bf: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    bf = xp.astype(xp.astype(b, xp.int64), xp.float64)
    a = (a) << (xp.full(shape, 1, dtype=xp.uint64, device=device))
    b = (b) << (xp.full(shape, 1, dtype=xp.uint64, device=device))
    rm: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    rm = xp.astype(xp.sqrt(((af) * (af)) + ((bf) * (bf))), xp.uint64)
    tm: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    tm = xp.astype(
        (rm) << (xp.full(shape, 1, dtype=xp.uint64, device=device)), xp.int64
    )
    D: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    D = xp.astype(
        (((a) * (a)) + ((b) * (b)))
        - ((xp.astype(tm, xp.uint64)) * (xp.astype(tm, xp.uint64))),
        xp.int64,
    )
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, D, tm: _utils._cast_bool(
                    xp,
                    (D) <= ((xp.full(shape, 2, dtype=xp.int64, device=device)) * (tm)),
                ),
                cond,
                ...,
                shape=shape,
                D=D,
                tm=tm,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            D = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, D, tm: (
                    (D)
                    - (
                        ((xp.full(shape, 2, dtype=xp.int64, device=device)) * (tm))
                        + (xp.full(shape, 1, dtype=xp.int64, device=device))
                    )
                ),
                D,
                ...,
                shape=shape,
                D=D,
                tm=tm,
            )
            tm = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, tm: (
                    (tm) + (xp.full(shape, 1, dtype=xp.int64, device=device))
                ),
                tm,
                ...,
                shape=shape,
                tm=tm,
            )

        if xp.all(r_break):
            break

    break_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    break_0 = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak_0):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, D: _utils._cast_bool(
                    xp, (D) >= (xp.full(shape, 0, dtype=xp.int64, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                D=D,
            )
            if xp.any(cond_0):
                break_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                    shape=shape,
                )
                if xp.all(break_0):
                    break

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond_nobreak_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, break_0: ~(break_0),
                cond_nobreak_0,
                ...,
                shape=shape,
                break_0=break_0,
            )
            D = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, D, tm: (
                    (D)
                    + (
                        ((xp.full(shape, 2, dtype=xp.int64, device=device)) * (tm))
                        - (xp.full(shape, 1, dtype=xp.int64, device=device))
                    )
                ),
                D,
                ...,
                shape=shape,
                D=D,
                tm=tm,
            )
            tm = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, tm: (
                    (tm) - (xp.full(shape, 1, dtype=xp.int64, device=device))
                ),
                tm,
                ...,
                shape=shape,
                tm=tm,
            )

        if xp.all(break_0):
            break

    cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1 = _utils._cast_bool(
        xp, (D) == (xp.full(shape, 0, dtype=xp.int64, device=device))
    )
    if xp.any(cond_0_1):
        _utils._apply_where_unit_with_out(
            xp,
            cond_0_1,
            lambda shape, flag: set_flags(xp, shape, device, flag),
            ...,
            shape=shape,
            flag=flag,
        )

    rb: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    rb = xp.astype((tm) & (xp.full(shape, 1, dtype=xp.int64, device=device)), xp.int32)
    rb2: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    rb2 = xp.astype(_utils._cast_bool(xp, (D) >= (tm)), xp.int32)
    sb: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    sb = xp.astype(
        _utils._cast_bool(
            xp, (D) != (xp.full(shape, 0, dtype=xp.int64, device=device))
        ),
        xp.int32,
    )
    rm = xp.astype(
        (tm) >> (xp.full(shape, 1, dtype=xp.int64, device=device)), xp.uint64
    )
    cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1_2 = _utils._cast_bool(
        xp, (sb) != (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond_0_1_2):
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_0_0,
            ...,
            shape=shape,
        )
        cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0 = _utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, cond_0_0: cond_0_0,
            cond_0_1_0,
            ...,
            shape=shape,
            cond_0_0=cond_0_0,
        )
        if xp.any(cond_0_1_0):
            rm = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, rm, rb: (rm) + (xp.astype(rb, xp.uint64)),
                rm,
                ...,
                shape=shape,
                rm=rm,
                rb=rb,
            )
            cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, rm, rb2: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (rm)
                                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
                            )
                            != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (rb2) != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_0,
                ...,
                shape=shape,
                rm=rm,
                rb2=rb2,
            )

        cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0_1 = _utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, cond_0_0: ~(cond_0_0),
            cond_0_1_0_1,
            ...,
            shape=shape,
            cond_0_0=cond_0_0,
        )
        if xp.any(cond_0_1_0_1):
            cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_0_1,
                ...,
                shape=shape,
            )
            if xp.any(cond_0_1_2_0_1):
                rm = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_1,
                    lambda shape, rm: (
                        (rm) + (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    ),
                    rm,
                    ...,
                    shape=shape,
                    rm=rm,
                )
                cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_1,
                    lambda shape, rm, tm: (
                        (
                            _utils._cast_bool(
                                xp,
                                (
                                    (rm)
                                    >> (
                                        xp.full(
                                            shape, 52, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                                != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (
                                    (tm)
                                    & (xp.full(shape, 1, dtype=xp.int64, device=device))
                                )
                                != (xp.full(shape, 0, dtype=xp.int64, device=device)),
                            )
                        )
                    ),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                    rm=rm,
                    tm=tm,
                )

    xi: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xi = _utils._view_uint64_as_float64(xp, rm)
    out = xi
    return out
    return out


def as_hypot_hard[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.float64],
    flag: _utils.floating_exception,
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xi: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xi = x
    yi: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yi = y
    bm: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    bm = (
        (_utils._view_float64_as_uint64(xp, xi))
        & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
    ) | (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device))
    lm: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    lm = (
        (_utils._view_float64_as_uint64(xp, yi))
        & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
    ) | (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device))
    be: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    be = xp.astype(
        (_utils._view_float64_as_uint64(xp, xi))
        >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    le: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    le = xp.astype(
        (_utils._view_float64_as_uint64(xp, yi))
        >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    ri: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ri = xp.sqrt(((x) * (x)) + ((y) * (y)))
    rm: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    rm = (_utils._view_float64_as_uint64(xp, ri)) & (
        xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device)
    )
    re: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    re = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, ri))
            >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    rm = (rm) | (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device))
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.full(shape, 0, dtype=xp.int32, device=device)
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, i: _utils._cast_bool(
                    xp, (i) >= (xp.full(shape, 3, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                i=i,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, rm: _utils._cast_bool(
                    xp,
                    (rm)
                    == (
                        xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                shape=shape,
                rm=rm,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cond_0: cond_0,
                cond_0_0,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_0):
                rm = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(
                        shape, 9007199254740991, dtype=xp.uint64, device=device
                    ),
                    rm,
                    ...,
                    shape=shape,
                )
                re = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, re: (
                        (re) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    re,
                    ...,
                    shape=shape,
                    re=re,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cond_0: ~(cond_0),
                cond_0_0_1,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_0_1):
                rm = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, rm: (
                        (rm) - (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    ),
                    rm,
                    ...,
                    shape=shape,
                    rm=rm,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, i: (
                    (i) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                i,
                ...,
                shape=shape,
                i=i,
            )

        if xp.all(r_break):
            break

    bm = (bm) << (xp.full(shape, 2, dtype=xp.uint64, device=device))
    m2: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    m2 = (bm) * (bm)
    de: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    de = (be) - (le)
    ls: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    ls = (xp.full(shape, 2, dtype=xp.int32, device=device)) - (de)
    cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1 = _utils._cast_bool(
        xp, (ls) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1_2 = cond_0_1
    if xp.any(cond_0_0_1_2):
        lm = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, lm, ls: (lm) << (xp.astype(ls, xp.uint64)),
            lm,
            ...,
            shape=shape,
            lm=lm,
            ls=ls,
        )
        m2 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, m2, lm: (m2) + ((lm) * (lm)),
            m2,
            ...,
            shape=shape,
            m2=m2,
            lm=lm,
        )

    cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1_2_3 = ~(cond_0_1)
    if xp.any(cond_0_0_1_2_3):
        lm2: _utils.ShapedArray[Shape, Device, _utils.uint128] = _utils.uint128_zero(
            xp, shape, device
        )
        lm2 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3,
            lambda shape, lm: _utils.uint128_multiply(
                xp,
                _utils.uint128_from_uint64(xp, lm),
                _utils.uint128_from_uint64(xp, lm),
            ),
            lm2,
            ...,
            shape=shape,
            lm=lm,
        )
        ls = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3,
            lambda shape, ls: (ls) * (xp.full(shape, 2, dtype=xp.int32, device=device)),
            ls,
            ...,
            shape=shape,
            ls=ls,
        )
        m2 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3,
            lambda shape, m2, lm2, ls: (
                (m2)
                + (
                    _utils.uint128_as_uint64(
                        xp,
                        _utils.uint128_shift_right(
                            xp, lm2, _utils.int32_as_uint128(xp, -(ls))
                        ),
                    )
                )
            ),
            m2,
            ...,
            shape=shape,
            m2=m2,
            lm2=lm2,
            ls=ls,
        )
        m2 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3,
            lambda shape, m2, lm2, ls: (
                (m2)
                | (
                    xp.astype(
                        _utils.uint128_not_equal(
                            xp,
                            _utils.uint128_shift_left(
                                xp,
                                lm2,
                                _utils.int32_as_uint128(
                                    xp,
                                    (xp.full(shape, 128, dtype=xp.int32, device=device))
                                    + (ls),
                                ),
                            ),
                            _utils.uint128_from_high_low(
                                xp,
                                xp.full(
                                    shape,
                                    0x00000000000000,
                                    dtype=xp.uint64,
                                    device=device,
                                ),
                                xp.full(
                                    shape,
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
            shape=shape,
            m2=m2,
            lm2=lm2,
            ls=ls,
        )

    k: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    k = (xp.full(shape, 2, dtype=xp.int32, device=device)) + (re)
    D: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    break_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    break_0 = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak_0):
            rm = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, rm: (
                    (rm)
                    + (
                        xp.astype(
                            (xp.full(shape, 1, dtype=xp.int32, device=device))
                            + (
                                xp.astype(
                                    _utils._cast_bool(
                                        xp,
                                        (rm)
                                        >= (
                                            xp.full(
                                                shape,
                                                9007199254740992,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    xp.int32,
                                )
                            ),
                            xp.uint64,
                        )
                    )
                ),
                rm,
                ...,
                shape=shape,
                rm=rm,
            )
            tm: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            tm = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, rm, k: (rm) << (xp.astype(k, xp.uint64)),
                tm,
                ...,
                shape=shape,
                rm=rm,
                k=k,
            )
            rm2: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            rm2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, tm: (tm) * (tm),
                rm2,
                ...,
                shape=shape,
                tm=tm,
            )
            D = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, m2, rm2: xp.astype((m2) - (rm2), xp.int64),
                D,
                ...,
                shape=shape,
                m2=m2,
                rm2=rm2,
            )
            cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, D: _utils._cast_bool(
                    xp, (D) <= (xp.full(shape, 0, dtype=xp.int64, device=device))
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                D=D,
            )
            if xp.any(cond_0_1_2):
                break_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                    shape=shape,
                )
                if xp.all(break_0):
                    break

                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_nobreak_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, break_0: ~(break_0),
                cond_nobreak_0,
                ...,
                shape=shape,
                break_0=break_0,
            )

        if xp.all(break_0):
            break

    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1_2_3 = _utils._cast_bool(
        xp, (D) == (xp.full(shape, 0, dtype=xp.int64, device=device))
    )
    cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1_2_3_4 = cond_0_1_2_3
    if xp.any(cond_0_0_1_2_3_4):
        _utils._apply_where_unit_with_out(
            xp,
            cond_0_0_1_2_3_4,
            lambda shape, flag: set_flags(xp, shape, device, flag),
            ...,
            shape=shape,
            flag=flag,
        )

    cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1_2_3_4_5 = ~(cond_0_1_2_3)
    if xp.any(cond_0_0_1_2_3_4_5):
        cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_0 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3_4_5,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_0_0_0,
            ...,
            shape=shape,
        )
        cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3_4_5,
            lambda shape, cond_0_0_0: cond_0_0_0,
            cond_0_1_0,
            ...,
            shape=shape,
            cond_0_0_0=cond_0_0_0,
        )
        if xp.any(cond_0_1_0):
            tm_0: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            tm_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, rm, k: (
                    ((rm) << (xp.astype(k, xp.uint64)))
                    - (
                        xp.astype(
                            (xp.full(shape, 1, dtype=xp.int32, device=device))
                            << (
                                (k)
                                - (
                                    xp.astype(
                                        _utils._cast_bool(
                                            xp,
                                            (rm)
                                            <= (
                                                xp.full(
                                                    shape,
                                                    9007199254740992,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        xp.int32,
                                    )
                                )
                            ),
                            xp.uint64,
                        )
                    )
                ),
                tm_0,
                ...,
                shape=shape,
                rm=rm,
                k=k,
            )
            D = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, m2, tm_0: xp.astype((m2) - ((tm_0) * (tm_0)), xp.int64),
                D,
                ...,
                shape=shape,
                m2=m2,
                tm_0=tm_0,
            )
            cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, D: _utils._cast_bool(
                    xp, (D) != (xp.full(shape, 0, dtype=xp.int64, device=device))
                ),
                cond_0_1_0_0,
                ...,
                shape=shape,
                D=D,
            )
            cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                cond_0_1_2_0,
                ...,
                shape=shape,
                cond_0_1_0_0=cond_0_1_0_0,
            )
            if xp.any(cond_0_1_2_0):
                rm = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0,
                    lambda shape, rm, D: (
                        (rm)
                        + (
                            xp.astype(
                                (D)
                                >> (xp.full(shape, 63, dtype=xp.int64, device=device)),
                                xp.uint64,
                            )
                        )
                    ),
                    rm,
                    ...,
                    shape=shape,
                    rm=rm,
                    D=D,
                )

            cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                cond_0_1_2_0_1,
                ...,
                shape=shape,
                cond_0_1_0_0=cond_0_1_0_0,
            )
            if xp.any(cond_0_1_2_0_1):
                rm = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_1,
                    lambda shape, rm: (
                        (rm)
                        - (
                            (rm)
                            & (
                                xp.astype(
                                    (xp.full(shape, 1, dtype=xp.int32, device=device))
                                    << (
                                        (
                                            xp.full(
                                                shape, 1, dtype=xp.int32, device=device
                                            )
                                        )
                                        - (
                                            xp.astype(
                                                _utils._cast_bool(
                                                    xp,
                                                    (rm)
                                                    <= (
                                                        xp.full(
                                                            shape,
                                                            9007199254740992,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                xp.int32,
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
                    shape=shape,
                    rm=rm,
                )

        cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0_1 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2_3_4_5,
            lambda shape, cond_0_0_0: ~(cond_0_0_0),
            cond_0_1_0_1,
            ...,
            shape=shape,
            cond_0_0_0=cond_0_0_0,
        )
        if xp.any(cond_0_1_0_1):
            rm = _utils._apply_where_with_out(
                xp,
                cond_0_1_0_1,
                lambda shape, rm: (
                    (rm)
                    - (
                        xp.astype(
                            (xp.full(shape, 1, dtype=xp.int32, device=device))
                            << (
                                xp.astype(
                                    _utils._cast_bool(
                                        xp,
                                        (rm)
                                        > (
                                            xp.full(
                                                shape,
                                                9007199254740992,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    xp.int32,
                                )
                            ),
                            xp.uint64,
                        )
                    )
                ),
                rm,
                ...,
                shape=shape,
                rm=rm,
            )

    cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1_2_3_4 = _utils._cast_bool(
        xp, (rm) >= (xp.full(shape, 9007199254740992, dtype=xp.uint64, device=device))
    )
    if xp.any(cond_0_1_2_3_4):
        rm = _utils._apply_where_with_out(
            xp,
            cond_0_1_2_3_4,
            lambda shape, rm: (
                (rm) >> (xp.full(shape, 1, dtype=xp.uint64, device=device))
            ),
            rm,
            ...,
            shape=shape,
            rm=rm,
        )
        re = _utils._apply_where_with_out(
            xp,
            cond_0_1_2_3_4,
            lambda shape, re: (re) + (xp.full(shape, 1, dtype=xp.int32, device=device)),
            re,
            ...,
            shape=shape,
            re=re,
        )

    e: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    e = xp.astype(
        ((be) - (xp.full(shape, 1, dtype=xp.int32, device=device))) + (re), xp.int64
    )
    xi = _utils._view_uint64_as_float64(
        xp,
        xp.astype(
            ((e) << (xp.full(shape, 52, dtype=xp.int64, device=device)))
            + (xp.astype(rm, xp.int64)),
            xp.uint64,
        ),
    )
    out = xi
    return out
    return out


def as_hypot_overflow[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    out = xp.full(shape, float("inf"), dtype=xp.float64, device=device)
    return out
    return out


def hypot[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly-rounded Euclidean distance function (hypot) for binary64 values."""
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
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xi: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xi = x
    yi: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yi = y
    ex: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ex = (_utils._view_float64_as_uint64(xp, xi)) & (
        xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device)
    )
    ey: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ey = (_utils._view_float64_as_uint64(xp, yi)) & (
        xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device)
    )
    x = xp.abs(x)
    y = xp.abs(y)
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
            lambda shape, ex, ey: (
                (
                    _utils._cast_bool(
                        xp,
                        (ex)
                        == (
                            xp.full(
                                shape,
                                9218868437227405312,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (ey)
                        == (
                            xp.full(
                                shape,
                                9218868437227405312,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            ex=ex,
            ey=ey,
        )
        if xp.any(cond):
            wx: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            wx = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, xi: (
                    (_utils._view_float64_as_uint64(xp, xi))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                ),
                wx,
                ...,
                shape=shape,
                xi=xi,
            )
            wy: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            wy = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, yi: (
                    (_utils._view_float64_as_uint64(xp, yi))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                ),
                wy,
                ...,
                shape=shape,
                yi=yi,
            )
            ninf: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            ninf = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, wx, wy: xp.astype(
                    (
                        _utils._cast_bool(
                            xp,
                            (wx)
                            == (
                                xp.full(
                                    shape,
                                    18437736874454810624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    )
                    ^ (
                        _utils._cast_bool(
                            xp,
                            (wy)
                            == (
                                xp.full(
                                    shape,
                                    18437736874454810624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    ),
                    xp.int32,
                ),
                ninf,
                ...,
                shape=shape,
                wx=wx,
                wy=wy,
            )
            nqnn: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            nqnn = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, wx, wy: xp.astype(
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (wx)
                                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
                            )
                            == (xp.full(shape, 4095, dtype=xp.uint64, device=device)),
                        )
                    )
                    ^ (
                        _utils._cast_bool(
                            xp,
                            (
                                (wy)
                                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
                            )
                            == (xp.full(shape, 4095, dtype=xp.uint64, device=device)),
                        )
                    ),
                    xp.int32,
                ),
                nqnn,
                ...,
                shape=shape,
                wx=wx,
                wy=wy,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ninf, nqnn: (
                    (
                        _utils._cast_bool(
                            xp,
                            (ninf)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (nqnn)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                shape=shape,
                ninf=ninf,
                nqnn=nqnn,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, wx, x, y: xp.where(
                        _utils._cast_bool(
                            xp,
                            (wx)
                            == (
                                xp.full(
                                    shape,
                                    18437736874454810624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        (x) * (x),
                        (y) * (y),
                    ),
                    out,
                    ...,
                    shape=shape,
                    wx=wx,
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
            out = _utils._apply_where_with_out(
                xp, cond, lambda shape, x, y: (x) + (y), out, ..., shape=shape, x=x, y=y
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
        u: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        u = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, y: xp.where(_utils._cast_bool(xp, (x) > (y)), x, y),
            u,
            ...,
            shape=shape,
            x=x,
            y=y,
        )
        v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, y: xp.where(_utils._cast_bool(xp, (x) > (y)), y, x),
            v,
            ...,
            shape=shape,
            x=x,
            y=y,
        )
        xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        xd = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, u: u, xd, ..., shape=shape, u=u
        )
        yd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yd = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v: v, yd, ..., shape=shape, v=v
        )
        ey = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yd: _utils._view_float64_as_uint64(xp, yd),
            ey,
            ...,
            shape=shape,
            yd=yd,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ey: _utils._cast_bool(
                xp,
                ((ey) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            ey=ey,
        )
        if xp.any(cond_0_1):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ey: _utils._cast_bool(
                    xp, (ey) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                ey=ey,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, xd: xd, out, ..., shape=shape, xd=xd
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            ex = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, xd: _utils._view_float64_as_uint64(xp, xd),
                ex,
                ...,
                shape=shape,
                xd=xd,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ex: _utils._cast_bool(
                    xp,
                    ((ex) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                ex=ex,
            )
            if xp.any(cond_0_0_1):
                flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = (
                    xp.zeros(shape, dtype=xp.uint8, device=device)
                )
                impure: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = (
                    xp.zeros(shape, dtype=xp.uint8, device=device)
                )
                impure = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: get_flags(xp, shape, device),
                    impure,
                    ...,
                    shape=shape,
                )
                flag = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, impure: impure,
                    flag,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, ex, ey, flag: as_hypot_denorm(
                        xp, shape, device, ex, ey, flag
                    ),
                    impure_0,
                    ...,
                    shape=shape,
                    ex=ex,
                    ey=ey,
                    flag=flag,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, impure_0: impure_0,
                    out,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            nz: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            nz = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ey: xp.astype(
                    _utils.count_leading_zeros_uint64(xp, ey), xp.int32
                ),
                nz,
                ...,
                shape=shape,
                ey=ey,
            )
            ey = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ey, nz: (
                    (ey)
                    << (
                        xp.astype(
                            (nz) - (xp.full(shape, 11, dtype=xp.int32, device=device)),
                            xp.uint64,
                        )
                    )
                ),
                ey,
                ...,
                shape=shape,
                ey=ey,
                nz=nz,
            )
            ey = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ey: (
                    (ey)
                    & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
                ),
                ey,
                ...,
                shape=shape,
                ey=ey,
            )
            ey = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ey, nz: (
                    (ey)
                    - (
                        xp.astype(
                            (
                                (xp.astype(nz, xp.int64))
                                - (xp.full(shape, 12, dtype=xp.int64, device=device))
                            )
                            << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                ),
                ey,
                ...,
                shape=shape,
                ey=ey,
                nz=nz,
            )
            t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ey: _utils._view_uint64_as_float64(xp, ey),
                t,
                ...,
                shape=shape,
                ey=ey,
            )
            yd = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, t: t, yd, ..., shape=shape, t=t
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
        de: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        de = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd, yd: (
                (_utils._view_float64_as_uint64(xp, xd))
                - (_utils._view_float64_as_uint64(xp, yd))
            ),
            de,
            ...,
            shape=shape,
            xd=xd,
            yd=yd,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, de: _utils._cast_bool(
                xp,
                (de)
                > (xp.full(shape, 121597189939003392, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            de=de,
        )
        if xp.any(cond_0_1_2):
            r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            r = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, v, u: _utils.mul_add_float64(
                    xp,
                    xp.full(
                        shape, 7.450580596923828e-9, dtype=xp.float64, device=device
                    ),
                    v,
                    u,
                ),
                r,
                ...,
                shape=shape,
                v=v,
                u=u,
            )
            out = _utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, r: r, out, ..., shape=shape, r=r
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
        off: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        off = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd: xp.astype(
                (xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device))
                - (
                    (_utils._view_float64_as_uint64(xp, xd))
                    & (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    )
                ),
                xp.int64,
            ),
            off,
            ...,
            shape=shape,
            xd=xd,
        )
        xd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd, off: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, xd)) + (xp.astype(off, xp.uint64)),
            ),
            xd,
            ...,
            shape=shape,
            xd=xd,
            off=off,
        )
        yd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yd, off: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, yd)) + (xp.astype(off, xp.uint64)),
            ),
            yd,
            ...,
            shape=shape,
            yd=yd,
            off=off,
        )
        x = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, xd: xd, x, ..., shape=shape, xd=xd
        )
        y = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, yd: yd, y, ..., shape=shape, yd=yd
        )
        x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
        )
        dx2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dx2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, x2: _utils.mul_add_float64(xp, x, x, -(x2)),
            dx2,
            ...,
            shape=shape,
            x=x,
            x2=x2,
        )
        y2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        y2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, y: (y) * (y), y2, ..., shape=shape, y=y
        )
        dy2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dy2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y, y2: _utils.mul_add_float64(xp, y, y, -(y2)),
            dy2,
            ...,
            shape=shape,
            y=y,
            y2=y2,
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
            lambda shape, x2, r2, y2, dx2, dy2: (
                (((x2) - (r2)) + (y2)) + ((dx2) + (dy2))
            ),
            dr2,
            ...,
            shape=shape,
            x2=x2,
            r2=r2,
            y2=y2,
            dx2=dx2,
            dy2=dy2,
        )
        th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        th = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r2: xp.sqrt(r2),
            th,
            ...,
            shape=shape,
            r2=r2,
        )
        rsqrt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rsqrt = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, th, ir2: (th) * (ir2),
            rsqrt,
            ...,
            shape=shape,
            th=th,
            ir2=ir2,
        )
        dz: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dz = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, dr2, th, r2: (
                (dr2) - (_utils.mul_add_float64(xp, th, th, -(r2)))
            ),
            dz,
            ...,
            shape=shape,
            dr2=dr2,
            th=th,
            r2=r2,
        )
        tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rsqrt, dz: (rsqrt) * (dz),
            tl,
            ...,
            shape=shape,
            rsqrt=rsqrt,
            dz=dz,
        )
        impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        e_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_tl = [tl]
        impure_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, th, tl, e_tl: fasttwosum(xp, shape, device, th, tl, e_tl),
            impure_0_1,
            ...,
            shape=shape,
            th=th,
            tl=tl,
            e_tl=e_tl,
        )
        tl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_tl: e_tl[0],
            tl,
            ...,
            shape=shape,
            e_tl=e_tl,
        )
        th = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1: impure_0_1,
            th,
            ...,
            shape=shape,
            impure_0_1=impure_0_1,
        )
        thd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        thd = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, th: th, thd, ..., shape=shape, th=th
        )
        tld: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tld = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tl: xp.abs(tl),
            tld,
            ...,
            shape=shape,
            tl=tl,
        )
        ex = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, thd: _utils._view_float64_as_uint64(xp, thd),
            ex,
            ...,
            shape=shape,
            thd=thd,
        )
        ey = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tld: _utils._view_float64_as_uint64(xp, tld),
            ey,
            ...,
            shape=shape,
            tld=tld,
        )
        ex = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ex: (
                (ex)
                & (xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device))
            ),
            ex,
            ...,
            shape=shape,
            ex=ex,
        )
        aidr: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        aidr = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ey, ex: (
                (
                    (ey)
                    + (
                        xp.full(
                            shape, 4602678819172646912, dtype=xp.uint64, device=device
                        )
                    )
                )
                - (ex)
            ),
            aidr,
            ...,
            shape=shape,
            ey=ey,
            ex=ex,
        )
        mid: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        mid = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aidr: (
                (
                    (
                        (aidr)
                        - (
                            xp.full(
                                shape,
                                4363988038922010624,
                                dtype=xp.uint64,
                                device=device,
                            )
                        )
                    )
                    + (xp.full(shape, 16, dtype=xp.uint64, device=device))
                )
                >> (xp.full(shape, 5, dtype=xp.uint64, device=device))
            ),
            mid,
            ...,
            shape=shape,
            aidr=aidr,
        )
        midm: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        midm = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aidr: (
                (
                    (
                        (aidr)
                        - (
                            xp.full(
                                shape,
                                4359484439294640128,
                                dtype=xp.uint64,
                                device=device,
                            )
                        )
                    )
                    + (xp.full(shape, 16, dtype=xp.uint64, device=device))
                )
                >> (xp.full(shape, 5, dtype=xp.uint64, device=device))
            ),
            midm,
            ...,
            shape=shape,
            aidr=aidr,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mid, midm, aidr: (
                (
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (mid)
                                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                            )
                        )
                        | (
                            _utils._cast_bool(
                                xp,
                                (midm)
                                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (aidr)
                            < (
                                xp.full(
                                    shape,
                                    4156822456062967808,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (aidr)
                        > (
                            xp.full(
                                shape,
                                4368491638549380992,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    )
                )
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            mid=mid,
            midm=midm,
            aidr=aidr,
        )
        if xp.any(cond_0_1_2_3):
            flag_0: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = (
                xp.zeros(shape, dtype=xp.uint8, device=device)
            )
            impure_0_1_2: _utils.ShapedArray[
                Shape, Device, _utils.floating_exception
            ] = xp.zeros(shape, dtype=xp.uint8, device=device)
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: get_flags(xp, shape, device),
                impure_0_1_2,
                ...,
                shape=shape,
            )
            flag_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, impure_0_1_2: impure_0_1_2,
                flag_0,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            impure_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x, y, flag_0: as_hypot_hard(
                    xp, shape, device, x, y, flag_0
                ),
                impure_0_1_2_3,
                ...,
                shape=shape,
                x=x,
                y=y,
                flag_0=flag_0,
            )
            thd = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                thd,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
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
        thd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, thd, off: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, thd)) - (xp.astype(off, xp.uint64)),
            ),
            thd,
            ...,
            shape=shape,
            thd=thd,
            off=off,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, thd: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, thd))
                >= (
                    xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            thd=thd,
        )
        if xp.any(cond_0_1_2_3_4):
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: as_hypot_overflow(xp, shape, device),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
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
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, thd: thd, out, ..., shape=shape, thd=thd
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
