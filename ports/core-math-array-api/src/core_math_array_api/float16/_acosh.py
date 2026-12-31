# Correctly-rounded hyperbolic arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acosh/acoshf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acosh"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[96]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.5686651, dtype=xp.float32, device=device),
                xp.full(shape, -0.20406784, dtype=xp.float32, device=device),
                xp.full(shape, 0.06586293, dtype=xp.float32, device=device),
                xp.full(shape, -0.019848116, dtype=xp.float32, device=device),
                xp.full(shape, 0.0039678975, dtype=xp.float32, device=device),
                xp.full(shape, -0.0003663957, dtype=xp.float32, device=device),
                xp.full(shape, 1.5574642, dtype=xp.float32, device=device),
                xp.full(shape, -0.17789198, dtype=xp.float32, device=device),
                xp.full(shape, 0.040755153, dtype=xp.float32, device=device),
                xp.full(shape, -0.007475457, dtype=xp.float32, device=device),
                xp.full(shape, 0.0008365489, dtype=xp.float32, device=device),
                xp.full(shape, -4.1387022e-5, dtype=xp.float32, device=device),
                xp.full(shape, 1.520742, dtype=xp.float32, device=device),
                xp.full(shape, -0.13373023, dtype=xp.float32, device=device),
                xp.full(shape, 0.018929964, dtype=xp.float32, device=device),
                xp.full(shape, -0.0019345833, dtype=xp.float32, device=device),
                xp.full(shape, 0.000115111645, dtype=xp.float32, device=device),
                xp.full(shape, -2.9588675e-6, dtype=xp.float32, device=device),
                xp.full(shape, 1.443163, dtype=xp.float32, device=device),
                xp.full(shape, -0.0860724, dtype=xp.float32, device=device),
                xp.full(shape, 0.006894034, dtype=xp.float32, device=device),
                xp.full(shape, -0.00037417497, dtype=xp.float32, device=device),
                xp.full(shape, 1.1520231e-5, dtype=xp.float32, device=device),
                xp.full(shape, -1.5130117e-7, dtype=xp.float32, device=device),
                xp.full(shape, 1.323024, dtype=xp.float32, device=device),
                xp.full(shape, -0.04863008, dtype=xp.float32, device=device),
                xp.full(shape, 0.002097279, dtype=xp.float32, device=device),
                xp.full(shape, -5.8952905e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.258334e-7, dtype=xp.float32, device=device),
                xp.full(shape, -6.157236e-9, dtype=xp.float32, device=device),
                xp.full(shape, 2.2129352, dtype=xp.float32, device=device),
                xp.full(shape, 0.11073285, dtype=xp.float32, device=device),
                xp.full(shape, -0.002420697, dtype=xp.float32, device=device),
                xp.full(shape, 3.4845594e-5, dtype=xp.float32, device=device),
                xp.full(shape, -2.787925e-7, dtype=xp.float32, device=device),
                xp.full(shape, 9.407374e-10, dtype=xp.float32, device=device),
                xp.full(shape, 2.9083622, dtype=xp.float32, device=device),
                xp.full(shape, 0.055276874, dtype=xp.float32, device=device),
                xp.full(shape, -0.0006036198, dtype=xp.float32, device=device),
                xp.full(shape, 4.341555e-6, dtype=xp.float32, device=device),
                xp.full(shape, -1.735847e-8, dtype=xp.float32, device=device),
                xp.full(shape, 2.927299e-11, dtype=xp.float32, device=device),
                xp.full(shape, 3.6022618, dtype=xp.float32, device=device),
                xp.full(shape, 0.027622402, dtype=xp.float32, device=device),
                xp.full(shape, -0.0001507548, dtype=xp.float32, device=device),
                xp.full(shape, 5.419646e-7, dtype=xp.float32, device=device),
                xp.full(shape, -1.0831095e-9, dtype=xp.float32, device=device),
                xp.full(shape, 9.130078e-13, dtype=xp.float32, device=device),
                xp.full(shape, 4.295682, dtype=xp.float32, device=device),
                xp.full(shape, 0.013807999, dtype=xp.float32, device=device),
                xp.full(shape, -3.767286e-5, dtype=xp.float32, device=device),
                xp.full(shape, 6.770567e-8, dtype=xp.float32, device=device),
                xp.full(shape, -6.7643925e-11, dtype=xp.float32, device=device),
                xp.full(shape, 2.8506104e-14, dtype=xp.float32, device=device),
                xp.full(shape, 4.9890437, dtype=xp.float32, device=device),
                xp.full(shape, 0.0069025666, dtype=xp.float32, device=device),
                xp.full(shape, -9.414391e-6, dtype=xp.float32, device=device),
                xp.full(shape, 8.458124e-9, dtype=xp.float32, device=device),
                xp.full(shape, -4.224395e-12, dtype=xp.float32, device=device),
                xp.full(shape, 8.899422e-16, dtype=xp.float32, device=device),
                xp.full(shape, 5.68227, dtype=xp.float32, device=device),
                xp.full(shape, 0.0034510333, dtype=xp.float32, device=device),
                xp.full(shape, -2.3532639e-6, dtype=xp.float32, device=device),
                xp.full(shape, 1.0570521e-9, dtype=xp.float32, device=device),
                xp.full(shape, -2.6395745e-13, dtype=xp.float32, device=device),
                xp.full(shape, 2.7802083e-17, dtype=xp.float32, device=device),
                xp.full(shape, 6.3755193, dtype=xp.float32, device=device),
                xp.full(shape, 0.0017253407, dtype=xp.float32, device=device),
                xp.full(shape, -5.881976e-7, dtype=xp.float32, device=device),
                xp.full(shape, 1.3209145e-10, dtype=xp.float32, device=device),
                xp.full(shape, -1.6490656e-14, dtype=xp.float32, device=device),
                xp.full(shape, 8.683833e-19, dtype=xp.float32, device=device),
                xp.full(shape, 7.0687494, dtype=xp.float32, device=device),
                xp.full(shape, 0.0008625986, dtype=xp.float32, device=device),
                xp.full(shape, -1.4702493e-7, dtype=xp.float32, device=device),
                xp.full(shape, 1.6507322e-11, dtype=xp.float32, device=device),
                xp.full(shape, -1.030326e-15, dtype=xp.float32, device=device),
                xp.full(shape, 2.712589e-20, dtype=xp.float32, device=device),
                xp.full(shape, 7.762014, dtype=xp.float32, device=device),
                xp.full(shape, 0.00043124807, dtype=xp.float32, device=device),
                xp.full(shape, -3.6747412e-8, dtype=xp.float32, device=device),
                xp.full(shape, 2.0626662e-12, dtype=xp.float32, device=device),
                xp.full(shape, -6.4364015e-17, dtype=xp.float32, device=device),
                xp.full(shape, 8.471657e-22, dtype=xp.float32, device=device),
                xp.full(shape, 8.455221, dtype=xp.float32, device=device),
                xp.full(shape, 0.00021561106, dtype=xp.float32, device=device),
                xp.full(shape, -9.185749e-9, dtype=xp.float32, device=device),
                xp.full(shape, 2.5778706e-13, dtype=xp.float32, device=device),
                xp.full(shape, -4.0217985e-18, dtype=xp.float32, device=device),
                xp.full(shape, 2.6466192e-23, dtype=xp.float32, device=device),
                xp.full(shape, 9.148413, dtype=xp.float32, device=device),
                xp.full(shape, 0.00010780076, dtype=xp.float32, device=device),
                xp.full(shape, -2.2962388e-9, dtype=xp.float32, device=device),
                xp.full(shape, 3.2219226e-14, dtype=xp.float32, device=device),
                xp.full(shape, -2.5131986e-19, dtype=xp.float32, device=device),
                xp.full(shape, 8.2689613e-25, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def acosh[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded hyperbolic arc-cosine for binary16 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acosh_impl(xp, shape, device, x)
    return out


def acosh_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    v: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = _utils._view_float32_as_uint32(xp, v)
    au: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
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
            lambda shape, au: _utils._cast_bool(
                xp, (au) >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, u, au: (
                    (
                        _utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full(
                                    shape, 2139095040, dtype=xp.uint32, device=device
                                )
                            ),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (
                                (au)
                                & (
                                    xp.full(
                                        shape, 8388607, dtype=xp.uint32, device=device
                                    )
                                )
                            )
                            != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                shape=shape,
                u=u,
                au=au,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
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
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u, au: (
                (
                    _utils._cast_bool(
                        xp,
                        (u)
                        >= (xp.full(shape, 2147483648, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (au)
                        <= (xp.full(shape, 1065353216, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            shape=shape,
            u=u,
            au=au,
        )
        if xp.any(cond_0_1):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1065353216, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(
                        shape, 0.0, dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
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
        i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: xp.astype(
                ((au) >> (xp.full(shape, 23, dtype=xp.uint32, device=device)))
                - (xp.full(shape, 127, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            i,
            ...,
            shape=shape,
            au=au,
        )
        t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        t = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v: v, t, ..., shape=shape, v=v
        )
        tt: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        tt = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), tt, ..., shape=shape, t=t
        )
        p: _utils.ShapedArray[Shape, Device, _utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        p = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 6, dtype=xp.uint64, device=device))
            ),
            p,
            ...,
            shape=shape,
            i=i,
        )
        c4: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p, t: _utils.mul_add_float32(
                xp,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                ),
                t,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                ),
            ),
            c4,
            ...,
            shape=shape,
            p=p,
            t=t,
        )
        c2: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p, t: _utils.mul_add_float32(
                xp,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                ),
                t,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                ),
            ),
            c2,
            ...,
            shape=shape,
            p=p,
            t=t,
        )
        c2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c4, tt, c2: _utils.mul_add_float32(xp, c4, tt, c2),
            c2,
            ...,
            shape=shape,
            c4=c4,
            tt=tt,
            c2=c2,
        )
        c0: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        c0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p, t: _utils.mul_add_float32(
                xp,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t,
                _utils._index_array(xp, _utils.Constant.eval(xp, device, clut), p),
            ),
            c0,
            ...,
            shape=shape,
            p=p,
            t=t,
        )
        y: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        y = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c2, tt, c0: _utils.mul_add_float32(xp, c2, tt, c0),
            y,
            ...,
            shape=shape,
            c2=c2,
            tt=tt,
            c0=c0,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: _utils._cast_bool(
                xp, (i) < (xp.full(shape, 5, dtype=xp.int32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            i=i,
        )
        if xp.any(cond_0_1_2):
            y = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, t, y: (
                    (
                        xp.sqrt(
                            (t) - (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                        )
                    )
                    * (y)
                ),
                y,
                ...,
                shape=shape,
                t=t,
                y=y,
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
        expr: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        expr = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, i: i, expr, ..., shape=shape, i=i
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 1, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1078075392, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, 1.7744138, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 3, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4):
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1092354048, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(
                        shape, 2.9677742, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1096769536, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(
                        shape, 3.3281252, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 4, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5):
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1103093760, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(
                        shape, 3.8701148, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1103118336, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(
                        shape, 3.8720691, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1104920576, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(
                        shape, 4.0058646, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1104396288, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(
                        shape, 3.968755, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 5, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            cond_0_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1110917120, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(
                        shape, 4.517585, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1111867392, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9,
                    lambda shape: xp.full(
                        shape, 4.5937543, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 6, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            cond_0_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1116274688, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape: xp.full(
                        shape, 4.9199276, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1117609984, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(
                        shape, 5.058591, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 7, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1128079360, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(
                        shape, 5.9355483, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 8, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1133002752, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(
                        shape, 6.300782, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1140432896, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(
                        shape, 6.9062533, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 9, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, u: _utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1144717312, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape: xp.full(
                        shape, 7.3105497, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 12, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, u: _utils._cast_bool(
                        xp,
                        (u)
                        == (xp.full(shape, 1169653760, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    ...,
                    shape=shape,
                    u=u,
                )
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    lambda shape: xp.full(
                        shape, 9.371098, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, expr: _utils._cast_bool(
                xp, (expr) == (xp.full(shape, 13, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
            ...,
            shape=shape,
            expr=expr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, u: _utils._cast_bool(
                        xp,
                        (u)
                        == (xp.full(shape, 1181982720, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                    ...,
                    shape=shape,
                    u=u,
                )
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17):
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                    lambda shape: xp.full(
                        shape, 10.34766, dtype=xp.float32, device=device
                    ),
                    y,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                r_return=r_return,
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
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, _utils._float16(xp)),
            out,
            ...,
            shape=shape,
            y=y,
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
