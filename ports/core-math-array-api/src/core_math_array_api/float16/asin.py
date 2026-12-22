# Correctly-rounded arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asin/asinf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

p0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[3]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float32, device=device),
            xp.full((), 0.1665927, dtype=xp.float32, device=device),
            xp.full((), 0.07895797, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
p1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[4]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float32, device=device),
            xp.full((), 0.1668241, dtype=xp.float32, device=device),
            xp.full((), 0.07166894, dtype=xp.float32, device=device),
            xp.full((), 0.0646708, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


def asin[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded arc-sine for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = asin_impl(xp, device, x)
    return out


def asin_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                    (au) >= (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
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
                        lambda au: utils._cast_bool(
                            xp,
                            (au)
                            == (
                                xp.full((), 1065353216, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda u: xp.astype(
                                    xp.where(
                                        utils._cast_bool(
                                            xp,
                                            (u)
                                            == (
                                                xp.full(
                                                    (),
                                                    1065353216,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        xp.full(
                                            (),
                                            1.5707964,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -1.5707964,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                    ),
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                u=u,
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
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda au: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (au)
                                        >> (
                                            xp.full(
                                                (), 23, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    == (
                                        xp.full(
                                            (), 1023, dtype=xp.uint32, device=device
                                        )
                                    ),
                                )
                            )
                            & (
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
                        cond_0_1_0,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda x: (x) + (x), out, ..., x=x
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

        t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        t = utils._apply_where_with_out(xp, cond, lambda v: v, t, ..., v=v)
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        reduce: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        reduce = utils._apply_where_with_out(
            xp,
            cond,
            lambda au: xp.astype(
                utils._cast_bool(
                    xp,
                    (au) >= (xp.full((), 1056964608, dtype=xp.uint32, device=device)),
                ),
                xp.uint32,
            ),
            reduce,
            ...,
            au=au,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda reduce: utils._cast_bool(
                    xp, (reduce) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                reduce=reduce,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda u: utils._cast_bool(
                            xp,
                            ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1):
                        t = utils._apply_where_with_out(
                            xp, cond_0_1_0_1, lambda t: -(t), t, ..., t=t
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

                t = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda t: xp.sqrt(
                        ((xp.full((), 1, dtype=xp.float32, device=device)) - (t))
                        * (xp.full((), 0.5, dtype=xp.float32, device=device))
                    ),
                    t,
                    ...,
                    t=t,
                )
                w: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                w = utils._apply_where_with_out(xp, cond_0_0, lambda t: t, w, ..., t=t)
                au = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda w: (
                        (utils._view_float32_as_uint32(xp, w))
                        & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
                    ),
                    au,
                    ...,
                    w=w,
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

        tt = utils._apply_where_with_out(xp, cond, lambda t: (t) * (t), tt, ..., t=t)
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp, (au) < (xp.full((), 1048576000, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                au=au,
            )
            if True:  # scope
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda au, reduce: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (au)
                                        <= (
                                            xp.full(
                                                (),
                                                1027112960,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (reduce)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_1_2,
                            ...,
                            au=au,
                            reduce=reduce,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda au: utils._cast_bool(
                                        xp,
                                        (au)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    au=au,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp, cond_0_1_2_3, lambda x: x, out, ..., x=x
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2_3,
                                                ...,
                                            )

                                cond_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda cond_0_1_2, r_return: (
                                        (cond_0_1_2) & (~(r_return))
                                    ),
                                    cond_0_1_2,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda au, u, v: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            (v)
                                            + (
                                                xp.full(
                                                    (),
                                                    0.000000014901161,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                            (v)
                                            - (
                                                xp.full(
                                                    (),
                                                    0.000000014901161,
                                                    dtype=xp.float32,
                                                    device=device,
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
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2,
                                        ...,
                                    )

                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda cond_0_1_0_1_2, r_return: (
                                (cond_0_1_0_1_2) & (~(r_return))
                            ),
                            cond_0_1_0_1_2,
                            ...,
                            cond_0_1_0_1_2=cond_0_1_0_1_2,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1037238272, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0,
                            ...,
                            au=au,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda au, u: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            xp.full(
                                                (),
                                                0.10321049,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.10321049,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    au=au,
                                    u=u,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0,
                                        ...,
                                    )

                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda cond_0_1_0_1_2, r_return: (
                                (cond_0_1_0_1_2) & (~(r_return))
                            ),
                            cond_0_1_0_1_2,
                            ...,
                            cond_0_1_0_1_2=cond_0_1_0_1_2,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1030258688, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            au=au,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda au, u: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            xp.full(
                                                (),
                                                0.05679322,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.05679322,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    au=au,
                                    u=u,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1,
                                        ...,
                                    )

                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda cond_0_1_0_1_2, r_return: (
                                (cond_0_1_0_1_2) & (~(r_return))
                            ),
                            cond_0_1_0_1_2,
                            ...,
                            cond_0_1_0_1_2=cond_0_1_0_1_2,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1039794176, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            au=au,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda au, u: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            xp.full(
                                                (),
                                                0.122375526,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.122375526,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    au=au,
                                    u=u,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1_2,
                                        ...,
                                    )

                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda cond_0_1_0_1_2, r_return: (
                                (cond_0_1_0_1_2) & (~(r_return))
                            ),
                            cond_0_1_0_1_2,
                            ...,
                            cond_0_1_0_1_2=cond_0_1_0_1_2,
                            r_return=r_return,
                        )

                    c1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda tt: utils.mul_add_float32(
                            xp,
                            utils._index_flat(
                                xp, utils.Constant.eval(xp, device, p0), 2
                            ),
                            tt,
                            utils._index_flat(
                                xp, utils.Constant.eval(xp, device, p0), 1
                            ),
                        ),
                        c1,
                        ...,
                        tt=tt,
                    )
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda c1, tt, t: utils.mul_add_float32(xp, c1, (tt) * (t), t),
                        y,
                        ...,
                        c1=c1,
                        tt=tt,
                        t=t,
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
                cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1_2_3,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3):
                    if True:  # scope
                        cond_0_1_2_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1051869184, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1_2_3,
                            ...,
                            au=au,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda au, u: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            xp.full(
                                                (),
                                                0.3555911,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.3555911,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    au=au,
                                    u=u,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1_2_3,
                                        ...,
                                    )

                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda cond_0_1_0_1_2_3, r_return: (
                                (cond_0_1_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_1_0_1_2_3,
                            ...,
                            cond_0_1_0_1_2_3=cond_0_1_0_1_2_3,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1054433280, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1_2_3_4,
                            ...,
                            au=au,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda au, u: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            xp.full(
                                                (),
                                                0.43847647,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.43847647,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    au=au,
                                    u=u,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0_1_2_3_4,
                                        ...,
                                    )

                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda cond_0_1_0_1_2_3, r_return: (
                                (cond_0_1_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_1_0_1_2_3,
                            ...,
                            cond_0_1_0_1_2_3=cond_0_1_0_1_2_3,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1055956992, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1_2_3_4_5,
                            ...,
                            au=au,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda au, u: xp.astype(
                                        xp.where(
                                            utils._cast_bool(xp, (au) == (u)),
                                            xp.full(
                                                (),
                                                0.48925757,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.48925757,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    au=au,
                                    u=u,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3_4_5 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5,
                                            ...,
                                        )
                                    )

                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda cond_0_1_0_1_2_3, r_return: (
                                (cond_0_1_0_1_2_3) & (~(r_return))
                            ),
                            cond_0_1_0_1_2_3,
                            ...,
                            cond_0_1_0_1_2_3=cond_0_1_0_1_2_3,
                            r_return=r_return,
                        )

                    c5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda tt: utils.mul_add_float32(
                            xp,
                            utils._index_flat(
                                xp, utils.Constant.eval(xp, device, p1), 3
                            ),
                            tt,
                            utils._index_flat(
                                xp, utils.Constant.eval(xp, device, p1), 2
                            ),
                        ),
                        c5,
                        ...,
                        tt=tt,
                    )
                    c1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda tt: utils.mul_add_float32(
                            xp,
                            utils._index_flat(
                                xp, utils.Constant.eval(xp, device, p1), 1
                            ),
                            tt,
                            utils._index_flat(
                                xp, utils.Constant.eval(xp, device, p1), 0
                            ),
                        ),
                        c1,
                        ...,
                        tt=tt,
                    )
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda c5, tt, c1: utils.mul_add_float32(
                            xp, c5, (tt) * (tt), c1
                        ),
                        y,
                        ...,
                        c5=c5,
                        tt=tt,
                        c1=c1,
                    )
                    y = utils._apply_where_with_out(
                        xp, cond_0_1_0_1_2_3, lambda t, y: (t) * (y), y, ..., t=t, y=y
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
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda reduce: utils._cast_bool(
                    xp, (reduce) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2,
                ...,
                reduce=reduce,
            )
            if xp.any(cond_0_0_1_2):
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda y: (
                        (xp.full((), 1.5707964, dtype=xp.float32, device=device))
                        - ((xp.full((), 2, dtype=xp.float32, device=device)) * (y))
                    ),
                    y,
                    ...,
                    y=y,
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda u: utils._cast_bool(
                            xp,
                            ((u) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4):
                        y = utils._apply_where_with_out(
                            xp, cond_0_1_0_1_2_3_4, lambda y: -(y), y, ..., y=y
                        )

                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda cond_0_0_1_2, r_return: (cond_0_0_1_2) & (~(r_return)),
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
