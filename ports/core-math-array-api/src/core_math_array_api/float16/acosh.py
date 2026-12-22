# Correctly-rounded hyperbolic arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acosh/acoshf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

P: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[16], typing.Literal[6]], utils.Device, utils.float32
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1.5686651, dtype=xp.float32, device=device),
                    xp.full((), -0.20406784, dtype=xp.float32, device=device),
                    xp.full((), 0.06586293, dtype=xp.float32, device=device),
                    xp.full((), -0.019848116, dtype=xp.float32, device=device),
                    xp.full((), 0.0039678975, dtype=xp.float32, device=device),
                    xp.full((), -0.0003663957, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5574642, dtype=xp.float32, device=device),
                    xp.full((), -0.17789198, dtype=xp.float32, device=device),
                    xp.full((), 0.040755153, dtype=xp.float32, device=device),
                    xp.full((), -0.007475457, dtype=xp.float32, device=device),
                    xp.full((), 0.0008365489, dtype=xp.float32, device=device),
                    xp.full((), -0.000041387022, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.520742, dtype=xp.float32, device=device),
                    xp.full((), -0.13373023, dtype=xp.float32, device=device),
                    xp.full((), 0.018929964, dtype=xp.float32, device=device),
                    xp.full((), -0.0019345833, dtype=xp.float32, device=device),
                    xp.full((), 0.000115111645, dtype=xp.float32, device=device),
                    xp.full((), -0.0000029588675, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.443163, dtype=xp.float32, device=device),
                    xp.full((), -0.0860724, dtype=xp.float32, device=device),
                    xp.full((), 0.006894034, dtype=xp.float32, device=device),
                    xp.full((), -0.00037417497, dtype=xp.float32, device=device),
                    xp.full((), 0.000011520231, dtype=xp.float32, device=device),
                    xp.full((), -0.00000015130117, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.323024, dtype=xp.float32, device=device),
                    xp.full((), -0.04863008, dtype=xp.float32, device=device),
                    xp.full((), 0.002097279, dtype=xp.float32, device=device),
                    xp.full((), -0.000058952905, dtype=xp.float32, device=device),
                    xp.full((), 0.0000009258334, dtype=xp.float32, device=device),
                    xp.full((), -0.000000006157236, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.2129352, dtype=xp.float32, device=device),
                    xp.full((), 0.11073285, dtype=xp.float32, device=device),
                    xp.full((), -0.002420697, dtype=xp.float32, device=device),
                    xp.full((), 0.000034845594, dtype=xp.float32, device=device),
                    xp.full((), -0.0000002787925, dtype=xp.float32, device=device),
                    xp.full((), 0.0000000009407374, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.9083622, dtype=xp.float32, device=device),
                    xp.full((), 0.055276874, dtype=xp.float32, device=device),
                    xp.full((), -0.0006036198, dtype=xp.float32, device=device),
                    xp.full((), 0.000004341555, dtype=xp.float32, device=device),
                    xp.full((), -0.00000001735847, dtype=xp.float32, device=device),
                    xp.full((), 0.00000000002927299, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.6022618, dtype=xp.float32, device=device),
                    xp.full((), 0.027622402, dtype=xp.float32, device=device),
                    xp.full((), -0.0001507548, dtype=xp.float32, device=device),
                    xp.full((), 0.0000005419646, dtype=xp.float32, device=device),
                    xp.full((), -0.0000000010831095, dtype=xp.float32, device=device),
                    xp.full((), 0.0000000000009130078, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.295682, dtype=xp.float32, device=device),
                    xp.full((), 0.013807999, dtype=xp.float32, device=device),
                    xp.full((), -0.00003767286, dtype=xp.float32, device=device),
                    xp.full((), 0.00000006770567, dtype=xp.float32, device=device),
                    xp.full((), -0.000000000067643925, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.000000000000028506104, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.9890437, dtype=xp.float32, device=device),
                    xp.full((), 0.0069025666, dtype=xp.float32, device=device),
                    xp.full((), -0.000009414391, dtype=xp.float32, device=device),
                    xp.full((), 0.000000008458124, dtype=xp.float32, device=device),
                    xp.full((), -0.000000000004224395, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.0000000000000008899422, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.68227, dtype=xp.float32, device=device),
                    xp.full((), 0.0034510333, dtype=xp.float32, device=device),
                    xp.full((), -0.0000023532639, dtype=xp.float32, device=device),
                    xp.full((), 0.0000000010570521, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.00000000000026395745, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (), 0.000000000000000027802083, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.3755193, dtype=xp.float32, device=device),
                    xp.full((), 0.0017253407, dtype=xp.float32, device=device),
                    xp.full((), -0.0000005881976, dtype=xp.float32, device=device),
                    xp.full((), 0.00000000013209145, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.000000000000016490656, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (), 0.0000000000000000008683833, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.0687494, dtype=xp.float32, device=device),
                    xp.full((), 0.0008625986, dtype=xp.float32, device=device),
                    xp.full((), -0.00000014702493, dtype=xp.float32, device=device),
                    xp.full((), 0.000000000016507322, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.000000000000001030326, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000002712589,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.762014, dtype=xp.float32, device=device),
                    xp.full((), 0.00043124807, dtype=xp.float32, device=device),
                    xp.full((), -0.000000036747412, dtype=xp.float32, device=device),
                    xp.full((), 0.0000000000020626662, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.000000000000000064364015, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000008471657,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.455221, dtype=xp.float32, device=device),
                    xp.full((), 0.00021561106, dtype=xp.float32, device=device),
                    xp.full((), -0.000000009185749, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.00000000000025778706, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000040217985,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000026466192,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 9.148413, dtype=xp.float32, device=device),
                    xp.full((), 0.00010780076, dtype=xp.float32, device=device),
                    xp.full((), -0.0000000022962388, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.000000000000032219226, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000025131986,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000082689613,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)


def acosh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded hyperbolic arc-cosine for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = acosh_impl(xp, device, x)
    return out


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
                lambda au: utils._cast_bool(
                    xp,
                    (au) >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                au=au,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda u, au: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            2139095040,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (au)
                                        & (
                                            xp.full(
                                                (),
                                                8388607,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                )
                            )
                        ),
                        cond_0_1,
                        ...,
                        u=u,
                        au=au,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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
                        xp,
                        cond_0,
                        lambda: xp.full(
                            (), float("nan"), dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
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

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u, au: (
                    (
                        utils._cast_bool(
                            xp,
                            (u)
                            >= (
                                xp.full((), 2147483648, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (au)
                            <= (
                                xp.full((), 1065353216, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                ),
                cond_0_0,
                ...,
                u=u,
                au=au,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 1065353216, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full(
                                    (), 0, dtype=utils._float16(xp), device=device
                                ),
                                out,
                                ...,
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

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full(
                            (), float("nan"), dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0,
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

        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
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
        t = utils._apply_where_with_out(xp, cond, lambda v: v, t, ..., v=v)
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(xp, cond, lambda t: (t) * (t), tt, ..., t=t)
        p: utils.ShapedArray[tuple[typing.Literal[6]], Device, utils.float32]
        p = utils._index_flat(
            xp, utils.Constant.eval(xp, device, P), xp.astype(i, xp.uint64)
        )
        c4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c4 = utils._apply_where_with_out(
            xp,
            cond,
            lambda p, t: utils.mul_add_float32(
                xp, utils._index_flat(xp, p, 5), t, utils._index_flat(xp, p, 4)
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
            cond,
            lambda p, t: utils.mul_add_float32(
                xp, utils._index_flat(xp, p, 3), t, utils._index_flat(xp, p, 2)
            ),
            c2,
            ...,
            p=p,
            t=t,
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond,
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
            cond,
            lambda p, t: utils.mul_add_float32(
                xp, utils._index_flat(xp, p, 1), t, utils._index_flat(xp, p, 0)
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
            cond,
            lambda c2, tt, c0: utils.mul_add_float32(xp, c2, tt, c0),
            y,
            ...,
            c2=c2,
            tt=tt,
            c0=c0,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i: utils._cast_bool(
                    xp, (i) < (xp.full((), 5, dtype=xp.int32, device=device))
                ),
                cond_0_0_1,
                ...,
                i=i,
            )
            if xp.any(cond_0_0_1):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda t, y: (
                        (
                            xp.sqrt(
                                (t) - (xp.full((), 1, dtype=xp.float32, device=device))
                            )
                        )
                        * (y)
                    ),
                    y,
                    ...,
                    t=t,
                    y=y,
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
            expr: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            expr = utils._apply_where_with_out(xp, cond, lambda i: i, expr, ..., i=i)
            if True:  # scope
                cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 1, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2):
                    if True:  # scope
                        cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1078075392, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (), 1.7744138, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_0_1_2, r_return: (
                                (cond_0_0_1_2) & (~(r_return))
                            ),
                            cond_0_0_1_2,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                            r_return=r_return,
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
                cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 3, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3):
                    if True:  # scope
                        cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1092354048, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full(
                                    (), 2.9677742, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda cond_0_0_1_2_3, r_return: (
                                (cond_0_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            cond_0_0_1_2_3=cond_0_0_1_2_3,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1096769536, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda: xp.full(
                                    (), 3.3281252, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda cond_0_0_1_2_3, r_return: (
                                (cond_0_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            cond_0_0_1_2_3=cond_0_0_1_2_3,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 4, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1103093760, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda: xp.full(
                                    (), 3.8701148, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda cond_0_0_1_2_3_4, r_return: (
                                (cond_0_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1103118336, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda: xp.full(
                                    (), 3.8720691, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda cond_0_0_1_2_3_4, r_return: (
                                (cond_0_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1104920576, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5_6,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6,
                                lambda: xp.full(
                                    (), 4.0058646, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda cond_0_0_1_2_3_4, r_return: (
                                (cond_0_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1104396288, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7,
                                lambda: xp.full(
                                    (), 3.968755, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda cond_0_0_1_2_3_4, r_return: (
                                (cond_0_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 5, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1110917120, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full(
                                    (), 4.517585, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_0_1_2_3_4_5, r_return: (
                                (cond_0_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5,
                            ...,
                            cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1111867392, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full(
                                    (), 4.5937543, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_0_1_2_3_4_5, r_return: (
                                (cond_0_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5,
                            ...,
                            cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 6, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6,
                            lambda u: utils._cast_bool(
                                xp,
                                (u)
                                == (
                                    xp.full(
                                        (), 1116274688, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                            ...,
                            u=u,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda: xp.full(
                                    (), 4.9199276, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6,
                            lambda cond_0_0_1_2_3_4_5_6, r_return: (
                                (cond_0_0_1_2_3_4_5_6) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6,
                            ...,
                            cond_0_0_1_2_3_4_5_6=cond_0_0_1_2_3_4_5_6,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1117609984,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                lambda: xp.full(
                                    (), 5.058591, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6,
                            lambda cond_0_0_1_2_3_4_5_6, r_return: (
                                (cond_0_0_1_2_3_4_5_6) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6,
                            ...,
                            cond_0_0_1_2_3_4_5_6=cond_0_0_1_2_3_4_5_6,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 7, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1128079360,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                lambda: xp.full(
                                    (), 5.9355483, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7,
                            lambda cond_0_0_1_2_3_4_5_6_7, r_return: (
                                (cond_0_0_1_2_3_4_5_6_7) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6_7,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7=cond_0_0_1_2_3_4_5_6_7,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 8, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1133002752,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                lambda: xp.full(
                                    (), 6.300782, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8,
                            lambda cond_0_0_1_2_3_4_5_6_7_8, r_return: (
                                (cond_0_0_1_2_3_4_5_6_7_8) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6_7_8,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8=cond_0_0_1_2_3_4_5_6_7_8,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1140432896,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                lambda: xp.full(
                                    (), 6.9062533, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8,
                            lambda cond_0_0_1_2_3_4_5_6_7_8, r_return: (
                                (cond_0_0_1_2_3_4_5_6_7_8) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6_7_8,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8=cond_0_0_1_2_3_4_5_6_7_8,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 9, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1144717312,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                lambda: xp.full(
                                    (), 7.3105497, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9,
                            lambda cond_0_0_1_2_3_4_5_6_7_8_9, r_return: (
                                (cond_0_0_1_2_3_4_5_6_7_8_9) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 12, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1169653760,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                lambda: xp.full(
                                    (), 9.371098, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10,
                            lambda cond_0_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                (cond_0_0_1_2_3_4_5_6_7_8_9_10) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6_7_8_9_10,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10=cond_0_0_1_2_3_4_5_6_7_8_9_10,
                            r_return=r_return,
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
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda expr: utils._cast_bool(
                        xp, (expr) == (xp.full((), 13, dtype=xp.int32, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    expr=expr,
                )
                if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                                lambda u: utils._cast_bool(
                                    xp,
                                    (u)
                                    == (
                                        xp.full(
                                            (),
                                            1181982720,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                                ...,
                                u=u,
                            )
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17):
                            y = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                                lambda: xp.full(
                                    (), 10.34766, dtype=xp.float32, device=device
                                ),
                                y,
                                ...,
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                            lambda cond_0_0_1_2_3_4_5_6_7_8_9_10_11, r_return: (
                                (cond_0_0_1_2_3_4_5_6_7_8_9_10_11) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                            ...,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11=cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                            r_return=r_return,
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
                xp, cond, lambda y: xp.astype(y, utils._float16(xp)), out, ..., y=y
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
