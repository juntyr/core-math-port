# Correctly-rounded reciprocal square root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/e362598277cb03efd5de6e4fb78cea830a10f1a6/src/binary32/rsqrt/rsqrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def rsqrt[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded reciprocal square root of binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = rsqrt_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def rsqrt_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xd = xp.astype(x, xp.float64)
    ix: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ix = x
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix: (
                (
                    utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, ix))
                        >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, ix))
                        == (xp.full((), 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            ix=ix,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, ix))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda x: (xp.full((), 1.0, dtype=xp.float32, device=device)) / (x),
                    out,
                    ...,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, ix))
                        >> (xp.full((), 31, dtype=xp.uint32, device=device))
                    )
                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2_3):
                ix = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda ix: utils._view_uint32_as_float32(
                        xp,
                        (utils._view_float32_as_uint32(xp, ix))
                        & (xp.full((), 2147483647, dtype=xp.uint32, device=device)),
                    ),
                    ix,
                    ...,
                    ix=ix,
                )
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda ix: utils._cast_bool(
                        xp,
                        (utils._view_float32_as_uint32(xp, ix))
                        > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    ix=ix,
                )
                if xp.any(cond_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3_4, lambda x: (x) + (x), out, ..., x=x
                    )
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

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3,
                    ...,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), float("nan"), dtype=xp.float32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, ix))
                        << (xp.full((), 9, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), 0.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
            )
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        c: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), 1.0, dtype=xp.float64, device=device),
            c,
            ...,
        )
        sq: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sq = utils._apply_where_with_out(
            xp, cond_0, lambda xd: xp.sqrt(xd), sq, ..., xd=xd
        )
        m: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix: (
                (utils._view_float32_as_uint32(xp, ix))
                << (xp.full((), 8, dtype=xp.uint32, device=device))
            ),
            m,
            ...,
            ix=ix,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix, m: (
                (
                    (
                        utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, ix))
                            == (xp.full((), 3112490, dtype=xp.uint32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (m)
                            == (
                                xp.full((), 3187189760, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (m)
                        == (xp.full((), 1438104832, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1_2_0,
            ...,
            ix=ix,
            m=m,
        )
        if xp.any(cond_0_1_2_0):
            c = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full(
                    (), 0.9999999999999998, dtype=xp.float64, device=device
                ),
                c,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sq, c, xd: xp.astype((sq) * ((c) / (xd)), xp.float32),
            out,
            ...,
            sq=sq,
            c=c,
            xd=xd,
        )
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

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
