# Correctly-rounded arc-tangent for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan/atanf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

p0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[4]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.9999999, dtype=xp.float32, device=device),
            xp.full((), -0.33332986, dtype=xp.float32, device=device),
            xp.full((), 0.19961715, dtype=xp.float32, device=device),
            xp.full((), -0.13109651, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
p1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[5]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.00007655292, dtype=xp.float32, device=device),
            xp.full((), 0.9981035, dtype=xp.float32, device=device),
            xp.full((), 0.017510962, dtype=xp.float32, device=device),
            xp.full((), -0.4130729, dtype=xp.float32, device=device),
            xp.full((), 0.18841027, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
p2: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[5]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -0.006188768, dtype=xp.float32, device=device),
            xp.full((), 1.0456156, dtype=xp.float32, device=device),
            xp.full((), -0.11873139, dtype=xp.float32, device=device),
            xp.full((), -0.23781338, dtype=xp.float32, device=device),
            xp.full((), 0.10300782, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
p3: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[5]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -0.0307224, dtype=xp.float32, device=device),
            xp.full((), 1.176713, dtype=xp.float32, device=device),
            xp.full((), -0.38294777, dtype=xp.float32, device=device),
            xp.full((), 0.00022199114, dtype=xp.float32, device=device),
            xp.full((), 0.022133447, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


def atan[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded arc-tangent for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = atan_impl(xp, device, x)
    return out


def atan_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                        lambda au: utils._cast_bool(
                            xp,
                            (au)
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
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
                                                    2139095040,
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
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda x: (x) + (x), out, ..., x=x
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
        neg: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        neg = utils._apply_where_with_out(
            xp,
            cond,
            lambda u: xp.astype(
                (u) >> (xp.full((), 31, dtype=xp.uint32, device=device)), xp.int32
            ),
            neg,
            ...,
            u=u,
        )
        Neg: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float32]
        Neg = xp.stack(
            [
                xp.full((), 1, dtype=xp.float32, device=device),
                xp.full((), -1, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
        s: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda Neg, neg: utils._index_flat(xp, Neg, xp.astype(neg, xp.uint64)),
            s,
            ...,
            Neg=Neg,
            neg=neg,
        )
        t = utils._apply_where_with_out(
            xp, cond, lambda t, s: (t) * (s), t, ..., t=t, s=s
        )
        reduce: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        reduce = utils._apply_where_with_out(
            xp,
            cond,
            lambda au: xp.astype(
                utils._cast_bool(
                    xp, (au) > (xp.full((), 1065353216, dtype=xp.uint32, device=device))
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
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda t: (xp.full((), 1, dtype=xp.float32, device=device)) / (t),
                    t,
                    ...,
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

        p: utils.ShapedArray[tuple[int], Device, utils.float32]
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(xp, cond, lambda t: (t) * (t), tt, ..., t=t)
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils._cast_bool(
                    xp, (t) <= (xp.full((), 0.25, dtype=xp.float32, device=device))
                ),
                cond_0_0_1,
                ...,
                t=t,
            )
            if True:  # scope
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda reduce, t: (
                                (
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
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (t)
                                        <= (
                                            xp.full(
                                                (),
                                                0.028396606,
                                                dtype=xp.float32,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_1_2,
                            ...,
                            reduce=reduce,
                            t=t,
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

                            t = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda s, t: (s) * (t), t, ..., s=s, t=t
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda t: xp.astype(
                                        utils.mul_add_float32(
                                            xp,
                                            t,
                                            xp.full(
                                                (),
                                                -0.00000011920929,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            t,
                                        ),
                                        utils._float16(xp),
                                    ),
                                    out,
                                    ...,
                                    t=t,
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1045864448, dtype=xp.uint32, device=device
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
                                                0.20660402,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -0.20660402,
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1091944448, dtype=xp.uint32, device=device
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
                                                1.4643553,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -1.4643553,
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                == (
                                    xp.full(
                                        (), 1120083968, dtype=xp.uint32, device=device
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
                                                1.5605468,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (),
                                                -1.5605468,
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    p = utils.Constant.eval(xp, device, p0)
                    c5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda p, tt: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 3),
                            tt,
                            utils._index_flat(xp, p, 2),
                        ),
                        c5,
                        ...,
                        p=p,
                        tt=tt,
                    )
                    c1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda p, tt: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 1),
                            tt,
                            utils._index_flat(xp, p, 0),
                        ),
                        c1,
                        ...,
                        p=p,
                        tt=tt,
                    )
                    c1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda c5, tt, c1: utils.mul_add_float32(
                            xp, c5, (tt) * (tt), c1
                        ),
                        c1,
                        ...,
                        c5=c5,
                        tt=tt,
                        c1=c1,
                    )
                    y = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda t, c1: (t) * (c1), y, ..., t=t, c1=c1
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
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1):
                    p = (
                        (utils.Constant.eval(xp, device, p1))
                        if (
                            utils._cast_bool(
                                xp,
                                (t)
                                <= (xp.full((), 0.5, dtype=xp.float32, device=device)),
                            )
                        )
                        else (
                            (utils.Constant.eval(xp, device, p2))
                            if (
                                utils._cast_bool(
                                    xp,
                                    (t)
                                    <= (
                                        xp.full(
                                            (), 0.75, dtype=xp.float32, device=device
                                        )
                                    ),
                                )
                            )
                            else (utils.Constant.eval(xp, device, p3))
                        )
                    )
                    c3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda p, t: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 4),
                            t,
                            utils._index_flat(xp, p, 3),
                        ),
                        c3,
                        ...,
                        p=p,
                        t=t,
                    )
                    c2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda c3, t, p: utils.mul_add_float32(
                            xp, c3, t, utils._index_flat(xp, p, 2)
                        ),
                        c2,
                        ...,
                        c3=c3,
                        t=t,
                        p=p,
                    )
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda p, t: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 1),
                            t,
                            utils._index_flat(xp, p, 0),
                        ),
                        y,
                        ...,
                        p=p,
                        t=t,
                    )
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda c2, tt, y: utils.mul_add_float32(xp, c2, tt, y),
                        y,
                        ...,
                        c2=c2,
                        tt=tt,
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
                        (xp.full((), 1.5707964, dtype=xp.float32, device=device)) - (y)
                    ),
                    y,
                    ...,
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
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda neg: utils._cast_bool(
                    xp, (neg) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                neg=neg,
            )
            if xp.any(cond_0_0_1_2_3):
                y = utils._apply_where_with_out(
                    xp, cond_0_0_1_2_3, lambda y: -(y), y, ..., y=y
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
