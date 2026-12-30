# Correctly-rounded true gamma function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary16/tgamma/tgammaf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tgamma"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[2]], utils.float32]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 5.877472e-39, dtype=xp.float32, device=device),
                xp.full(shape, -5.877472e-39, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def tgamma[Shape: tuple[int, ...], Device: utils.Device](
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded true gamma function for binary16 value."""
    xp = utils.array_namespace(xf16)
    (xf16,) = xp.broadcast_arrays(xf16)
    shape = xf16.shape
    device = xf16.device
    out = tgamma_impl(xp, shape, device, xf16)
    return out


def tgamma_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    xf16 = utils._copy_array(xp, xf16)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        shape, dtype=utils._float16(xp), device=device
    )
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
    )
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
            lambda shape, ax: utils._cast_bool(
                xp, (ax) >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    == (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0):
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, t: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, t))
                            >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, x: xp.astype((x) / (x), utils._float16(xp)),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x: xp.astype(x, utils._float16(xp)),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: xp.astype((x) + (x), utils._float16(xp)),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            z,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) <= (xp.full(shape, 1862270976, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2):
            d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            d = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, z: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.9890559953279725,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            - (
                                (
                                    xp.full(
                                        shape,
                                        0.9074790760808863,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (z)
                            )
                        )
                        * (z)
                    )
                    - (
                        xp.full(
                            shape, 0.5772156649015329, dtype=xp.float64, device=device
                        )
                    )
                ),
                d,
                ...,
                shape=shape,
                z=z,
            )
            f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, z, d: (
                    ((xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (z)) + (d)
                ),
                f,
                ...,
                shape=shape,
                z=z,
                d=d,
            )
            r: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
                shape, dtype=utils._float16(xp), device=device
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, f: xp.astype(f, utils._float16(xp)),
                r,
                ...,
                shape=shape,
                f=f,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, r: r, out, ..., shape=shape, r=r
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
        fx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        fx = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, x: xp.floor(x), fx, ..., shape=shape, x=x
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp, (x) >= (xp.full(shape, 9.2265625, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            x=x,
        )
        if xp.any(cond_0_1_2_3):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(
                    shape, float("inf"), dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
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
        k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fx: xp.astype(fx, xp.int32),
            k,
            ...,
            shape=shape,
            fx=fx,
        )
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fx, x: utils._cast_bool(xp, (fx) == (x)),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            fx=fx,
            x=x,
        )
        if xp.any(cond_0_1_2_3_4):
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, x: utils._cast_bool(
                    xp, (x) == (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: xp.astype(
                        (xp.full(shape, 1.0, dtype=xp.float32, device=device)) / (x),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, x: utils._cast_bool(
                    xp, (x) < (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
                t0,
                ...,
                shape=shape,
            )
            x0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
                x0,
                ...,
                shape=shape,
            )
            i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            i = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                i,
                ...,
                shape=shape,
            )
            r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                shape, dtype=xp.bool, device=device
            )
            r_break = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                r_break,
                ...,
                shape=shape,
            )
            cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                cond_nobreak,
                ...,
                shape=shape,
            )
            while True:
                if xp.any(cond_nobreak):
                    cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i, k: utils._cast_bool(xp, (i) >= (k)),
                        cond_0_0_1_2,
                        ...,
                        shape=shape,
                        i=i,
                        k=k,
                    )
                    if xp.any(cond_0_0_1_2):
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_0_1_2,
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
                    t0 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, t0, x0: (t0) * (x0),
                        t0,
                        ...,
                        shape=shape,
                        t0=t0,
                        x0=x0,
                    )
                    i = utils._apply_where_with_out(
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
                    x0 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, x0: (
                            (x0)
                            + (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        ),
                        x0,
                        ...,
                        shape=shape,
                        x0=x0,
                    )

                if xp.all(r_break):
                    break

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, t0: xp.astype(t0, utils._float16(xp)),
                out,
                ...,
                shape=shape,
                t0=t0,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp, (x) < (xp.full(shape, -16.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            x=x,
        )
        if xp.any(cond_0_1_2_3_4_5):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, k: xp.astype(
                    (xp.full(shape, 5.877472e-39, dtype=xp.float32, device=device))
                    * (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (k)
                                & (xp.full(shape, 1, dtype=xp.int32, device=device)),
                                xp.uint64,
                            ),
                        )
                    ),
                    utils._float16(xp),
                ),
                out,
                ...,
                shape=shape,
                k=k,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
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
        m: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: (
                (z) - (xp.full(shape, 2.875, dtype=xp.float64, device=device))
            ),
            m,
            ...,
            shape=shape,
            z=z,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, m: xp.round(m), i_0, ..., shape=shape, m=m
        )
        step: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        step = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i_0: xp.copysign(
                xp.full(shape, 1.0, dtype=xp.float64, device=device), i_0
            ),
            step,
            ...,
            shape=shape,
            i_0=i_0,
        )
        d_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m, i_0: (m) - (i_0),
            d_0,
            ...,
            shape=shape,
            m=m,
            i_0=i_0,
        )
        d2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d_0: (d_0) * (d_0),
            d2,
            ...,
            shape=shape,
            d_0=d_0,
        )
        d4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d2: (d2) * (d2),
            d4,
            ...,
            shape=shape,
            d2=d2,
        )
        d8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d8 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d4: (d4) * (d4),
            d8,
            ...,
            shape=shape,
            d4=d4,
        )
        f_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        f_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d_0, d2, d4, d8: (
                (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    1.7877108988969403,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (d_0)
                                * (
                                    xp.full(
                                        shape,
                                        1.5591939012079508,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (d2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        1.0510493266811867,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            shape,
                                            0.47065801829337245,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                    + (
                        (d4)
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.18881863831977497,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            shape,
                                            0.058831548411746724,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (d2)
                                * (
                                    (
                                        xp.full(
                                            shape,
                                            0.017825943652294146,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (d_0)
                                        * (
                                            xp.full(
                                                shape,
                                                0.004228758148929772,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
                + (
                    (d8)
                    * (
                        (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.001097917853717287,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            shape,
                                            0.00019456568933897892,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (d2)
                                * (
                                    (
                                        xp.full(
                                            shape,
                                            5.197131759674315e-5,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (d_0)
                                        * (
                                            xp.full(
                                                shape,
                                                4.914144140610218e-6,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                        + (
                            (d4)
                            * (
                                (
                                    (
                                        xp.full(
                                            shape,
                                            2.437173471710669e-6,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (d_0)
                                        * (
                                            xp.full(
                                                shape,
                                                -1.4461519623063317e-7,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (d2)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                1.8260131876052383e-7,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (d_0)
                                            * (
                                                xp.full(
                                                    shape,
                                                    -4.919948895618967e-8,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            ),
            f_0,
            ...,
            shape=shape,
            d_0=d_0,
            d2=d2,
            d4=d4,
            d8=d8,
        )
        jm: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        jm = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i_0: xp.astype(xp.abs(i_0), xp.int32),
            jm,
            ...,
            shape=shape,
            i_0=i_0,
        )
        w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        w = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
            w,
            ...,
            shape=shape,
        )
        cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jm: utils._cast_bool(
                xp, (jm) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            jm=jm,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            z = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, z, step: (
                    (z)
                    - (
                        (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                        + (
                            (step)
                            * (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                        )
                    )
                ),
                z,
                ...,
                shape=shape,
                z=z,
                step=step,
            )
            w = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5_6, lambda shape, z: z, w, ..., shape=shape, z=z
            )
            j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            j = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, jm: (
                    (jm) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                j,
                ...,
                shape=shape,
                jm=jm,
            )
            break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                shape, dtype=xp.bool, device=device
            )
            break_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                break_0,
                ...,
                shape=shape,
            )
            cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_nobreak_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                cond_nobreak_0,
                ...,
                shape=shape,
            )
            while True:
                if xp.any(cond_nobreak_0):
                    cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak_0,
                        lambda shape, j: utils._cast_bool(
                            xp,
                            (j) == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0_1_2_3,
                        ...,
                        shape=shape,
                        j=j,
                    )
                    if xp.any(cond_0_0_1_2_3):
                        break_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            break_0,
                            ...,
                            shape=shape,
                        )
                        if xp.all(break_0):
                            break

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            shape=shape,
                        )

                    cond_nobreak_0 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak_0,
                        lambda shape, break_0: ~(break_0),
                        cond_nobreak_0,
                        ...,
                        shape=shape,
                        break_0=break_0,
                    )
                    z = utils._apply_where_with_out(
                        xp,
                        cond_nobreak_0,
                        lambda shape, z, step: (z) - (step),
                        z,
                        ...,
                        shape=shape,
                        z=z,
                        step=step,
                    )
                    w = utils._apply_where_with_out(
                        xp,
                        cond_nobreak_0,
                        lambda shape, w, z: (w) * (z),
                        w,
                        ...,
                        shape=shape,
                        w=w,
                        z=z,
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond_nobreak_0,
                        lambda shape, j: (
                            (j) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                        ),
                        j,
                        ...,
                        shape=shape,
                        j=j,
                    )

                if xp.all(break_0):
                    break

            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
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
        cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i_0: utils._cast_bool(
                xp, (i_0) <= (xp.full(shape, -0.5, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            i_0=i_0,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            w = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, w: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (w)
                ),
                w,
                ...,
                shape=shape,
                w=w,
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
        f_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f_0, w: (f_0) * (w),
            f_0,
            ...,
            shape=shape,
            f_0=f_0,
            w=w,
        )
        r_0: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
            shape, dtype=utils._float16(xp), device=device
        )
        r_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f_0: xp.astype(f_0, utils._float16(xp)),
            r_0,
            ...,
            shape=shape,
            f_0=f_0,
        )
        out = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r_0: r_0, out, ..., shape=shape, r_0=r_0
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
    print("not all control flow returned in cr_tgammaf16\n", end="")
    raise RuntimeError()
