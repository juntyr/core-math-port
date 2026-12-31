# Correctly-rounded hyperbolic arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinh/asinhf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["asinh"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[142]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0000001, dtype=xp.float32, device=device),
                xp.full(shape, -0.16666572, dtype=xp.float32, device=device),
                xp.full(shape, 0.07489456, dtype=xp.float32, device=device),
                xp.full(shape, -0.041408036, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
                xp.full(shape, 1.0000001, dtype=xp.float32, device=device),
                xp.full(shape, -0.16666572, dtype=xp.float32, device=device),
                xp.full(shape, 0.07489456, dtype=xp.float32, device=device),
                xp.full(shape, -0.041408036, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 1.0981862e-5, dtype=xp.float32, device=device),
                xp.full(shape, 0.9997988, dtype=xp.float32, device=device),
                xp.full(shape, 0.0014901536, dtype=xp.float32, device=device),
                xp.full(shape, -0.17213526, dtype=xp.float32, device=device),
                xp.full(shape, 0.008704044, dtype=xp.float32, device=device),
                xp.full(shape, 0.07894805, dtype=xp.float32, device=device),
                xp.full(shape, -0.036179464, dtype=xp.float32, device=device),
                xp.full(shape, 0.0011450264, dtype=xp.float32, device=device),
                xp.full(shape, 0.9879565, dtype=xp.float32, device=device),
                xp.full(shape, 0.053792343, dtype=xp.float32, device=device),
                xp.full(shape, -0.29757172, dtype=xp.float32, device=device),
                xp.full(shape, 0.18148716, dtype=xp.float32, device=device),
                xp.full(shape, -0.050944474, dtype=xp.float32, device=device),
                xp.full(shape, 0.0055088997, dtype=xp.float32, device=device),
                xp.full(shape, -0.017034091, dtype=xp.float32, device=device),
                xp.full(shape, 1.0762161, dtype=xp.float32, device=device),
                xp.full(shape, -0.123211, dtype=xp.float32, device=device),
                xp.full(shape, -0.11095558, dtype=xp.float32, device=device),
                xp.full(shape, 0.07353019, dtype=xp.float32, device=device),
                xp.full(shape, -0.019101655, dtype=xp.float32, device=device),
                xp.full(shape, 0.0019296271, dtype=xp.float32, device=device),
                xp.full(shape, -0.07262002, dtype=xp.float32, device=device),
                xp.full(shape, 1.2651182, dtype=xp.float32, device=device),
                xp.full(shape, -0.3920521, dtype=xp.float32, device=device),
                xp.full(shape, 0.09427462, dtype=xp.float32, device=device),
                xp.full(shape, -0.015102643, dtype=xp.float32, device=device),
                xp.full(shape, 0.0014205765, dtype=xp.float32, device=device),
                xp.full(shape, -5.914942e-5, dtype=xp.float32, device=device),
                xp.full(shape, 0.17535912, dtype=xp.float32, device=device),
                xp.full(shape, 0.9193336, dtype=xp.float32, device=device),
                xp.full(shape, -0.18639794, dtype=xp.float32, device=device),
                xp.full(shape, 0.027407823, dtype=xp.float32, device=device),
                xp.full(shape, -0.0025648104, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001364624, dtype=xp.float32, device=device),
                xp.full(shape, -3.1396107e-6, dtype=xp.float32, device=device),
                xp.full(shape, 0.7177639, dtype=xp.float32, device=device),
                xp.full(shape, 0.51170397, dtype=xp.float32, device=device),
                xp.full(shape, -0.05500074, dtype=xp.float32, device=device),
                xp.full(shape, 0.00419335, dtype=xp.float32, device=device),
                xp.full(shape, -0.00020108094, dtype=xp.float32, device=device),
                xp.full(shape, 5.4440316e-6, dtype=xp.float32, device=device),
                xp.full(shape, -6.345104e-8, dtype=xp.float32, device=device),
                xp.full(shape, 1.3704032, dtype=xp.float32, device=device),
                xp.full(shape, 0.26292038, dtype=xp.float32, device=device),
                xp.full(shape, -0.014323559, dtype=xp.float32, device=device),
                xp.full(shape, 0.00055039057, dtype=xp.float32, device=device),
                xp.full(shape, -1.32637115e-5, dtype=xp.float32, device=device),
                xp.full(shape, 1.8017057e-7, dtype=xp.float32, device=device),
                xp.full(shape, -1.0525036e-9, dtype=xp.float32, device=device),
                xp.full(shape, 2.0531888, dtype=xp.float32, device=device),
                xp.full(shape, 0.13236953, dtype=xp.float32, device=device),
                xp.full(shape, -0.0036179551, dtype=xp.float32, device=device),
                xp.full(shape, 6.965045e-5, dtype=xp.float32, device=device),
                xp.full(shape, -8.403428e-7, dtype=xp.float32, device=device),
                xp.full(shape, 5.712732e-9, dtype=xp.float32, device=device),
                xp.full(shape, -1.6697376e-11, dtype=xp.float32, device=device),
                xp.full(shape, 2.7439477, dtype=xp.float32, device=device),
                xp.full(shape, 0.06628462, dtype=xp.float32, device=device),
                xp.full(shape, -0.000906422, dtype=xp.float32, device=device),
                xp.full(shape, 8.727325e-6, dtype=xp.float32, device=device),
                xp.full(shape, -5.2653643e-8, dtype=xp.float32, device=device),
                xp.full(shape, 1.7897342e-10, dtype=xp.float32, device=device),
                xp.full(shape, -2.615418e-13, dtype=xp.float32, device=device),
                xp.full(shape, 3.4365864, dtype=xp.float32, device=device),
                xp.full(shape, 0.0331519, dtype=xp.float32, device=device),
                xp.full(shape, -0.00022668699, dtype=xp.float32, device=device),
                xp.full(shape, 1.0912913e-6, dtype=xp.float32, device=device),
                xp.full(shape, -3.291804e-9, dtype=xp.float32, device=device),
                xp.full(shape, 5.5941124e-12, dtype=xp.float32, device=device),
                xp.full(shape, -4.0871076e-15, dtype=xp.float32, device=device),
                xp.full(shape, 4.129704, dtype=xp.float32, device=device),
                xp.full(shape, 0.016575381, dtype=xp.float32, device=device),
                xp.full(shape, -5.66645e-5, dtype=xp.float32, device=device),
                xp.full(shape, 1.3637874e-7, dtype=xp.float32, device=device),
                xp.full(shape, -2.0566326e-10, dtype=xp.float32, device=device),
                xp.full(shape, 1.7473021e-13, dtype=xp.float32, device=device),
                xp.full(shape, -6.382203e-17, dtype=xp.float32, device=device),
                xp.full(shape, 4.8232303, dtype=xp.float32, device=device),
                xp.full(shape, 0.008284445, dtype=xp.float32, device=device),
                xp.full(shape, -1.4154681e-5, dtype=xp.float32, device=device),
                xp.full(shape, 1.7026093e-8, dtype=xp.float32, device=device),
                xp.full(shape, -1.2832123e-11, dtype=xp.float32, device=device),
                xp.full(shape, 5.448522e-15, dtype=xp.float32, device=device),
                xp.full(shape, -9.945841e-19, dtype=xp.float32, device=device),
                xp.full(shape, 5.5163226, dtype=xp.float32, device=device),
                xp.full(shape, 0.004142454, dtype=xp.float32, device=device),
                xp.full(shape, -3.5390876e-6, dtype=xp.float32, device=device),
                xp.full(shape, 2.1286626e-9, dtype=xp.float32, device=device),
                xp.full(shape, -8.0222244e-13, dtype=xp.float32, device=device),
                xp.full(shape, 1.703271e-16, dtype=xp.float32, device=device),
                xp.full(shape, -1.5547465e-20, dtype=xp.float32, device=device),
                xp.full(shape, 6.209631, dtype=xp.float32, device=device),
                xp.full(shape, 0.0020708793, dtype=xp.float32, device=device),
                xp.full(shape, -8.844687e-7, dtype=xp.float32, device=device),
                xp.full(shape, 2.6594393e-10, dtype=xp.float32, device=device),
                xp.full(shape, -5.010346e-14, dtype=xp.float32, device=device),
                xp.full(shape, 5.317948e-18, dtype=xp.float32, device=device),
                xp.full(shape, -2.426656e-22, dtype=xp.float32, device=device),
                xp.full(shape, 6.902925, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010352896, dtype=xp.float32, device=device),
                xp.full(shape, -2.21053e-7, dtype=xp.float32, device=device),
                xp.full(shape, 3.3228482e-11, dtype=xp.float32, device=device),
                xp.full(shape, -3.1296476e-15, dtype=xp.float32, device=device),
                xp.full(shape, 1.6606585e-19, dtype=xp.float32, device=device),
                xp.full(shape, -3.7883637e-24, dtype=xp.float32, device=device),
                xp.full(shape, 7.596106, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005176267, dtype=xp.float32, device=device),
                xp.full(shape, -5.5259274e-8, dtype=xp.float32, device=device),
                xp.full(shape, 4.153101e-12, dtype=xp.float32, device=device),
                xp.full(shape, -1.9557353e-16, dtype=xp.float32, device=device),
                xp.full(shape, 5.188564e-21, dtype=xp.float32, device=device),
                xp.full(shape, -5.917938e-26, dtype=xp.float32, device=device),
                xp.full(shape, 8.289345, dtype=xp.float32, device=device),
                xp.full(shape, 0.00025879, dtype=xp.float32, device=device),
                xp.full(shape, -1.3812368e-8, dtype=xp.float32, device=device),
                xp.full(shape, 5.19002e-13, dtype=xp.float32, device=device),
                xp.full(shape, -1.221917e-17, dtype=xp.float32, device=device),
                xp.full(shape, 1.620748e-22, dtype=xp.float32, device=device),
                xp.full(shape, -9.242236e-28, dtype=xp.float32, device=device),
                xp.full(shape, 8.982482, dtype=xp.float32, device=device),
                xp.full(shape, 0.00012939623, dtype=xp.float32, device=device),
                xp.full(shape, -3.4531535e-9, dtype=xp.float32, device=device),
                xp.full(shape, 6.4876876e-14, dtype=xp.float32, device=device),
                xp.full(shape, -7.6372226e-19, dtype=xp.float32, device=device),
                xp.full(shape, 5.0650262e-24, dtype=xp.float32, device=device),
                xp.full(shape, -1.4441602e-29, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def asinh[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded hyperbolic arc-sine for binary16 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = asinh_impl(xp, shape, device, x)
    return out


def asinh_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
                xp, cond, lambda shape, x: x, out, ..., shape=shape, x=x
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
        i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: xp.astype(
                ((au) >> (xp.full(shape, 23, dtype=xp.uint32, device=device)))
                - (xp.full(shape, 124, dtype=xp.uint32, device=device)),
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
        y: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        p: _utils.ShapedArray[Shape, Device, _utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: _utils._cast_bool(
                xp, (i) <= (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            i=i,
        )
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, au: _utils._cast_bool(
                    xp,
                    (au)
                    <= (xp.full(shape, 1027121152, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au: _utils._cast_bool(
                        xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, au, u, v: xp.astype(
                        xp.where(
                            _utils._cast_bool(xp, (au) == (u)),
                            (v)
                            - (
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                )
                            ),
                            (v)
                            + (
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                )
                            ),
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    u=u,
                    v=v,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            p = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, 0, dtype=xp.uint64, device=device),
                p,
                ...,
                shape=shape,
            )
            c5: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            c5 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.041408036, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 0.07489456, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                shape=shape,
                tt=tt,
            )
            c1: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tt: _utils.mul_add_float32(
                    xp,
                    xp.full(shape, -0.16666572, dtype=xp.float32, device=device),
                    tt,
                    xp.full(shape, 1.0000001, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                shape=shape,
                tt=tt,
            )
            c1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, c5, tt, c1: _utils.mul_add_float32(
                    xp, c5, (tt) * (tt), c1
                ),
                c1,
                ...,
                shape=shape,
                c5=c5,
                tt=tt,
                c1=c1,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t, c1: (t) * (c1),
                y,
                ...,
                shape=shape,
                t=t,
                c1=c1,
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
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1):
            t = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t, u: (
                    (t)
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 7, dtype=xp.uint64, device=device))
                            + (
                                xp.astype(
                                    (u)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    ),
                                    xp.uint64,
                                )
                            ),
                        )
                    )
                ),
                t,
                ...,
                shape=shape,
                t=t,
                u=u,
            )
            p = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, i: (
                    (xp.full(shape, 9, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full(shape, 7, dtype=xp.uint64, device=device))
                    )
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
                cond_0_0_1,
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
                cond_0_0_1,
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
            c0: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            c0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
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
            c4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, p, tt, c4: _utils.mul_add_float32(
                    xp,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
                    ),
                    tt,
                    c4,
                ),
                c4,
                ...,
                shape=shape,
                p=p,
                tt=tt,
                c4=c4,
            )
            c0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, c2, tt, c0: _utils.mul_add_float32(xp, c2, tt, c0),
                c0,
                ...,
                shape=shape,
                c2=c2,
                tt=tt,
                c0=c0,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, c4, tt, c0: _utils.mul_add_float32(
                    xp, c4, (tt) * (tt), c0
                ),
                y,
                ...,
                shape=shape,
                c4=c4,
                tt=tt,
                c0=c0,
            )
            expr: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            expr = _utils._apply_where_with_out(
                xp, cond_0_0_1, lambda shape, i: i, expr, ..., shape=shape, i=i
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, expr: _utils._cast_bool(
                    xp, (expr) == (xp.full(shape, 7, dtype=xp.int32, device=device))
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                expr=expr,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 1100177408, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0):
                    y = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, 3.6074216, dtype=xp.float32, device=device
                        ),
                        y,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, expr: _utils._cast_bool(
                    xp, (expr) == (xp.full(shape, 10, dtype=xp.int32, device=device))
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                expr=expr,
            )
            if xp.any(cond_0_1_0_1_2):
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 1131200512, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0_1):
                    y = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, 6.1601567, dtype=xp.float32, device=device
                        ),
                        y,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, expr: _utils._cast_bool(
                    xp, (expr) == (xp.full(shape, 11, dtype=xp.int32, device=device))
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                expr=expr,
            )
            if xp.any(cond_0_1_0_1_2_3):
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 1139867648, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    y = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, 6.8710923, dtype=xp.float32, device=device
                        ),
                        y,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, expr: _utils._cast_bool(
                    xp, (expr) == (xp.full(shape, 12, dtype=xp.int32, device=device))
                ),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                expr=expr,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, au: _utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full(shape, 1146650624, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    au=au,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    y = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, 7.457032, dtype=xp.float32, device=device
                        ),
                        y,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, y, u: (
                    (y)
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 7, dtype=xp.uint64, device=device))
                            + (
                                xp.astype(
                                    (u)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    ),
                                    xp.uint64,
                                )
                            ),
                        )
                    )
                ),
                y,
                ...,
                shape=shape,
                y=y,
                u=u,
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
