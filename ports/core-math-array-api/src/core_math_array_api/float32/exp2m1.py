# Correctly-rounded base-2 exponent function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2m1/exp2m1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def exp2m1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded base-2 exponent function biased by 1 for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp2m1_impl(xp, device, x)
    return out


def exp2m1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    q: utils.ShapedArray[
        tuple[typing.Literal[3], typing.Literal[2]], Device, utils.float32
    ]
    q = xp.stack(
        [
            xp.stack(
                [
                    xp.full(
                        (),
                        340282350000000000000000000000000000000,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        340282350000000000000000000000000000000,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        340282350000000000000000000000000000000,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        10141205000000000000000000000000,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -1, dtype=xp.float32, device=device),
                    xp.full((), 0.000000014901161, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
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
                lambda ux: utils._cast_bool(
                    xp,
                    (ux) >= (xp.full((), 3251109888, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                ux=ux,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: cond_0, cond_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                > (
                                    xp.full(
                                        (), 2139095040, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_2, lambda x: (x) + (x), out, ..., x=x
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

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                            cond_0_1,
                            ...,
                            cond_0_1=cond_0_1,
                            r_return=r_return,
                        )

                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ux, q: xp.where(
                                utils._cast_bool(
                                    xp,
                                    (ux)
                                    == (
                                        xp.full(
                                            (),
                                            4286578688,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                utils._index_flat(xp, utils._index_flat(xp, q, 2), 0),
                                (utils._index_flat(xp, utils._index_flat(xp, q, 2), 0))
                                + (
                                    utils._index_flat(
                                        xp, utils._index_flat(xp, q, 2), 1
                                    )
                                ),
                            ),
                            out,
                            ...,
                            ux=ux,
                            q=q,
                        )
                        if True:  # scope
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1,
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
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                >= (
                                    xp.full(
                                        (), 1124073472, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_0,
                            ...,
                            ax=ax,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0: cond_0_0,
                                cond_0_1_2_0,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    cond_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            > (
                                                xp.full(
                                                    (),
                                                    2139095040,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3,
                                        ...,
                                        ax=ax,
                                    )
                                    if xp.any(cond_0_1_2_3):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda x: (x) + (x),
                                                out,
                                                ...,
                                                x=x,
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

                                                cond_0_1_2_3 = (
                                                    utils._apply_where_with_out(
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
                                                )

                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda cond_0_1_2_0, r_return: (
                                            (cond_0_1_2_0) & (~(r_return))
                                        ),
                                        cond_0_1_2_0,
                                        ...,
                                        cond_0_1_2_0=cond_0_1_2_0,
                                        r_return=r_return,
                                    )

                                special: utils.ShapedArray[
                                    Shape, Device, utils.int32
                                ] = xp.zeros((), dtype=xp.int32, device=device)
                                special = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x, q: xp.astype(
                                        (
                                            utils._cast_bool(
                                                xp,
                                                (x)
                                                == (
                                                    xp.full(
                                                        (),
                                                        128,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                        & (
                                            utils._cast_bool(
                                                xp,
                                                (
                                                    (
                                                        utils._index_flat(
                                                            xp,
                                                            utils._index_flat(xp, q, 1),
                                                            0,
                                                        )
                                                    )
                                                    + (
                                                        utils._index_flat(
                                                            xp,
                                                            utils._index_flat(xp, q, 1),
                                                            1,
                                                        )
                                                    )
                                                )
                                                == (
                                                    utils._index_flat(
                                                        xp,
                                                        utils._index_flat(xp, q, 1),
                                                        0,
                                                    )
                                                ),
                                            )
                                        ),
                                        xp.uint32,
                                    ),
                                    special,
                                    ...,
                                    x=x,
                                    q=q,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda ux, x, q, special: xp.where(
                                            utils._cast_bool(
                                                xp,
                                                (ux)
                                                == (
                                                    xp.full(
                                                        (),
                                                        2139095040,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            x,
                                            (
                                                utils._index_flat(
                                                    xp,
                                                    utils._index_flat(
                                                        xp,
                                                        q,
                                                        xp.astype(special, xp.uint64),
                                                    ),
                                                    0,
                                                )
                                            )
                                            + (
                                                utils._index_flat(
                                                    xp,
                                                    utils._index_flat(
                                                        xp,
                                                        q,
                                                        xp.astype(special, xp.uint64),
                                                    ),
                                                    1,
                                                )
                                            ),
                                        ),
                                        out,
                                        ...,
                                        ux=ux,
                                        x=x,
                                        q=q,
                                        special=special,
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
                                lambda cond_0_1_0, r_return: (
                                    (cond_0_1_0) & (~(r_return))
                                ),
                                cond_0_1_0,
                                ...,
                                cond_0_1_0=cond_0_1_0,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0: ~(cond_0_0),
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    cond_0_1_0_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            < (
                                                xp.full(
                                                    (),
                                                    1039752991,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0,
                                        ...,
                                        ax=ax,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_0_0: cond_0_1_0_0,
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0):
                                            z2: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            z2 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda z: (z) * (z),
                                                z2,
                                                ...,
                                                z=z,
                                            )
                                            r: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            if True:  # scope
                                                cond_0_1_2_0_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_0_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda ax: utils._cast_bool(
                                                            xp,
                                                            (ax)
                                                            < (
                                                                xp.full(
                                                                    (),
                                                                    1030202572,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                        ),
                                                        cond_0_1_2_0_0,
                                                        ...,
                                                        ax=ax,
                                                    )
                                                )
                                                if True:  # scope
                                                    cond_0_1_2_3_4: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda cond_0_1_2_0_0: (
                                                            cond_0_1_2_0_0
                                                        ),
                                                        cond_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                    )
                                                    if xp.any(cond_0_1_2_3_4):
                                                        if True:  # scope
                                                            cond_0_1_2_3_0_0: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4,
                                                                lambda ax: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (ax)
                                                                        < (
                                                                            xp.full(
                                                                                (),
                                                                                1017786350,
                                                                                dtype=xp.uint32,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_0_0,
                                                                ...,
                                                                ax=ax,
                                                            )
                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4,
                                                                    lambda cond_0_1_2_3_0_0: (
                                                                        cond_0_1_2_3_0_0
                                                                    ),
                                                                    cond_0_1_2_3_4_5,
                                                                    ...,
                                                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5
                                                                ):
                                                                    if True:  # scope
                                                                        cond_0_1_2_3_4_0: utils.ShapedArray[
                                                                            Shape,
                                                                            Device,
                                                                            utils.bool,
                                                                        ] = xp.zeros(
                                                                            (),
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        )
                                                                        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5,
                                                                            lambda ax: (
                                                                                utils._cast_bool(
                                                                                    xp,
                                                                                    (ax)
                                                                                    < (
                                                                                        xp.full(
                                                                                            (),
                                                                                            1001133061,
                                                                                            dtype=xp.uint32,
                                                                                            device=device,
                                                                                        )
                                                                                    ),
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_0,
                                                                            ...,
                                                                            ax=ax,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            cond_0_1_2_3_4_5_6: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.bool,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.bool,
                                                                                device=device,
                                                                            )
                                                                            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5,
                                                                                lambda cond_0_1_2_3_4_0: (
                                                                                    cond_0_1_2_3_4_0
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6,
                                                                                ...,
                                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                            )
                                                                            if xp.any(
                                                                                cond_0_1_2_3_4_5_6
                                                                            ):
                                                                                if True:  # scope
                                                                                    cond_0_1_2_3_4_5_0: utils.ShapedArray[
                                                                                        Shape,
                                                                                        Device,
                                                                                        utils.bool,
                                                                                    ] = xp.zeros(
                                                                                        (),
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                    cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                                        xp,
                                                                                        cond_0_1_2_3_4_5_6,
                                                                                        lambda ax: (
                                                                                            utils._cast_bool(
                                                                                                xp,
                                                                                                (
                                                                                                    ax
                                                                                                )
                                                                                                < (
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        976586870,
                                                                                                        dtype=xp.uint32,
                                                                                                        device=device,
                                                                                                    )
                                                                                                ),
                                                                                            )
                                                                                        ),
                                                                                        cond_0_1_2_3_4_5_0,
                                                                                        ...,
                                                                                        ax=ax,
                                                                                    )
                                                                                    if True:  # scope
                                                                                        cond_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                                                                            Shape,
                                                                                            Device,
                                                                                            utils.bool,
                                                                                        ] = xp.zeros(
                                                                                            (),
                                                                                            dtype=xp.bool,
                                                                                            device=device,
                                                                                        )
                                                                                        cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                                                            xp,
                                                                                            cond_0_1_2_3_4_5_6,
                                                                                            lambda cond_0_1_2_3_4_5_0: (
                                                                                                cond_0_1_2_3_4_5_0
                                                                                            ),
                                                                                            cond_0_1_2_3_4_5_6_7,
                                                                                            ...,
                                                                                            cond_0_1_2_3_4_5_0=cond_0_1_2_3_4_5_0,
                                                                                        )
                                                                                        if xp.any(
                                                                                            cond_0_1_2_3_4_5_6_7
                                                                                        ):
                                                                                            if True:  # scope
                                                                                                cond_0_1_2_3_4_5_6_0: utils.ShapedArray[
                                                                                                    Shape,
                                                                                                    Device,
                                                                                                    utils.bool,
                                                                                                ] = xp.zeros(
                                                                                                    (),
                                                                                                    dtype=xp.bool,
                                                                                                    device=device,
                                                                                                )
                                                                                                cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                                                                                    xp,
                                                                                                    cond_0_1_2_3_4_5_6_7,
                                                                                                    lambda ax: (
                                                                                                        utils._cast_bool(
                                                                                                            xp,
                                                                                                            (
                                                                                                                ax
                                                                                                            )
                                                                                                            < (
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    936586998,
                                                                                                                    dtype=xp.uint32,
                                                                                                                    device=device,
                                                                                                                )
                                                                                                            ),
                                                                                                        )
                                                                                                    ),
                                                                                                    cond_0_1_2_3_4_5_6_0,
                                                                                                    ...,
                                                                                                    ax=ax,
                                                                                                )
                                                                                                if True:  # scope
                                                                                                    cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                                                                                        Shape,
                                                                                                        Device,
                                                                                                        utils.bool,
                                                                                                    ] = xp.zeros(
                                                                                                        (),
                                                                                                        dtype=xp.bool,
                                                                                                        device=device,
                                                                                                    )
                                                                                                    cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                                                                                        xp,
                                                                                                        cond_0_1_2_3_4_5_6_7,
                                                                                                        lambda cond_0_1_2_3_4_5_6_0: (
                                                                                                            cond_0_1_2_3_4_5_6_0
                                                                                                        ),
                                                                                                        cond_0_1_2_3_4_5_6_7_8,
                                                                                                        ...,
                                                                                                        cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                                                                                                    )
                                                                                                    if xp.any(
                                                                                                        cond_0_1_2_3_4_5_6_7_8
                                                                                                    ):
                                                                                                        if True:  # scope
                                                                                                            cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[
                                                                                                                Shape,
                                                                                                                Device,
                                                                                                                utils.bool,
                                                                                                            ] = xp.zeros(
                                                                                                                (),
                                                                                                                dtype=xp.bool,
                                                                                                                device=device,
                                                                                                            )
                                                                                                            cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                                                                                                                xp,
                                                                                                                cond_0_1_2_3_4_5_6_7_8,
                                                                                                                lambda ax: (
                                                                                                                    utils._cast_bool(
                                                                                                                        xp,
                                                                                                                        (
                                                                                                                            ax
                                                                                                                        )
                                                                                                                        < (
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                857726338,
                                                                                                                                dtype=xp.uint32,
                                                                                                                                device=device,
                                                                                                                            )
                                                                                                                        ),
                                                                                                                    )
                                                                                                                ),
                                                                                                                cond_0_1_2_3_4_5_6_7_0,
                                                                                                                ...,
                                                                                                                ax=ax,
                                                                                                            )
                                                                                                            if True:  # scope
                                                                                                                cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                                                                                                                    Shape,
                                                                                                                    Device,
                                                                                                                    utils.bool,
                                                                                                                ] = xp.zeros(
                                                                                                                    (),
                                                                                                                    dtype=xp.bool,
                                                                                                                    device=device,
                                                                                                                )
                                                                                                                cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                                                                                                    xp,
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    lambda cond_0_1_2_3_4_5_6_7_0: (
                                                                                                                        cond_0_1_2_3_4_5_6_7_0
                                                                                                                    ),
                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                    ...,
                                                                                                                    cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                                                                                                )
                                                                                                                if xp.any(
                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9
                                                                                                                ):
                                                                                                                    if True:  # scope
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[
                                                                                                                            Shape,
                                                                                                                            Device,
                                                                                                                            utils.bool,
                                                                                                                        ] = xp.zeros(
                                                                                                                            (),
                                                                                                                            dtype=xp.bool,
                                                                                                                            device=device,
                                                                                                                        )
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                            lambda ax: (
                                                                                                                                utils._cast_bool(
                                                                                                                                    xp,
                                                                                                                                    (
                                                                                                                                        ax
                                                                                                                                    )
                                                                                                                                    < (
                                                                                                                                        xp.full(
                                                                                                                                            (),
                                                                                                                                            624470587,
                                                                                                                                            dtype=xp.uint32,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_0,
                                                                                                                            ...,
                                                                                                                            ax=ax,
                                                                                                                        )
                                                                                                                        if True:  # scope
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                                                                                                                                Shape,
                                                                                                                                Device,
                                                                                                                                utils.bool,
                                                                                                                            ] = xp.zeros(
                                                                                                                                (),
                                                                                                                                dtype=xp.bool,
                                                                                                                                device=device,
                                                                                                                            )
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                                                                                                                xp,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                lambda cond_0_1_2_3_4_5_6_7_8_0: (
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_0
                                                                                                                                ),
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                ...,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                                                                                                                            )
                                                                                                                            if xp.any(
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10
                                                                                                                            ):
                                                                                                                                r = utils._apply_where_with_out(
                                                                                                                                    xp,
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                    lambda: (
                                                                                                                                        xp.full(
                                                                                                                                            (),
                                                                                                                                            0.6931471805599453,
                                                                                                                                            dtype=xp.float64,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                    r,
                                                                                                                                    ...,
                                                                                                                                )

                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                                                                                                                xp,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                lambda cond_0_1_2_3_4_5_6_7_8_9, r_return: (
                                                                                                                                    (
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9
                                                                                                                                    )
                                                                                                                                    & (
                                                                                                                                        ~(
                                                                                                                                            r_return
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                ),
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                ...,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9=cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                r_return=r_return,
                                                                                                                            )

                                                                                                                        if True:  # scope
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_0: utils.ShapedArray[
                                                                                                                                Shape,
                                                                                                                                Device,
                                                                                                                                utils.bool,
                                                                                                                            ] = xp.zeros(
                                                                                                                                (),
                                                                                                                                dtype=xp.bool,
                                                                                                                                device=device,
                                                                                                                            )
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                                                                                                                                xp,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                lambda cond_0_1_2_3_4_5_6_7_8_0: (
                                                                                                                                    ~(
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_0
                                                                                                                                    )
                                                                                                                                ),
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                ...,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                                                                                                                            )
                                                                                                                            if xp.any(
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_0
                                                                                                                            ):
                                                                                                                                r = utils._apply_where_with_out(
                                                                                                                                    xp,
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                    lambda z: (
                                                                                                                                        (
                                                                                                                                            xp.full(
                                                                                                                                                (),
                                                                                                                                                0.6931471805599454,
                                                                                                                                                dtype=xp.float64,
                                                                                                                                                device=device,
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                        + (
                                                                                                                                            (
                                                                                                                                                z
                                                                                                                                            )
                                                                                                                                            * (
                                                                                                                                                xp.full(
                                                                                                                                                    (),
                                                                                                                                                    0.24022650695910072,
                                                                                                                                                    dtype=xp.float64,
                                                                                                                                                    device=device,
                                                                                                                                                )
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                    r,
                                                                                                                                    ...,
                                                                                                                                    z=z,
                                                                                                                                )

                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                                                                                                                xp,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                lambda cond_0_1_2_3_4_5_6_7_8_9, r_return: (
                                                                                                                                    (
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9
                                                                                                                                    )
                                                                                                                                    & (
                                                                                                                                        ~(
                                                                                                                                            r_return
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                ),
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                ...,
                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9=cond_0_1_2_3_4_5_6_7_8_9,
                                                                                                                                r_return=r_return,
                                                                                                                            )

                                                                                                                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                                                                                                    xp,
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    lambda cond_0_1_2_3_4_5_6_7_8, r_return: (
                                                                                                                        (
                                                                                                                            cond_0_1_2_3_4_5_6_7_8
                                                                                                                        )
                                                                                                                        & (
                                                                                                                            ~(
                                                                                                                                r_return
                                                                                                                            )
                                                                                                                        )
                                                                                                                    ),
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    ...,
                                                                                                                    cond_0_1_2_3_4_5_6_7_8=cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    r_return=r_return,
                                                                                                                )

                                                                                                            if True:  # scope
                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_0: utils.ShapedArray[
                                                                                                                    Shape,
                                                                                                                    Device,
                                                                                                                    utils.bool,
                                                                                                                ] = xp.zeros(
                                                                                                                    (),
                                                                                                                    dtype=xp.bool,
                                                                                                                    device=device,
                                                                                                                )
                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                                                                                                                    xp,
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    lambda cond_0_1_2_3_4_5_6_7_0: (
                                                                                                                        ~(
                                                                                                                            cond_0_1_2_3_4_5_6_7_0
                                                                                                                        )
                                                                                                                    ),
                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                    ...,
                                                                                                                    cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                                                                                                )
                                                                                                                if xp.any(
                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0
                                                                                                                ):
                                                                                                                    if True:  # scope
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1: utils.ShapedArray[
                                                                                                                            Shape,
                                                                                                                            Device,
                                                                                                                            utils.bool,
                                                                                                                        ] = xp.zeros(
                                                                                                                            (),
                                                                                                                            dtype=xp.bool,
                                                                                                                            device=device,
                                                                                                                        )
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            lambda ux: (
                                                                                                                                utils._cast_bool(
                                                                                                                                    xp,
                                                                                                                                    (
                                                                                                                                        ux
                                                                                                                                    )
                                                                                                                                    == (
                                                                                                                                        xp.full(
                                                                                                                                            (),
                                                                                                                                            3017297925,
                                                                                                                                            dtype=xp.uint32,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                                                                                            ...,
                                                                                                                            ux=ux,
                                                                                                                        )
                                                                                                                        if xp.any(
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_0_1
                                                                                                                        ):
                                                                                                                            if True:  # scope
                                                                                                                                out = utils._apply_where_with_out(
                                                                                                                                    xp,
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                                                                                                    lambda: (
                                                                                                                                        xp.full(
                                                                                                                                            (),
                                                                                                                                            -0.0000000698196,
                                                                                                                                            dtype=xp.float32,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                    out,
                                                                                                                                    ...,
                                                                                                                                )
                                                                                                                                if True:  # scope
                                                                                                                                    r_return = utils._apply_where_with_out(
                                                                                                                                        xp,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                                                                                                        lambda: (
                                                                                                                                            xp.full(
                                                                                                                                                (),
                                                                                                                                                True,
                                                                                                                                                dtype=xp.bool,
                                                                                                                                                device=device,
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        r_return,
                                                                                                                                        ...,
                                                                                                                                    )
                                                                                                                                    if xp.all(
                                                                                                                                        r_return
                                                                                                                                    ):
                                                                                                                                        return out

                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = utils._apply_where_with_out(
                                                                                                                                        xp,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                                                                                                        lambda: (
                                                                                                                                            xp.full(
                                                                                                                                                (),
                                                                                                                                                False,
                                                                                                                                                dtype=xp.bool,
                                                                                                                                                device=device,
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                                                                                                        ...,
                                                                                                                                    )

                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            lambda cond_0_1_2_3_4_5_6_7_8_9_0, r_return: (
                                                                                                                                (
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0
                                                                                                                                )
                                                                                                                                & (
                                                                                                                                    ~(
                                                                                                                                        r_return
                                                                                                                                    )
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            ...,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0=cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            r_return=r_return,
                                                                                                                        )

                                                                                                                    if True:  # scope
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2: utils.ShapedArray[
                                                                                                                            Shape,
                                                                                                                            Device,
                                                                                                                            utils.bool,
                                                                                                                        ] = xp.zeros(
                                                                                                                            (),
                                                                                                                            dtype=xp.bool,
                                                                                                                            device=device,
                                                                                                                        )
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            lambda ux: (
                                                                                                                                utils._cast_bool(
                                                                                                                                    xp,
                                                                                                                                    (
                                                                                                                                        ux
                                                                                                                                    )
                                                                                                                                    == (
                                                                                                                                        xp.full(
                                                                                                                                            (),
                                                                                                                                            859325069,
                                                                                                                                            dtype=xp.uint32,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                                                                                                                            ...,
                                                                                                                            ux=ux,
                                                                                                                        )
                                                                                                                        if xp.any(
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2
                                                                                                                        ):
                                                                                                                            if True:  # scope
                                                                                                                                out = utils._apply_where_with_out(
                                                                                                                                    xp,
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                                                                                                                                    lambda: (
                                                                                                                                        xp.full(
                                                                                                                                            (),
                                                                                                                                            0.000000029736961,
                                                                                                                                            dtype=xp.float32,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                    ),
                                                                                                                                    out,
                                                                                                                                    ...,
                                                                                                                                )
                                                                                                                                if True:  # scope
                                                                                                                                    r_return = utils._apply_where_with_out(
                                                                                                                                        xp,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                                                                                                                                        lambda: (
                                                                                                                                            xp.full(
                                                                                                                                                (),
                                                                                                                                                True,
                                                                                                                                                dtype=xp.bool,
                                                                                                                                                device=device,
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        r_return,
                                                                                                                                        ...,
                                                                                                                                    )
                                                                                                                                    if xp.all(
                                                                                                                                        r_return
                                                                                                                                    ):
                                                                                                                                        return out

                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
                                                                                                                                        xp,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                                                                                                                                        lambda: (
                                                                                                                                            xp.full(
                                                                                                                                                (),
                                                                                                                                                False,
                                                                                                                                                dtype=xp.bool,
                                                                                                                                                device=device,
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                                                                                                                                        ...,
                                                                                                                                    )

                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            lambda cond_0_1_2_3_4_5_6_7_8_9_0, r_return: (
                                                                                                                                (
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0
                                                                                                                                )
                                                                                                                                & (
                                                                                                                                    ~(
                                                                                                                                        r_return
                                                                                                                                    )
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            ...,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0=cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                            r_return=r_return,
                                                                                                                        )

                                                                                                                    c: utils.ShapedArray[
                                                                                                                        tuple[
                                                                                                                            typing.Literal[
                                                                                                                                3
                                                                                                                            ]
                                                                                                                        ],
                                                                                                                        Device,
                                                                                                                        utils.float64,
                                                                                                                    ]
                                                                                                                    c = xp.stack(
                                                                                                                        [
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                0.6931471805599453,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                0.24022650696367256,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                0.05550410866482101,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                        ],
                                                                                                                        axis=0,
                                                                                                                    )
                                                                                                                    r = utils._apply_where_with_out(
                                                                                                                        xp,
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                        lambda c, z: (
                                                                                                                            (
                                                                                                                                utils._index_flat(
                                                                                                                                    xp,
                                                                                                                                    c,
                                                                                                                                    0,
                                                                                                                                )
                                                                                                                            )
                                                                                                                            + (
                                                                                                                                (
                                                                                                                                    z
                                                                                                                                )
                                                                                                                                * (
                                                                                                                                    (
                                                                                                                                        utils._index_flat(
                                                                                                                                            xp,
                                                                                                                                            c,
                                                                                                                                            1,
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                    + (
                                                                                                                                        (
                                                                                                                                            z
                                                                                                                                        )
                                                                                                                                        * (
                                                                                                                                            utils._index_flat(
                                                                                                                                                xp,
                                                                                                                                                c,
                                                                                                                                                2,
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                )
                                                                                                                            )
                                                                                                                        ),
                                                                                                                        r,
                                                                                                                        ...,
                                                                                                                        c=c,
                                                                                                                        z=z,
                                                                                                                    )

                                                                                                                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                                                                                                    xp,
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    lambda cond_0_1_2_3_4_5_6_7_8, r_return: (
                                                                                                                        (
                                                                                                                            cond_0_1_2_3_4_5_6_7_8
                                                                                                                        )
                                                                                                                        & (
                                                                                                                            ~(
                                                                                                                                r_return
                                                                                                                            )
                                                                                                                        )
                                                                                                                    ),
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    ...,
                                                                                                                    cond_0_1_2_3_4_5_6_7_8=cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    r_return=r_return,
                                                                                                                )

                                                                                                    cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                                                                        xp,
                                                                                                        cond_0_1_2_3_4_5_6_7,
                                                                                                        lambda cond_0_1_2_3_4_5_6_7, r_return: (
                                                                                                            (
                                                                                                                cond_0_1_2_3_4_5_6_7
                                                                                                            )
                                                                                                            & (
                                                                                                                ~(
                                                                                                                    r_return
                                                                                                                )
                                                                                                            )
                                                                                                        ),
                                                                                                        cond_0_1_2_3_4_5_6_7,
                                                                                                        ...,
                                                                                                        cond_0_1_2_3_4_5_6_7=cond_0_1_2_3_4_5_6_7,
                                                                                                        r_return=r_return,
                                                                                                    )

                                                                                                if True:  # scope
                                                                                                    cond_0_1_2_3_4_5_6_7_8_0_1: utils.ShapedArray[
                                                                                                        Shape,
                                                                                                        Device,
                                                                                                        utils.bool,
                                                                                                    ] = xp.zeros(
                                                                                                        (),
                                                                                                        dtype=xp.bool,
                                                                                                        device=device,
                                                                                                    )
                                                                                                    cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                                                                                                        xp,
                                                                                                        cond_0_1_2_3_4_5_6_7,
                                                                                                        lambda cond_0_1_2_3_4_5_6_0: (
                                                                                                            ~(
                                                                                                                cond_0_1_2_3_4_5_6_0
                                                                                                            )
                                                                                                        ),
                                                                                                        cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                        ...,
                                                                                                        cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                                                                                                    )
                                                                                                    if xp.any(
                                                                                                        cond_0_1_2_3_4_5_6_7_8_0_1
                                                                                                    ):
                                                                                                        if True:  # scope
                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0_1: utils.ShapedArray[
                                                                                                                Shape,
                                                                                                                Device,
                                                                                                                utils.bool,
                                                                                                            ] = xp.zeros(
                                                                                                                (),
                                                                                                                dtype=xp.bool,
                                                                                                                device=device,
                                                                                                            )
                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                                                                                                                xp,
                                                                                                                cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                                lambda ux: (
                                                                                                                    utils._cast_bool(
                                                                                                                        xp,
                                                                                                                        (
                                                                                                                            ux
                                                                                                                        )
                                                                                                                        == (
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                948685391,
                                                                                                                                dtype=xp.uint32,
                                                                                                                                device=device,
                                                                                                                            )
                                                                                                                        ),
                                                                                                                    )
                                                                                                                ),
                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                ...,
                                                                                                                ux=ux,
                                                                                                            )
                                                                                                            if xp.any(
                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_0_1
                                                                                                            ):
                                                                                                                if True:  # scope
                                                                                                                    out = utils._apply_where_with_out(
                                                                                                                        xp,
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                        lambda: (
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                0.000046204314,
                                                                                                                                dtype=xp.float32,
                                                                                                                                device=device,
                                                                                                                            )
                                                                                                                        ),
                                                                                                                        out,
                                                                                                                        ...,
                                                                                                                    )
                                                                                                                    if True:  # scope
                                                                                                                        r_return = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                            lambda: (
                                                                                                                                xp.full(
                                                                                                                                    (),
                                                                                                                                    True,
                                                                                                                                    dtype=xp.bool,
                                                                                                                                    device=device,
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            r_return,
                                                                                                                            ...,
                                                                                                                        )
                                                                                                                        if xp.all(
                                                                                                                            r_return
                                                                                                                        ):
                                                                                                                            return out

                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                                                                                                                            xp,
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                            lambda: (
                                                                                                                                xp.full(
                                                                                                                                    (),
                                                                                                                                    False,
                                                                                                                                    dtype=xp.bool,
                                                                                                                                    device=device,
                                                                                                                                )
                                                                                                                            ),
                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                            ...,
                                                                                                                        )

                                                                                                            cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                                                                                                                xp,
                                                                                                                cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                                lambda cond_0_1_2_3_4_5_6_7_8_0_1, r_return: (
                                                                                                                    (
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_0_1
                                                                                                                    )
                                                                                                                    & (
                                                                                                                        ~(
                                                                                                                            r_return
                                                                                                                        )
                                                                                                                    )
                                                                                                                ),
                                                                                                                cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                                ...,
                                                                                                                cond_0_1_2_3_4_5_6_7_8_0_1=cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                                r_return=r_return,
                                                                                                            )

                                                                                                        c_0: utils.ShapedArray[
                                                                                                            tuple[
                                                                                                                typing.Literal[
                                                                                                                    4
                                                                                                                ]
                                                                                                            ],
                                                                                                            Device,
                                                                                                            utils.float64,
                                                                                                        ]
                                                                                                        c_0 = xp.stack(
                                                                                                            [
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    0.6931471805599453,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    0.24022650695910072,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    0.05550410930422927,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    0.009618129107686644,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                            ],
                                                                                                            axis=0,
                                                                                                        )
                                                                                                        r = utils._apply_where_with_out(
                                                                                                            xp,
                                                                                                            cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                            lambda c_0, z, z2: (
                                                                                                                (
                                                                                                                    (
                                                                                                                        utils._index_flat(
                                                                                                                            xp,
                                                                                                                            c_0,
                                                                                                                            0,
                                                                                                                        )
                                                                                                                    )
                                                                                                                    + (
                                                                                                                        (
                                                                                                                            z
                                                                                                                        )
                                                                                                                        * (
                                                                                                                            utils._index_flat(
                                                                                                                                xp,
                                                                                                                                c_0,
                                                                                                                                1,
                                                                                                                            )
                                                                                                                        )
                                                                                                                    )
                                                                                                                )
                                                                                                                + (
                                                                                                                    (
                                                                                                                        z2
                                                                                                                    )
                                                                                                                    * (
                                                                                                                        (
                                                                                                                            utils._index_flat(
                                                                                                                                xp,
                                                                                                                                c_0,
                                                                                                                                2,
                                                                                                                            )
                                                                                                                        )
                                                                                                                        + (
                                                                                                                            (
                                                                                                                                z
                                                                                                                            )
                                                                                                                            * (
                                                                                                                                utils._index_flat(
                                                                                                                                    xp,
                                                                                                                                    c_0,
                                                                                                                                    3,
                                                                                                                                )
                                                                                                                            )
                                                                                                                        )
                                                                                                                    )
                                                                                                                )
                                                                                                            ),
                                                                                                            r,
                                                                                                            ...,
                                                                                                            c_0=c_0,
                                                                                                            z=z,
                                                                                                            z2=z2,
                                                                                                        )

                                                                                                    cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                                                                        xp,
                                                                                                        cond_0_1_2_3_4_5_6_7,
                                                                                                        lambda cond_0_1_2_3_4_5_6_7, r_return: (
                                                                                                            (
                                                                                                                cond_0_1_2_3_4_5_6_7
                                                                                                            )
                                                                                                            & (
                                                                                                                ~(
                                                                                                                    r_return
                                                                                                                )
                                                                                                            )
                                                                                                        ),
                                                                                                        cond_0_1_2_3_4_5_6_7,
                                                                                                        ...,
                                                                                                        cond_0_1_2_3_4_5_6_7=cond_0_1_2_3_4_5_6_7,
                                                                                                        r_return=r_return,
                                                                                                    )

                                                                                        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                                            xp,
                                                                                            cond_0_1_2_3_4_5_6,
                                                                                            lambda cond_0_1_2_3_4_5_6, r_return: (
                                                                                                (
                                                                                                    cond_0_1_2_3_4_5_6
                                                                                                )
                                                                                                & (
                                                                                                    ~(
                                                                                                        r_return
                                                                                                    )
                                                                                                )
                                                                                            ),
                                                                                            cond_0_1_2_3_4_5_6,
                                                                                            ...,
                                                                                            cond_0_1_2_3_4_5_6=cond_0_1_2_3_4_5_6,
                                                                                            r_return=r_return,
                                                                                        )

                                                                                    if True:  # scope
                                                                                        cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[
                                                                                            Shape,
                                                                                            Device,
                                                                                            utils.bool,
                                                                                        ] = xp.zeros(
                                                                                            (),
                                                                                            dtype=xp.bool,
                                                                                            device=device,
                                                                                        )
                                                                                        cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                                                                                            xp,
                                                                                            cond_0_1_2_3_4_5_6,
                                                                                            lambda cond_0_1_2_3_4_5_0: (
                                                                                                ~(
                                                                                                    cond_0_1_2_3_4_5_0
                                                                                                )
                                                                                            ),
                                                                                            cond_0_1_2_3_4_5_6_7_0_1,
                                                                                            ...,
                                                                                            cond_0_1_2_3_4_5_0=cond_0_1_2_3_4_5_0,
                                                                                        )
                                                                                        if xp.any(
                                                                                            cond_0_1_2_3_4_5_6_7_0_1
                                                                                        ):
                                                                                            c_0_1: utils.ShapedArray[
                                                                                                tuple[
                                                                                                    typing.Literal[
                                                                                                        5
                                                                                                    ]
                                                                                                ],
                                                                                                Device,
                                                                                                utils.float64,
                                                                                            ]
                                                                                            c_0_1 = xp.stack(
                                                                                                [
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.6931471805599453,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.2402265069590641,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.055504108664832436,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.009618134417479019,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.001333355815169557,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                ],
                                                                                                axis=0,
                                                                                            )
                                                                                            r = utils._apply_where_with_out(
                                                                                                xp,
                                                                                                cond_0_1_2_3_4_5_6_7_0_1,
                                                                                                lambda c_0_1, z, z2: (
                                                                                                    (
                                                                                                        (
                                                                                                            utils._index_flat(
                                                                                                                xp,
                                                                                                                c_0_1,
                                                                                                                0,
                                                                                                            )
                                                                                                        )
                                                                                                        + (
                                                                                                            (
                                                                                                                z
                                                                                                            )
                                                                                                            * (
                                                                                                                utils._index_flat(
                                                                                                                    xp,
                                                                                                                    c_0_1,
                                                                                                                    1,
                                                                                                                )
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                    + (
                                                                                                        (
                                                                                                            z2
                                                                                                        )
                                                                                                        * (
                                                                                                            (
                                                                                                                utils._index_flat(
                                                                                                                    xp,
                                                                                                                    c_0_1,
                                                                                                                    2,
                                                                                                                )
                                                                                                            )
                                                                                                            + (
                                                                                                                (
                                                                                                                    z
                                                                                                                )
                                                                                                                * (
                                                                                                                    (
                                                                                                                        utils._index_flat(
                                                                                                                            xp,
                                                                                                                            c_0_1,
                                                                                                                            3,
                                                                                                                        )
                                                                                                                    )
                                                                                                                    + (
                                                                                                                        (
                                                                                                                            z
                                                                                                                        )
                                                                                                                        * (
                                                                                                                            utils._index_flat(
                                                                                                                                xp,
                                                                                                                                c_0_1,
                                                                                                                                4,
                                                                                                                            )
                                                                                                                        )
                                                                                                                    )
                                                                                                                )
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                ),
                                                                                                r,
                                                                                                ...,
                                                                                                c_0_1=c_0_1,
                                                                                                z=z,
                                                                                                z2=z2,
                                                                                            )

                                                                                        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                                            xp,
                                                                                            cond_0_1_2_3_4_5_6,
                                                                                            lambda cond_0_1_2_3_4_5_6, r_return: (
                                                                                                (
                                                                                                    cond_0_1_2_3_4_5_6
                                                                                                )
                                                                                                & (
                                                                                                    ~(
                                                                                                        r_return
                                                                                                    )
                                                                                                )
                                                                                            ),
                                                                                            cond_0_1_2_3_4_5_6,
                                                                                            ...,
                                                                                            cond_0_1_2_3_4_5_6=cond_0_1_2_3_4_5_6,
                                                                                            r_return=r_return,
                                                                                        )

                                                                            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5,
                                                                                lambda cond_0_1_2_3_4_5, r_return: (
                                                                                    (
                                                                                        cond_0_1_2_3_4_5
                                                                                    )
                                                                                    & (
                                                                                        ~(
                                                                                            r_return
                                                                                        )
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5,
                                                                                ...,
                                                                                cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                                                                                r_return=r_return,
                                                                            )

                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            cond_0_1_2_3_4_5_6_0_1: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.bool,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.bool,
                                                                                device=device,
                                                                            )
                                                                            cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5,
                                                                                lambda cond_0_1_2_3_4_0: (
                                                                                    ~(
                                                                                        cond_0_1_2_3_4_0
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1,
                                                                                ...,
                                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                            )
                                                                            if xp.any(
                                                                                cond_0_1_2_3_4_5_6_0_1
                                                                            ):
                                                                                c_0_1_2: utils.ShapedArray[
                                                                                    tuple[
                                                                                        typing.Literal[
                                                                                            6
                                                                                        ]
                                                                                    ],
                                                                                    Device,
                                                                                    utils.float64,
                                                                                ]
                                                                                c_0_1_2 = xp.stack(
                                                                                    [
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.6931471805599454,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.24022650695910067,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.05550410866322344,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.009618129107951784,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.0013333656890870747,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.0001540353035411431,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                    ],
                                                                                    axis=0,
                                                                                )
                                                                                r = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_6_0_1,
                                                                                    lambda c_0_1_2, z, z2: (
                                                                                        (
                                                                                            (
                                                                                                utils._index_flat(
                                                                                                    xp,
                                                                                                    c_0_1_2,
                                                                                                    0,
                                                                                                )
                                                                                            )
                                                                                            + (
                                                                                                (
                                                                                                    z
                                                                                                )
                                                                                                * (
                                                                                                    utils._index_flat(
                                                                                                        xp,
                                                                                                        c_0_1_2,
                                                                                                        1,
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                z2
                                                                                            )
                                                                                            * (
                                                                                                (
                                                                                                    (
                                                                                                        utils._index_flat(
                                                                                                            xp,
                                                                                                            c_0_1_2,
                                                                                                            2,
                                                                                                        )
                                                                                                    )
                                                                                                    + (
                                                                                                        (
                                                                                                            z
                                                                                                        )
                                                                                                        * (
                                                                                                            utils._index_flat(
                                                                                                                xp,
                                                                                                                c_0_1_2,
                                                                                                                3,
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                                + (
                                                                                                    (
                                                                                                        z2
                                                                                                    )
                                                                                                    * (
                                                                                                        (
                                                                                                            utils._index_flat(
                                                                                                                xp,
                                                                                                                c_0_1_2,
                                                                                                                4,
                                                                                                            )
                                                                                                        )
                                                                                                        + (
                                                                                                            (
                                                                                                                z
                                                                                                            )
                                                                                                            * (
                                                                                                                utils._index_flat(
                                                                                                                    xp,
                                                                                                                    c_0_1_2,
                                                                                                                    5,
                                                                                                                )
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    ),
                                                                                    r,
                                                                                    ...,
                                                                                    c_0_1_2=c_0_1_2,
                                                                                    z=z,
                                                                                    z2=z2,
                                                                                )

                                                                            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5,
                                                                                lambda cond_0_1_2_3_4_5, r_return: (
                                                                                    (
                                                                                        cond_0_1_2_3_4_5
                                                                                    )
                                                                                    & (
                                                                                        ~(
                                                                                            r_return
                                                                                        )
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5,
                                                                                ...,
                                                                                cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                                                                                r_return=r_return,
                                                                            )

                                                                cond_0_1_2_3_4 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4,
                                                                    lambda cond_0_1_2_3_4, r_return: (
                                                                        (cond_0_1_2_3_4)
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4,
                                                                    ...,
                                                                    cond_0_1_2_3_4=cond_0_1_2_3_4,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_0_1: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4,
                                                                    lambda cond_0_1_2_3_0_0: (
                                                                        ~(
                                                                            cond_0_1_2_3_0_0
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1,
                                                                    ...,
                                                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_0_1
                                                                ):
                                                                    c_0_1_2_3: utils.ShapedArray[
                                                                        tuple[
                                                                            typing.Literal[
                                                                                7
                                                                            ]
                                                                        ],
                                                                        Device,
                                                                        utils.float64,
                                                                    ]
                                                                    c_0_1_2_3 = xp.stack(
                                                                        [
                                                                            xp.full(
                                                                                (),
                                                                                0.6931471805599453,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.24022650695910544,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.05550410866481867,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.009618129095800282,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.0013333558164648996,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.0001540427006814203,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.000015252733783448092,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                        ],
                                                                        axis=0,
                                                                    )
                                                                    r = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1,
                                                                        lambda c_0_1_2_3, z, z2: (
                                                                            (
                                                                                (
                                                                                    utils._index_flat(
                                                                                        xp,
                                                                                        c_0_1_2_3,
                                                                                        0,
                                                                                    )
                                                                                )
                                                                                + (
                                                                                    (z)
                                                                                    * (
                                                                                        utils._index_flat(
                                                                                            xp,
                                                                                            c_0_1_2_3,
                                                                                            1,
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                            + (
                                                                                (z2)
                                                                                * (
                                                                                    (
                                                                                        (
                                                                                            utils._index_flat(
                                                                                                xp,
                                                                                                c_0_1_2_3,
                                                                                                2,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                z
                                                                                            )
                                                                                            * (
                                                                                                utils._index_flat(
                                                                                                    xp,
                                                                                                    c_0_1_2_3,
                                                                                                    3,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        (
                                                                                            z2
                                                                                        )
                                                                                        * (
                                                                                            (
                                                                                                utils._index_flat(
                                                                                                    xp,
                                                                                                    c_0_1_2_3,
                                                                                                    4,
                                                                                                )
                                                                                            )
                                                                                            + (
                                                                                                (
                                                                                                    z
                                                                                                )
                                                                                                * (
                                                                                                    (
                                                                                                        utils._index_flat(
                                                                                                            xp,
                                                                                                            c_0_1_2_3,
                                                                                                            5,
                                                                                                        )
                                                                                                    )
                                                                                                    + (
                                                                                                        (
                                                                                                            z
                                                                                                        )
                                                                                                        * (
                                                                                                            utils._index_flat(
                                                                                                                xp,
                                                                                                                c_0_1_2_3,
                                                                                                                6,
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
                                                                        r,
                                                                        ...,
                                                                        c_0_1_2_3=c_0_1_2_3,
                                                                        z=z,
                                                                        z2=z2,
                                                                    )

                                                                cond_0_1_2_3_4 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4,
                                                                    lambda cond_0_1_2_3_4, r_return: (
                                                                        (cond_0_1_2_3_4)
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4,
                                                                    ...,
                                                                    cond_0_1_2_3_4=cond_0_1_2_3_4,
                                                                    r_return=r_return,
                                                                )

                                                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda cond_0_1_2_3_0, r_return: (
                                                            (cond_0_1_2_3_0)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_0,
                                                        ...,
                                                        cond_0_1_2_3_0=cond_0_1_2_3_0,
                                                        r_return=r_return,
                                                    )

                                                if True:  # scope
                                                    cond_0_1_2_3_4_0_1: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda cond_0_1_2_0_0: (
                                                            ~(cond_0_1_2_0_0)
                                                        ),
                                                        cond_0_1_2_3_4_0_1,
                                                        ...,
                                                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                    )
                                                    if xp.any(cond_0_1_2_3_4_0_1):
                                                        c_0_1_2_3_4: utils.ShapedArray[
                                                            tuple[typing.Literal[8]],
                                                            Device,
                                                            utils.float64,
                                                        ]
                                                        c_0_1_2_3_4 = xp.stack(
                                                            [
                                                                xp.full(
                                                                    (),
                                                                    0.6931471805599453,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.24022650695910078,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.05550410866490448,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.009618129107593989,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.0013333557866797964,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.0001540353074233086,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.000015255751829253785,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.0000013215486693701843,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                            ],
                                                            axis=0,
                                                        )
                                                        r = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1,
                                                            lambda c_0_1_2_3_4, z, z2: (
                                                                (
                                                                    (
                                                                        (
                                                                            utils._index_flat(
                                                                                xp,
                                                                                c_0_1_2_3_4,
                                                                                0,
                                                                            )
                                                                        )
                                                                        + (
                                                                            (z)
                                                                            * (
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    c_0_1_2_3_4,
                                                                                    1,
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                    + (
                                                                        (z2)
                                                                        * (
                                                                            (
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    c_0_1_2_3_4,
                                                                                    2,
                                                                                )
                                                                            )
                                                                            + (
                                                                                (z)
                                                                                * (
                                                                                    utils._index_flat(
                                                                                        xp,
                                                                                        c_0_1_2_3_4,
                                                                                        3,
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                )
                                                                + (
                                                                    ((z2) * (z2))
                                                                    * (
                                                                        (
                                                                            (
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    c_0_1_2_3_4,
                                                                                    4,
                                                                                )
                                                                            )
                                                                            + (
                                                                                (z)
                                                                                * (
                                                                                    utils._index_flat(
                                                                                        xp,
                                                                                        c_0_1_2_3_4,
                                                                                        5,
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                        + (
                                                                            (z2)
                                                                            * (
                                                                                (
                                                                                    utils._index_flat(
                                                                                        xp,
                                                                                        c_0_1_2_3_4,
                                                                                        6,
                                                                                    )
                                                                                )
                                                                                + (
                                                                                    (z)
                                                                                    * (
                                                                                        utils._index_flat(
                                                                                            xp,
                                                                                            c_0_1_2_3_4,
                                                                                            7,
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                )
                                                            ),
                                                            r,
                                                            ...,
                                                            c_0_1_2_3_4=c_0_1_2_3_4,
                                                            z=z,
                                                            z2=z2,
                                                        )

                                                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda cond_0_1_2_3_0, r_return: (
                                                            (cond_0_1_2_3_0)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_0,
                                                        ...,
                                                        cond_0_1_2_3_0=cond_0_1_2_3_0,
                                                        r_return=r_return,
                                                    )

                                            r = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda r, z: (r) * (z),
                                                r,
                                                ...,
                                                r=r,
                                                z=z,
                                            )
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda r: xp.astype(r, xp.float32),
                                                    out,
                                                    ...,
                                                    r=r,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0,
                                                            lambda: xp.full(
                                                                (),
                                                                True,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            r_return,
                                                            ...,
                                                        )
                                                    )
                                                    if xp.all(r_return):
                                                        return out

                                                    cond_0_1_2_3_0 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_0,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_2_0_1, r_return: (
                                                (cond_0_1_2_0_1) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1,
                                            ...,
                                            cond_0_1_2_0_1=cond_0_1_2_0_1,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                            cond_0_1_2_3_0_1,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0_1):
                                            c_0_1_2_3_4_5: utils.ShapedArray[
                                                tuple[typing.Literal[6]],
                                                Device,
                                                utils.float64,
                                            ]
                                            c_0_1_2_3_4_5 = xp.stack(
                                                [
                                                    xp.full(
                                                        (),
                                                        0.043321698784995886,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.0009383847928200837,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.000013550807712983854,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.00000014676119301623784,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.000000001271309415715539,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.000000000009382438953978075,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                ],
                                                axis=0,
                                            )
                                            tb: utils.ShapedArray[
                                                tuple[typing.Literal[16]],
                                                Device,
                                                utils.float64,
                                            ]
                                            tb = xp.stack(
                                                [
                                                    xp.full(
                                                        (),
                                                        1,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.0442737824274138,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.0905077326652577,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.1387886347566916,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.189207115002721,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.241857812073484,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.2968395546510096,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.3542555469368927,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.4142135623730951,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.4768261459394993,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.5422108254079405,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.6104903319492543,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.681792830507429,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.7562521603732995,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.8340080864093424,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        1.9152065613971474,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                ],
                                                axis=0,
                                            )
                                            a: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            a = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda z: (
                                                    (
                                                        xp.full(
                                                            (),
                                                            16,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    * (z)
                                                ),
                                                a,
                                                ...,
                                                z=z,
                                            )
                                            ia: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            ia = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda a: xp.floor(a),
                                                ia,
                                                ...,
                                                a=a,
                                            )
                                            h: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            h = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda a, ia: (a) - (ia),
                                                h,
                                                ...,
                                                a=a,
                                                ia=ia,
                                            )
                                            h2: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            h2 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda h: (h) * (h),
                                                h2,
                                                ...,
                                                h=h,
                                            )
                                            i: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            i = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda ia: xp.astype(ia, xp.int64),
                                                i,
                                                ...,
                                                ia=ia,
                                            )
                                            j: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            j = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda i: (
                                                    (i)
                                                    & (
                                                        xp.full(
                                                            (),
                                                            15,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                                j,
                                                ...,
                                                i=i,
                                            )
                                            e: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            e = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda i, j: (i) - (j),
                                                e,
                                                ...,
                                                i=i,
                                                j=j,
                                            )
                                            e = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda e: (
                                                    (e)
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            4,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                                e,
                                                ...,
                                                e=e,
                                            )
                                            s: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            s = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda tb, j: utils._index_flat(
                                                    xp, tb, xp.astype(j, xp.uint64)
                                                ),
                                                s,
                                                ...,
                                                tb=tb,
                                                j=j,
                                            )
                                            su: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            su = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda e: utils._view_uint64_as_float64(
                                                    xp,
                                                    xp.astype(
                                                        (
                                                            (e)
                                                            + (
                                                                xp.full(
                                                                    (),
                                                                    1023,
                                                                    dtype=xp.int64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                        << (
                                                            xp.full(
                                                                (),
                                                                52,
                                                                dtype=xp.int64,
                                                                device=device,
                                                            )
                                                        ),
                                                        xp.uint64,
                                                    ),
                                                ),
                                                su,
                                                ...,
                                                e=e,
                                            )
                                            s = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda s, su: (s) * (su),
                                                s,
                                                ...,
                                                s=s,
                                                su=su,
                                            )
                                            c0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            c0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda c_0_1_2_3_4_5, h: (
                                                    (
                                                        utils._index_flat(
                                                            xp, c_0_1_2_3_4_5, 0
                                                        )
                                                    )
                                                    + (
                                                        (h)
                                                        * (
                                                            utils._index_flat(
                                                                xp, c_0_1_2_3_4_5, 1
                                                            )
                                                        )
                                                    )
                                                ),
                                                c0,
                                                ...,
                                                c_0_1_2_3_4_5=c_0_1_2_3_4_5,
                                                h=h,
                                            )
                                            c2: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            c2 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda c_0_1_2_3_4_5, h: (
                                                    (
                                                        utils._index_flat(
                                                            xp, c_0_1_2_3_4_5, 2
                                                        )
                                                    )
                                                    + (
                                                        (h)
                                                        * (
                                                            utils._index_flat(
                                                                xp, c_0_1_2_3_4_5, 3
                                                            )
                                                        )
                                                    )
                                                ),
                                                c2,
                                                ...,
                                                c_0_1_2_3_4_5=c_0_1_2_3_4_5,
                                                h=h,
                                            )
                                            c4: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            c4 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda c_0_1_2_3_4_5, h: (
                                                    (
                                                        utils._index_flat(
                                                            xp, c_0_1_2_3_4_5, 4
                                                        )
                                                    )
                                                    + (
                                                        (h)
                                                        * (
                                                            utils._index_flat(
                                                                xp, c_0_1_2_3_4_5, 5
                                                            )
                                                        )
                                                    )
                                                ),
                                                c4,
                                                ...,
                                                c_0_1_2_3_4_5=c_0_1_2_3_4_5,
                                                h=h,
                                            )
                                            c0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda c0, h2, c2, c4: (
                                                    (c0)
                                                    + ((h2) * ((c2) + ((h2) * (c4))))
                                                ),
                                                c0,
                                                ...,
                                                c0=c0,
                                                h2=h2,
                                                c2=c2,
                                                c4=c4,
                                            )
                                            w: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            w = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda s, h: (s) * (h),
                                                w,
                                                ...,
                                                s=s,
                                                h=h,
                                            )
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda s, w, c0: xp.astype(
                                                        (
                                                            (s)
                                                            - (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                        + ((w) * (c0)),
                                                        xp.float32,
                                                    ),
                                                    out,
                                                    ...,
                                                    s=s,
                                                    w=w,
                                                    c0=c0,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1,
                                                            lambda: xp.full(
                                                                (),
                                                                True,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            r_return,
                                                            ...,
                                                        )
                                                    )
                                                    if xp.all(r_return):
                                                        return out

                                                    cond_0_1_2_3_0_1 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_0_1,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_2_0_1, r_return: (
                                                (cond_0_1_2_0_1) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1,
                                            ...,
                                            cond_0_1_2_0_1=cond_0_1_2_0_1,
                                            r_return=r_return,
                                        )

                            cond_0_1_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_1_0, r_return: (
                                    (cond_0_1_0) & (~(r_return))
                                ),
                                cond_0_1_0,
                                ...,
                                cond_0_1_0=cond_0_1_0,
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
