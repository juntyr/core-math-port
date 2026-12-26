# Correctly-rounded Euclidean distance function (hypot) for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/c765931fb285b2f5143556ccfb19c711f4bf3272/src/binary16/hypot/hypotf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def is_qnan[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    u: utils.ShapedArray[Shape, Device, utils.uint16],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    u = xp.asarray(u, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    out = xp.astype(
        utils._cast_bool(
            xp,
            (xp.full((), 32256, dtype=xp.int32, device=device))
            <= (
                (xp.astype(u, xp.int32))
                & (xp.full((), 32767, dtype=xp.int32, device=device))
            ),
        ),
        xp.uint32,
    )
    return out
    return out


def is_inf[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    u: utils.ShapedArray[Shape, Device, utils.uint16],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    u = xp.asarray(u, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    out = xp.astype(
        (
            utils._cast_bool(
                xp,
                (xp.astype(u, xp.int32))
                == (xp.full((), 31744, dtype=xp.int32, device=device)),
            )
        )
        | (
            utils._cast_bool(
                xp,
                (xp.astype(u, xp.int32))
                == (xp.full((), 64512, dtype=xp.int32, device=device)),
            )
        ),
        xp.uint32,
    )
    return out
    return out


def hypot[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
    y: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded Euclidean distance function (hypot) for binary16 value."""
    xp = utils.array_namespace(x, y)  # type: ignore
    (
        x,
        y,
    ) = xp.broadcast_arrays(x, y)
    shape = x.shape
    device = x.device
    out = hypot_impl(xp, device, x, y)
    return xp.broadcast_to(out, shape)


def hypot_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
    y: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    sx: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    sx = x
    sy: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    sy = y
    tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tx = xp.astype(x, xp.float64)
    ty: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ty = xp.astype(y, xp.float64)
    ret: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ret = xp.sqrt(((tx) * (tx)) + ((ty) * (ty)))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sx: is_inf(xp, device, utils._view_float16_as_uint16(xp, sx)),
            tmp_0_1,
            ...,
            sx=sx,
        )
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sy: is_qnan(xp, device, utils._view_float16_as_uint16(xp, sy)),
            tmp_0_0,
            ...,
            sy=sy,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tmp_0_1, tmp_0_0: (
                (
                    utils._cast_bool(
                        xp, (tmp_0_1) != (xp.full((), 0, dtype=xp.int32, device=device))
                    )
                )
                & (
                    utils._cast_bool(
                        xp, (tmp_0_0) != (xp.full((), 0, dtype=xp.int32, device=device))
                    )
                )
            ),
            cond_0_1,
            ...,
            tmp_0_1=tmp_0_1,
            tmp_0_0=tmp_0_0,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tx: xp.astype((tx) * (tx), utils._float16(xp)),
                out,
                ...,
                tx=tx,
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
        tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_1_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sy: is_inf(xp, device, utils._view_float16_as_uint16(xp, sy)),
            tmp_0_1_0,
            ...,
            sy=sy,
        )
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sx: is_qnan(xp, device, utils._view_float16_as_uint16(xp, sx)),
            tmp_0_1_2,
            ...,
            sx=sx,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tmp_0_1_0, tmp_0_1_2: (
                (
                    utils._cast_bool(
                        xp,
                        (tmp_0_1_0) != (xp.full((), 0, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (tmp_0_1_2) != (xp.full((), 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2,
            ...,
            tmp_0_1_0=tmp_0_1_0,
            tmp_0_1_2=tmp_0_1_2,
        )
        if xp.any(cond_0_1_2):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda ty: xp.astype((ty) * (ty), utils._float16(xp)),
                out,
                ...,
                ty=ty,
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ret: xp.astype(ret, utils._float16(xp)),
            out,
            ...,
            ret=ret,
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
