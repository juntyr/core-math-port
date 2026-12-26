# Correctly-rounded hyperbolic arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acosh/acoshf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[96]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.5686651, dtype=xp.float32, device=device),
            xp.full((), -0.20406784, dtype=xp.float32, device=device),
            xp.full((), 0.06586293, dtype=xp.float32, device=device),
            xp.full((), -0.019848116, dtype=xp.float32, device=device),
            xp.full((), 0.0039678975, dtype=xp.float32, device=device),
            xp.full((), -0.0003663957, dtype=xp.float32, device=device),
            xp.full((), 1.5574642, dtype=xp.float32, device=device),
            xp.full((), -0.17789198, dtype=xp.float32, device=device),
            xp.full((), 0.040755153, dtype=xp.float32, device=device),
            xp.full((), -0.007475457, dtype=xp.float32, device=device),
            xp.full((), 0.0008365489, dtype=xp.float32, device=device),
            xp.full((), -4.1387022e-5, dtype=xp.float32, device=device),
            xp.full((), 1.520742, dtype=xp.float32, device=device),
            xp.full((), -0.13373023, dtype=xp.float32, device=device),
            xp.full((), 0.018929964, dtype=xp.float32, device=device),
            xp.full((), -0.0019345833, dtype=xp.float32, device=device),
            xp.full((), 0.000115111645, dtype=xp.float32, device=device),
            xp.full((), -2.9588675e-6, dtype=xp.float32, device=device),
            xp.full((), 1.443163, dtype=xp.float32, device=device),
            xp.full((), -0.0860724, dtype=xp.float32, device=device),
            xp.full((), 0.006894034, dtype=xp.float32, device=device),
            xp.full((), -0.00037417497, dtype=xp.float32, device=device),
            xp.full((), 1.1520231e-5, dtype=xp.float32, device=device),
            xp.full((), -1.5130117e-7, dtype=xp.float32, device=device),
            xp.full((), 1.323024, dtype=xp.float32, device=device),
            xp.full((), -0.04863008, dtype=xp.float32, device=device),
            xp.full((), 0.002097279, dtype=xp.float32, device=device),
            xp.full((), -5.8952905e-5, dtype=xp.float32, device=device),
            xp.full((), 9.258334e-7, dtype=xp.float32, device=device),
            xp.full((), -6.157236e-9, dtype=xp.float32, device=device),
            xp.full((), 2.2129352, dtype=xp.float32, device=device),
            xp.full((), 0.11073285, dtype=xp.float32, device=device),
            xp.full((), -0.002420697, dtype=xp.float32, device=device),
            xp.full((), 3.4845594e-5, dtype=xp.float32, device=device),
            xp.full((), -2.787925e-7, dtype=xp.float32, device=device),
            xp.full((), 9.407374e-10, dtype=xp.float32, device=device),
            xp.full((), 2.9083622, dtype=xp.float32, device=device),
            xp.full((), 0.055276874, dtype=xp.float32, device=device),
            xp.full((), -0.0006036198, dtype=xp.float32, device=device),
            xp.full((), 4.341555e-6, dtype=xp.float32, device=device),
            xp.full((), -1.735847e-8, dtype=xp.float32, device=device),
            xp.full((), 2.927299e-11, dtype=xp.float32, device=device),
            xp.full((), 3.6022618, dtype=xp.float32, device=device),
            xp.full((), 0.027622402, dtype=xp.float32, device=device),
            xp.full((), -0.0001507548, dtype=xp.float32, device=device),
            xp.full((), 5.419646e-7, dtype=xp.float32, device=device),
            xp.full((), -1.0831095e-9, dtype=xp.float32, device=device),
            xp.full((), 9.130078e-13, dtype=xp.float32, device=device),
            xp.full((), 4.295682, dtype=xp.float32, device=device),
            xp.full((), 0.013807999, dtype=xp.float32, device=device),
            xp.full((), -3.767286e-5, dtype=xp.float32, device=device),
            xp.full((), 6.770567e-8, dtype=xp.float32, device=device),
            xp.full((), -6.7643925e-11, dtype=xp.float32, device=device),
            xp.full((), 2.8506104e-14, dtype=xp.float32, device=device),
            xp.full((), 4.9890437, dtype=xp.float32, device=device),
            xp.full((), 0.0069025666, dtype=xp.float32, device=device),
            xp.full((), -9.414391e-6, dtype=xp.float32, device=device),
            xp.full((), 8.458124e-9, dtype=xp.float32, device=device),
            xp.full((), -4.224395e-12, dtype=xp.float32, device=device),
            xp.full((), 8.899422e-16, dtype=xp.float32, device=device),
            xp.full((), 5.68227, dtype=xp.float32, device=device),
            xp.full((), 0.0034510333, dtype=xp.float32, device=device),
            xp.full((), -2.3532639e-6, dtype=xp.float32, device=device),
            xp.full((), 1.0570521e-9, dtype=xp.float32, device=device),
            xp.full((), -2.6395745e-13, dtype=xp.float32, device=device),
            xp.full((), 2.7802083e-17, dtype=xp.float32, device=device),
            xp.full((), 6.3755193, dtype=xp.float32, device=device),
            xp.full((), 0.0017253407, dtype=xp.float32, device=device),
            xp.full((), -5.881976e-7, dtype=xp.float32, device=device),
            xp.full((), 1.3209145e-10, dtype=xp.float32, device=device),
            xp.full((), -1.6490656e-14, dtype=xp.float32, device=device),
            xp.full((), 8.683833e-19, dtype=xp.float32, device=device),
            xp.full((), 7.0687494, dtype=xp.float32, device=device),
            xp.full((), 0.0008625986, dtype=xp.float32, device=device),
            xp.full((), -1.4702493e-7, dtype=xp.float32, device=device),
            xp.full((), 1.6507322e-11, dtype=xp.float32, device=device),
            xp.full((), -1.030326e-15, dtype=xp.float32, device=device),
            xp.full((), 2.712589e-20, dtype=xp.float32, device=device),
            xp.full((), 7.762014, dtype=xp.float32, device=device),
            xp.full((), 0.00043124807, dtype=xp.float32, device=device),
            xp.full((), -3.6747412e-8, dtype=xp.float32, device=device),
            xp.full((), 2.0626662e-12, dtype=xp.float32, device=device),
            xp.full((), -6.4364015e-17, dtype=xp.float32, device=device),
            xp.full((), 8.471657e-22, dtype=xp.float32, device=device),
            xp.full((), 8.455221, dtype=xp.float32, device=device),
            xp.full((), 0.00021561106, dtype=xp.float32, device=device),
            xp.full((), -9.185749e-9, dtype=xp.float32, device=device),
            xp.full((), 2.5778706e-13, dtype=xp.float32, device=device),
            xp.full((), -4.0217985e-18, dtype=xp.float32, device=device),
            xp.full((), 2.6466192e-23, dtype=xp.float32, device=device),
            xp.full((), 9.148413, dtype=xp.float32, device=device),
            xp.full((), 0.00010780076, dtype=xp.float32, device=device),
            xp.full((), -2.2962388e-9, dtype=xp.float32, device=device),
            xp.full((), 3.2219226e-14, dtype=xp.float32, device=device),
            xp.full((), -2.5131986e-19, dtype=xp.float32, device=device),
            xp.full((), 8.2689613e-25, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


def acosh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded hyperbolic arc-cosine for binary16 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acosh_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def acosh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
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
            lambda au: utils._cast_bool(
                xp, (au) >= (xp.full((), 2139095040, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            au=au,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda u, au: (
                    (
                        utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (
                                (au)
                                & (xp.full((), 8388607, dtype=xp.uint32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_1_2,
                ...,
                u=u,
                au=au,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda x: (x) + (x), out, ..., x=x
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
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full(
                    (), float("nan"), dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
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
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda u, au: (
                (
                    utils._cast_bool(
                        xp,
                        (u)
                        >= (xp.full((), 2147483648, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (au)
                        <= (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1_2_0,
            ...,
            u=u,
            au=au,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1065353216, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), 0.0, dtype=utils._float16(xp), device=device),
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

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full(
                    (), float("nan"), dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda au: xp.astype(
                ((au) >> (xp.full((), 23, dtype=xp.uint32, device=device)))
                - (xp.full((), 127, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            i,
            ...,
            au=au,
        )
        t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        t = utils._apply_where_with_out(xp, cond_0, lambda v: v, t, ..., v=v)
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(xp, cond_0, lambda t: (t) * (t), tt, ..., t=t)
        p: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda i: (
                (xp.astype(i, xp.uint64))
                * (xp.full((), 6, dtype=xp.uint64, device=device))
            ),
            p,
            ...,
            i=i,
        )
        c4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda p, t: utils.mul_add_float32(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full((), 5, dtype=xp.uint64, device=device)),
                ),
                t,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full((), 4, dtype=xp.uint64, device=device)),
                ),
            ),
            c4,
            ...,
            p=p,
            t=t,
        )
        c2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda p, t: utils.mul_add_float32(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full((), 3, dtype=xp.uint64, device=device)),
                ),
                t,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full((), 2, dtype=xp.uint64, device=device)),
                ),
            ),
            c2,
            ...,
            p=p,
            t=t,
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda c4, tt, c2: utils.mul_add_float32(xp, c4, tt, c2),
            c2,
            ...,
            c4=c4,
            tt=tt,
            c2=c2,
        )
        c0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda p, t: utils.mul_add_float32(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                t,
                utils._index_array(xp, utils.Constant.eval(xp, device, clut), p),
            ),
            c0,
            ...,
            p=p,
            t=t,
        )
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        y = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda c2, tt, c0: utils.mul_add_float32(xp, c2, tt, c0),
            y,
            ...,
            c2=c2,
            tt=tt,
            c0=c0,
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda i: utils._cast_bool(
                xp, (i) < (xp.full((), 5, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_0,
            ...,
            i=i,
        )
        if xp.any(cond_0_1_2_3_0):
            y = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda t, y: (
                    (xp.sqrt((t) - (xp.full((), 1.0, dtype=xp.float32, device=device))))
                    * (y)
                ),
                y,
                ...,
                t=t,
                y=y,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        expr: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        expr = utils._apply_where_with_out(xp, cond_0, lambda i: i, expr, ..., i=i)
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 1, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4):
            cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1078075392, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), 1.7744138, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 3, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_0,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_0):
            cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1092354048, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda: xp.full((), 2.9677742, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1096769536, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda: xp.full((), 3.3281252, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 4, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_0,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_0):
            cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1103093760, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_0,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_0):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0,
                    lambda: xp.full((), 3.8701148, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1103118336, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda: xp.full((), 3.8720691, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1104920576, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9,
                    lambda: xp.full((), 4.0058646, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1104396288, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda: xp.full((), 3.968755, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 5, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_0_1,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
            cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1110917120, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_0,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda: xp.full((), 4.517585, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1111867392, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_0,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    lambda: xp.full((), 4.5937543, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_0_1,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 6, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_0_1,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1):
            cond_0_1_2_3_4_5_6_7_8_9_0_1: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1116274688, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_0_1,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    lambda: xp.full((), 4.9199276, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10_0: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1117609984, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_0,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                    lambda: xp.full((), 5.058591, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_0_1,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_9_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 7, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2):
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1128079360, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0_1):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                    lambda: xp.full((), 5.9355483, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 8, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2):
            cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1133002752, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda: xp.full((), 6.300782, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1140432896, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda: xp.full((), 6.9062533, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_0: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 9, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_0):
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1144717312, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                    lambda: xp.full((), 7.3105497, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 12, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1):
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1169653760, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda: xp.full((), 9.371098, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0_1,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda expr: utils._cast_bool(
                xp, (expr) == (xp.full((), 13, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
            ...,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0):
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1181982720, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                u=u,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda: xp.full((), 10.34766, dtype=xp.float32, device=device),
                    y,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda y: xp.astype(y, utils._float16(xp)), out, ..., y=y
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
