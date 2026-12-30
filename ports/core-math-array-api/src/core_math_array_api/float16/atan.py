# Correctly-rounded arc-tangent for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan/atanf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[21]], utils.float32]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.9999999, dtype=xp.float32, device=device),
                xp.full(shape, -0.33332986, dtype=xp.float32, device=device),
                xp.full(shape, 0.19961715, dtype=xp.float32, device=device),
                xp.full(shape, -0.13109651, dtype=xp.float32, device=device),
                xp.full(shape, 7.655292e-5, dtype=xp.float32, device=device),
                xp.full(shape, 0.9981035, dtype=xp.float32, device=device),
                xp.full(shape, 0.017510962, dtype=xp.float32, device=device),
                xp.full(shape, -0.4130729, dtype=xp.float32, device=device),
                xp.full(shape, 0.18841027, dtype=xp.float32, device=device),
                xp.full(shape, -0.006188768, dtype=xp.float32, device=device),
                xp.full(shape, 1.0456156, dtype=xp.float32, device=device),
                xp.full(shape, -0.11873139, dtype=xp.float32, device=device),
                xp.full(shape, -0.23781338, dtype=xp.float32, device=device),
                xp.full(shape, 0.10300782, dtype=xp.float32, device=device),
                xp.full(shape, -0.0307224, dtype=xp.float32, device=device),
                xp.full(shape, 1.176713, dtype=xp.float32, device=device),
                xp.full(shape, -0.38294777, dtype=xp.float32, device=device),
                xp.full(shape, 0.00022199114, dtype=xp.float32, device=device),
                xp.full(shape, 0.022133447, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def atan[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded arc-tangent for binary16 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = atan_impl(xp, shape, device, x)
    return out


def atan_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        shape, dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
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
            lambda shape, au: utils._cast_bool(
                xp, (au) >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, u: xp.astype(
                        xp.where(
                            utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        shape,
                                        2139095040,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            ),
                            xp.full(shape, 1.5707964, dtype=xp.float32, device=device),
                            xp.full(shape, -1.5707964, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    u=u,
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
                xp, cond, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
        t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        t = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v: v, t, ..., shape=shape, v=v
        )
        neg: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        neg = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: xp.astype(
                (u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)), xp.int32
            ),
            neg,
            ...,
            shape=shape,
            u=u,
        )
        s: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, neg: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), xp.astype(neg, xp.uint64)
            ),
            s,
            ...,
            shape=shape,
            neg=neg,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t, s: (t) * (s),
            t,
            ...,
            shape=shape,
            t=t,
            s=s,
        )
        reduce: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        reduce = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: xp.astype(
                utils._cast_bool(
                    xp,
                    (au) > (xp.full(shape, 1065353216, dtype=xp.uint32, device=device)),
                ),
                xp.int32,
            ),
            reduce,
            ...,
            shape=shape,
            au=au,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, reduce: utils._cast_bool(
                xp, (reduce) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            reduce=reduce,
        )
        if xp.any(cond_0_1):
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t: (
                    (xp.full(shape, 1.0, dtype=xp.float32, device=device)) / (t)
                ),
                t,
                ...,
                shape=shape,
                t=t,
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
        p: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), tt, ..., shape=shape, t=t
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: utils._cast_bool(
                xp, (t) <= (xp.full(shape, 0.25, dtype=xp.float32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            t=t,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0):
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, reduce, t: (
                    (
                        utils._cast_bool(
                            xp,
                            (reduce)
                            == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (t)
                            <= (
                                xp.full(
                                    shape, 0.028396606, dtype=xp.float32, device=device
                                )
                            ),
                        )
                    )
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                reduce=reduce,
                t=t,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au: utils._cast_bool(
                        xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_0, lambda shape, x: x, out, ..., shape=shape, x=x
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

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, s, t: (s) * (t),
                    t,
                    ...,
                    shape=shape,
                    s=s,
                    t=t,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, t: xp.astype(
                        utils.mul_add_float32(
                            xp,
                            t,
                            xp.full(
                                shape, -1.1920929e-7, dtype=xp.float32, device=device
                            ),
                            t,
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    t=t,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1045864448, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 0.20660402, dtype=xp.float32, device=device),
                            xp.full(
                                shape, -0.20660402, dtype=xp.float32, device=device
                            ),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1091944448, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 1.4643553, dtype=xp.float32, device=device),
                            xp.full(shape, -1.4643553, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    == (xp.full(shape, 1120083968, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, au, u: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            xp.full(shape, 1.5605468, dtype=xp.float32, device=device),
                            xp.full(shape, -1.5605468, dtype=xp.float32, device=device),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            p = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, 2, dtype=xp.uint64, device=device),
                p,
                ...,
                shape=shape,
            )
            c5 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tt: utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.13109651, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.19961715, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                shape=shape,
                tt=tt,
            )
            c1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tt: utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.33332986, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.9999999, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                shape=shape,
                tt=tt,
            )
            c1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, c5, tt, c1: utils.mul_add_float32(
                    xp, c5, (tt) * (tt), c1
                ),
                c1,
                ...,
                shape=shape,
                c5=c5,
                tt=tt,
                c1=c1,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t, c1: (t) * (c1),
                y,
                ...,
                shape=shape,
                t=t,
                c1=c1,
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
        cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1):
            p = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t: xp.where(
                    utils._cast_bool(
                        xp,
                        (t) <= (xp.full(shape, 0.5, dtype=xp.float32, device=device)),
                    ),
                    xp.full(shape, 6, dtype=xp.uint64, device=device),
                    xp.where(
                        utils._cast_bool(
                            xp,
                            (t)
                            <= (xp.full(shape, 0.75, dtype=xp.float32, device=device)),
                        ),
                        xp.full(shape, 11, dtype=xp.uint64, device=device),
                        xp.full(shape, 16, dtype=xp.uint64, device=device),
                    ),
                ),
                p,
                ...,
                shape=shape,
                t=t,
            )
            c3 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, p, t: utils.mul_add_float32(
                    xp,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                    ),
                ),
                c3,
                ...,
                shape=shape,
                p=p,
                t=t,
            )
            c2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, c3, t, p: utils.mul_add_float32(
                    xp,
                    c3,
                    t,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                    ),
                ),
                c2,
                ...,
                shape=shape,
                c3=c3,
                t=t,
                p=p,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, p, t: utils.mul_add_float32(
                    xp,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    utils._index_array(xp, utils.Constant.eval(xp, device, clut), p),
                ),
                y,
                ...,
                shape=shape,
                p=p,
                t=t,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, c2, tt, y: utils.mul_add_float32(xp, c2, tt, y),
                y,
                ...,
                shape=shape,
                c2=c2,
                tt=tt,
                y=y,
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
            lambda shape, reduce: utils._cast_bool(
                xp, (reduce) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            reduce=reduce,
        )
        if xp.any(cond_0_1_2_3):
            y = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: (
                    (xp.full(shape, 1.5707964, dtype=xp.float32, device=device)) - (y)
                ),
                y,
                ...,
                shape=shape,
                y=y,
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
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, neg: utils._cast_bool(
                xp, (neg) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            neg=neg,
        )
        if xp.any(cond_0_1_2_3_4):
            y = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4, lambda shape, y: -(y), y, ..., shape=shape, y=y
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
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, utils._float16(xp)),
            out,
            ...,
            shape=shape,
            y=y,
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
    print("not all control flow returned in cr_atanf16\n", end="")
    raise RuntimeError()
