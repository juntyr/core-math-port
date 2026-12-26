# Correctly-rounded hyperbolic arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinh/asinhf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[142]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0000001, dtype=xp.float32, device=device),
            xp.full((), -0.16666572, dtype=xp.float32, device=device),
            xp.full((), 0.07489456, dtype=xp.float32, device=device),
            xp.full((), -0.041408036, dtype=xp.float32, device=device),
            xp.full((), 0.0, dtype=xp.float32, device=device),
            xp.full((), 0.0, dtype=xp.float32, device=device),
            xp.full((), 0.0, dtype=xp.float32, device=device),
            xp.full((), 1.0, dtype=xp.float32, device=device),
            xp.full((), -1.0, dtype=xp.float32, device=device),
            xp.full((), 1.0000001, dtype=xp.float32, device=device),
            xp.full((), -0.16666572, dtype=xp.float32, device=device),
            xp.full((), 0.07489456, dtype=xp.float32, device=device),
            xp.full((), -0.041408036, dtype=xp.float32, device=device),
            xp.full((), 0.0, dtype=xp.float32, device=device),
            xp.full((), 0.0, dtype=xp.float32, device=device),
            xp.full((), 0.0, dtype=xp.float32, device=device),
            xp.full((), 1.0981862e-5, dtype=xp.float32, device=device),
            xp.full((), 0.9997988, dtype=xp.float32, device=device),
            xp.full((), 0.0014901536, dtype=xp.float32, device=device),
            xp.full((), -0.17213526, dtype=xp.float32, device=device),
            xp.full((), 0.008704044, dtype=xp.float32, device=device),
            xp.full((), 0.07894805, dtype=xp.float32, device=device),
            xp.full((), -0.036179464, dtype=xp.float32, device=device),
            xp.full((), 0.0011450264, dtype=xp.float32, device=device),
            xp.full((), 0.9879565, dtype=xp.float32, device=device),
            xp.full((), 0.053792343, dtype=xp.float32, device=device),
            xp.full((), -0.29757172, dtype=xp.float32, device=device),
            xp.full((), 0.18148716, dtype=xp.float32, device=device),
            xp.full((), -0.050944474, dtype=xp.float32, device=device),
            xp.full((), 0.0055088997, dtype=xp.float32, device=device),
            xp.full((), -0.017034091, dtype=xp.float32, device=device),
            xp.full((), 1.0762161, dtype=xp.float32, device=device),
            xp.full((), -0.123211, dtype=xp.float32, device=device),
            xp.full((), -0.11095558, dtype=xp.float32, device=device),
            xp.full((), 0.07353019, dtype=xp.float32, device=device),
            xp.full((), -0.019101655, dtype=xp.float32, device=device),
            xp.full((), 0.0019296271, dtype=xp.float32, device=device),
            xp.full((), -0.07262002, dtype=xp.float32, device=device),
            xp.full((), 1.2651182, dtype=xp.float32, device=device),
            xp.full((), -0.3920521, dtype=xp.float32, device=device),
            xp.full((), 0.09427462, dtype=xp.float32, device=device),
            xp.full((), -0.015102643, dtype=xp.float32, device=device),
            xp.full((), 0.0014205765, dtype=xp.float32, device=device),
            xp.full((), -5.914942e-5, dtype=xp.float32, device=device),
            xp.full((), 0.17535912, dtype=xp.float32, device=device),
            xp.full((), 0.9193336, dtype=xp.float32, device=device),
            xp.full((), -0.18639794, dtype=xp.float32, device=device),
            xp.full((), 0.027407823, dtype=xp.float32, device=device),
            xp.full((), -0.0025648104, dtype=xp.float32, device=device),
            xp.full((), 0.0001364624, dtype=xp.float32, device=device),
            xp.full((), -3.1396107e-6, dtype=xp.float32, device=device),
            xp.full((), 0.7177639, dtype=xp.float32, device=device),
            xp.full((), 0.51170397, dtype=xp.float32, device=device),
            xp.full((), -0.05500074, dtype=xp.float32, device=device),
            xp.full((), 0.00419335, dtype=xp.float32, device=device),
            xp.full((), -0.00020108094, dtype=xp.float32, device=device),
            xp.full((), 5.4440316e-6, dtype=xp.float32, device=device),
            xp.full((), -6.345104e-8, dtype=xp.float32, device=device),
            xp.full((), 1.3704032, dtype=xp.float32, device=device),
            xp.full((), 0.26292038, dtype=xp.float32, device=device),
            xp.full((), -0.014323559, dtype=xp.float32, device=device),
            xp.full((), 0.00055039057, dtype=xp.float32, device=device),
            xp.full((), -1.32637115e-5, dtype=xp.float32, device=device),
            xp.full((), 1.8017057e-7, dtype=xp.float32, device=device),
            xp.full((), -1.0525036e-9, dtype=xp.float32, device=device),
            xp.full((), 2.0531888, dtype=xp.float32, device=device),
            xp.full((), 0.13236953, dtype=xp.float32, device=device),
            xp.full((), -0.0036179551, dtype=xp.float32, device=device),
            xp.full((), 6.965045e-5, dtype=xp.float32, device=device),
            xp.full((), -8.403428e-7, dtype=xp.float32, device=device),
            xp.full((), 5.712732e-9, dtype=xp.float32, device=device),
            xp.full((), -1.6697376e-11, dtype=xp.float32, device=device),
            xp.full((), 2.7439477, dtype=xp.float32, device=device),
            xp.full((), 0.06628462, dtype=xp.float32, device=device),
            xp.full((), -0.000906422, dtype=xp.float32, device=device),
            xp.full((), 8.727325e-6, dtype=xp.float32, device=device),
            xp.full((), -5.2653643e-8, dtype=xp.float32, device=device),
            xp.full((), 1.7897342e-10, dtype=xp.float32, device=device),
            xp.full((), -2.615418e-13, dtype=xp.float32, device=device),
            xp.full((), 3.4365864, dtype=xp.float32, device=device),
            xp.full((), 0.0331519, dtype=xp.float32, device=device),
            xp.full((), -0.00022668699, dtype=xp.float32, device=device),
            xp.full((), 1.0912913e-6, dtype=xp.float32, device=device),
            xp.full((), -3.291804e-9, dtype=xp.float32, device=device),
            xp.full((), 5.5941124e-12, dtype=xp.float32, device=device),
            xp.full((), -4.0871076e-15, dtype=xp.float32, device=device),
            xp.full((), 4.129704, dtype=xp.float32, device=device),
            xp.full((), 0.016575381, dtype=xp.float32, device=device),
            xp.full((), -5.66645e-5, dtype=xp.float32, device=device),
            xp.full((), 1.3637874e-7, dtype=xp.float32, device=device),
            xp.full((), -2.0566326e-10, dtype=xp.float32, device=device),
            xp.full((), 1.7473021e-13, dtype=xp.float32, device=device),
            xp.full((), -6.382203e-17, dtype=xp.float32, device=device),
            xp.full((), 4.8232303, dtype=xp.float32, device=device),
            xp.full((), 0.008284445, dtype=xp.float32, device=device),
            xp.full((), -1.4154681e-5, dtype=xp.float32, device=device),
            xp.full((), 1.7026093e-8, dtype=xp.float32, device=device),
            xp.full((), -1.2832123e-11, dtype=xp.float32, device=device),
            xp.full((), 5.448522e-15, dtype=xp.float32, device=device),
            xp.full((), -9.945841e-19, dtype=xp.float32, device=device),
            xp.full((), 5.5163226, dtype=xp.float32, device=device),
            xp.full((), 0.004142454, dtype=xp.float32, device=device),
            xp.full((), -3.5390876e-6, dtype=xp.float32, device=device),
            xp.full((), 2.1286626e-9, dtype=xp.float32, device=device),
            xp.full((), -8.0222244e-13, dtype=xp.float32, device=device),
            xp.full((), 1.703271e-16, dtype=xp.float32, device=device),
            xp.full((), -1.5547465e-20, dtype=xp.float32, device=device),
            xp.full((), 6.209631, dtype=xp.float32, device=device),
            xp.full((), 0.0020708793, dtype=xp.float32, device=device),
            xp.full((), -8.844687e-7, dtype=xp.float32, device=device),
            xp.full((), 2.6594393e-10, dtype=xp.float32, device=device),
            xp.full((), -5.010346e-14, dtype=xp.float32, device=device),
            xp.full((), 5.317948e-18, dtype=xp.float32, device=device),
            xp.full((), -2.426656e-22, dtype=xp.float32, device=device),
            xp.full((), 6.902925, dtype=xp.float32, device=device),
            xp.full((), 0.0010352896, dtype=xp.float32, device=device),
            xp.full((), -2.21053e-7, dtype=xp.float32, device=device),
            xp.full((), 3.3228482e-11, dtype=xp.float32, device=device),
            xp.full((), -3.1296476e-15, dtype=xp.float32, device=device),
            xp.full((), 1.6606585e-19, dtype=xp.float32, device=device),
            xp.full((), -3.7883637e-24, dtype=xp.float32, device=device),
            xp.full((), 7.596106, dtype=xp.float32, device=device),
            xp.full((), 0.0005176267, dtype=xp.float32, device=device),
            xp.full((), -5.5259274e-8, dtype=xp.float32, device=device),
            xp.full((), 4.153101e-12, dtype=xp.float32, device=device),
            xp.full((), -1.9557353e-16, dtype=xp.float32, device=device),
            xp.full((), 5.188564e-21, dtype=xp.float32, device=device),
            xp.full((), -5.917938e-26, dtype=xp.float32, device=device),
            xp.full((), 8.289345, dtype=xp.float32, device=device),
            xp.full((), 0.00025879, dtype=xp.float32, device=device),
            xp.full((), -1.3812368e-8, dtype=xp.float32, device=device),
            xp.full((), 5.19002e-13, dtype=xp.float32, device=device),
            xp.full((), -1.221917e-17, dtype=xp.float32, device=device),
            xp.full((), 1.620748e-22, dtype=xp.float32, device=device),
            xp.full((), -9.242236e-28, dtype=xp.float32, device=device),
            xp.full((), 8.982482, dtype=xp.float32, device=device),
            xp.full((), 0.00012939623, dtype=xp.float32, device=device),
            xp.full((), -3.4531535e-9, dtype=xp.float32, device=device),
            xp.full((), 6.4876876e-14, dtype=xp.float32, device=device),
            xp.full((), -7.6372226e-19, dtype=xp.float32, device=device),
            xp.full((), 5.0650262e-24, dtype=xp.float32, device=device),
            xp.full((), -1.4441602e-29, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


def asinh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded hyperbolic arc-sine for binary16 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = asinh_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def asinh_impl[Shape: tuple[int, ...], Device: utils.Device](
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
            out = utils._apply_where_with_out(xp, cond_0_1, lambda x: x, out, ..., x=x)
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
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda au: xp.astype(
                ((au) >> (xp.full((), 23, dtype=xp.uint32, device=device)))
                - (xp.full((), 124, dtype=xp.uint32, device=device)),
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
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        p: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda i: utils._cast_bool(
                xp, (i) <= (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            i=i,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_1_2_0: cond_0_1_2_0,
            cond,
            ...,
            cond_0_1_2_0=cond_0_1_2_0,
        )
        if xp.any(cond):
            cond_0_1_2_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    (au) <= (xp.full((), 1027121152, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_0_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_1_2_0_0):
                cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_0,
                    lambda au: utils._cast_bool(
                        xp, (au) == (xp.full((), 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2_3,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_1_2_3):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3, lambda x: x, out, ..., x=x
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

                cond_0_1_2_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_0_0,
                    ...,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_0,
                    lambda au, u, v: xp.astype(
                        xp.where(
                            utils._cast_bool(xp, (au) == (u)),
                            (v)
                            - (
                                xp.full(
                                    (), 1.4901161e-8, dtype=xp.float32, device=device
                                )
                            ),
                            (v)
                            + (
                                xp.full(
                                    (), 1.4901161e-8, dtype=xp.float32, device=device
                                )
                            ),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    au=au,
                    u=u,
                    v=v,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_0_0,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            p = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 0, dtype=xp.uint64, device=device), p, ...
            )
            c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            c5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tt: utils.mul_add_float32(
                    xp,
                    xp.full((), -0.041408036, dtype=xp.float32, device=device),
                    tt,
                    xp.full((), 0.07489456, dtype=xp.float32, device=device),
                ),
                c5,
                ...,
                tt=tt,
            )
            c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            c1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tt: utils.mul_add_float32(
                    xp,
                    xp.full((), -0.16666572, dtype=xp.float32, device=device),
                    tt,
                    xp.full((), 1.0000001, dtype=xp.float32, device=device),
                ),
                c1,
                ...,
                tt=tt,
            )
            c1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda c5, tt, c1: utils.mul_add_float32(xp, c5, (tt) * (tt), c1),
                c1,
                ...,
                c5=c5,
                tt=tt,
                c1=c1,
            )
            y = utils._apply_where_with_out(
                xp, cond, lambda t, c1: (t) * (c1), y, ..., t=t, c1=c1
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda cond: ~(cond), cond_0_1_2_0_0_1, ..., cond=cond
        )
        if xp.any(cond_0_1_2_0_0_1):
            t = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda t, u: (
                    (t)
                    * (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full((), 7, dtype=xp.uint64, device=device))
                            + (
                                xp.astype(
                                    (u)
                                    >> (
                                        xp.full((), 31, dtype=xp.uint32, device=device)
                                    ),
                                    xp.uint64,
                                )
                            ),
                        )
                    )
                ),
                t,
                ...,
                t=t,
                u=u,
            )
            p = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda i: (
                    (xp.full((), 9, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full((), 7, dtype=xp.uint64, device=device))
                    )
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
                cond_0_1_2_0_0_1,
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
                cond_0_1_2_0_0_1,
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
            c0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            c0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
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
            c4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda p, tt, c4: utils.mul_add_float32(
                    xp,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (p) + (xp.full((), 6, dtype=xp.uint64, device=device)),
                    ),
                    tt,
                    c4,
                ),
                c4,
                ...,
                p=p,
                tt=tt,
                c4=c4,
            )
            c0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda c2, tt, c0: utils.mul_add_float32(xp, c2, tt, c0),
                c0,
                ...,
                c2=c2,
                tt=tt,
                c0=c0,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda c4, tt, c0: utils.mul_add_float32(xp, c4, (tt) * (tt), c0),
                y,
                ...,
                c4=c4,
                tt=tt,
                c0=c0,
            )
            expr: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            expr = utils._apply_where_with_out(
                xp, cond_0_1_2_0_0_1, lambda i: i, expr, ..., i=i
            )
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda expr: utils._cast_bool(
                    xp, (expr) == (xp.full((), 7, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_0,
                ...,
                expr=expr,
            )
            if xp.any(cond_0_1_2_3_0):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda au: utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full((), 1100177408, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_1_2_3_4):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), 3.6074216, dtype=xp.float32, device=device),
                        y,
                        ...,
                    )

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_0_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda expr: utils._cast_bool(
                    xp, (expr) == (xp.full((), 10, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_0,
                ...,
                expr=expr,
            )
            if xp.any(cond_0_1_2_3_4_0):
                cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda au: utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full((), 1131200512, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_1_2_3_4_5):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda: xp.full((), 6.1601567, dtype=xp.float32, device=device),
                        y,
                        ...,
                    )

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_0,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_0_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda expr: utils._cast_bool(
                    xp, (expr) == (xp.full((), 11, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_5_0,
                ...,
                expr=expr,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda au: utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full((), 1139867648, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), 6.8710923, dtype=xp.float32, device=device),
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

            cond_0_1_2_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_0_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda expr: utils._cast_bool(
                    xp, (expr) == (xp.full((), 12, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_5_6_0,
                ...,
                expr=expr,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0):
                cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0,
                    lambda au: utils._cast_bool(
                        xp,
                        (au)
                        == (xp.full((), 1146650624, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7):
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda: xp.full((), 7.457032, dtype=xp.float32, device=device),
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

            cond_0_1_2_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_0_0_1,
                ...,
                r_return=r_return,
            )
            y = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0_0_1,
                lambda y, u: (
                    (y)
                    * (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full((), 7, dtype=xp.uint64, device=device))
                            + (
                                xp.astype(
                                    (u)
                                    >> (
                                        xp.full((), 31, dtype=xp.uint32, device=device)
                                    ),
                                    xp.uint64,
                                )
                            ),
                        )
                    )
                ),
                y,
                ...,
                y=y,
                u=u,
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
