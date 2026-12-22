# Correctly-rounded base-10 exponent function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp10m1/exp10m1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def exp10m1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded base-10 exponent function biased by 1 for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp10m1_impl(xp, device, x)
    return out


def exp10m1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    c: utils.ShapedArray[tuple[typing.Literal[6]], Device, utils.float64]
    c = xp.stack(
        [
            xp.full((), 0.043321698784995886, dtype=xp.float64, device=device),
            xp.full((), 0.0009383847928200837, dtype=xp.float64, device=device),
            xp.full((), 0.000013550807712983854, dtype=xp.float64, device=device),
            xp.full((), 0.00000014676119301623784, dtype=xp.float64, device=device),
            xp.full((), 0.000000001271309415715539, dtype=xp.float64, device=device),
            xp.full((), 0.000000000009382438953978075, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    tb: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.float64]
    tb = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079405, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    q: utils.ShapedArray[
        tuple[typing.Literal[2], typing.Literal[2]], Device, utils.float32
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
                    xp.full((), -1, dtype=xp.float32, device=device),
                    xp.full((), 0.000000014901161, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    iln10h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    iln10h = xp.full((), 53.15084946155548, dtype=xp.float64, device=device)
    iln10l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    iln10l = xp.full((), 0.00000005664231660889386, dtype=xp.float64, device=device)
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
                    xp, (ux) > (xp.full((), 3237008113, dtype=xp.uint32, device=device))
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
                                utils._index_flat(xp, utils._index_flat(xp, q, 1), 0),
                                (utils._index_flat(xp, utils._index_flat(xp, q, 1), 0))
                                + (
                                    utils._index_flat(
                                        xp, utils._index_flat(xp, q, 1), 1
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
                                > (
                                    xp.full(
                                        (), 1109008538, dtype=xp.uint32, device=device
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
                                            >= (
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

                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda q: (
                                            (
                                                utils._index_flat(
                                                    xp, utils._index_flat(xp, q, 0), 0
                                                )
                                            )
                                            + (
                                                utils._index_flat(
                                                    xp, utils._index_flat(xp, q, 0), 1
                                                )
                                            )
                                        ),
                                        out,
                                        ...,
                                        q=q,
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
                                                    1032439300,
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
                                                                    1024860923,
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
                                                                                1015772835,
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
                                                                                            1003285764,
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
                                                                                                        986657771,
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
                                                                                                                    962238059,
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
                                                                                                                                922634827,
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
                                                                                                                                            843087673,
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
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                        lambda ax: (
                                                                                                                                            utils._cast_bool(
                                                                                                                                                xp,
                                                                                                                                                (
                                                                                                                                                    ax
                                                                                                                                                )
                                                                                                                                                < (
                                                                                                                                                    xp.full(
                                                                                                                                                        (),
                                                                                                                                                        610163673,
                                                                                                                                                        dtype=xp.uint32,
                                                                                                                                                        device=device,
                                                                                                                                                    )
                                                                                                                                                ),
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                                        ...,
                                                                                                                                        ax=ax,
                                                                                                                                    )
                                                                                                                                    if True:  # scope
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                                                                                                                                            Shape,
                                                                                                                                            Device,
                                                                                                                                            utils.bool,
                                                                                                                                        ] = xp.zeros(
                                                                                                                                            (),
                                                                                                                                            dtype=xp.bool,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                                                                                                                                            xp,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            lambda cond_0_1_2_3_4_5_6_7_8_9_0: (
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_0
                                                                                                                                            ),
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                                                                                                            ...,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0=cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                                        )
                                                                                                                                        if xp.any(
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11
                                                                                                                                        ):
                                                                                                                                            r = utils._apply_where_with_out(
                                                                                                                                                xp,
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                                                                                                                lambda: (
                                                                                                                                                    xp.full(
                                                                                                                                                        (),
                                                                                                                                                        2.302585092994046,
                                                                                                                                                        dtype=xp.float64,
                                                                                                                                                        device=device,
                                                                                                                                                    )
                                                                                                                                                ),
                                                                                                                                                r,
                                                                                                                                                ...,
                                                                                                                                            )

                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                                                                                                                            xp,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            lambda cond_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                                                                                                                                (
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10
                                                                                                                                                )
                                                                                                                                                & (
                                                                                                                                                    ~(
                                                                                                                                                        r_return
                                                                                                                                                    )
                                                                                                                                                )
                                                                                                                                            ),
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            ...,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10=cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            r_return=r_return,
                                                                                                                                        )

                                                                                                                                    if True:  # scope
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_0: utils.ShapedArray[
                                                                                                                                            Shape,
                                                                                                                                            Device,
                                                                                                                                            utils.bool,
                                                                                                                                        ] = xp.zeros(
                                                                                                                                            (),
                                                                                                                                            dtype=xp.bool,
                                                                                                                                            device=device,
                                                                                                                                        )
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                                                                                                                                            xp,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            lambda cond_0_1_2_3_4_5_6_7_8_9_0: (
                                                                                                                                                ~(
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0
                                                                                                                                                )
                                                                                                                                            ),
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                                                                                                                            ...,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_0=cond_0_1_2_3_4_5_6_7_8_9_0,
                                                                                                                                        )
                                                                                                                                        if xp.any(
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_0
                                                                                                                                        ):
                                                                                                                                            if True:  # scope
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                                                                                                                                                    Shape,
                                                                                                                                                    Device,
                                                                                                                                                    utils.bool,
                                                                                                                                                ] = xp.zeros(
                                                                                                                                                    (),
                                                                                                                                                    dtype=xp.bool,
                                                                                                                                                    device=device,
                                                                                                                                                )
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                                                                                                                                                    xp,
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                                                                                                                                    lambda ux: (
                                                                                                                                                        utils._cast_bool(
                                                                                                                                                            xp,
                                                                                                                                                            (
                                                                                                                                                                ux
                                                                                                                                                            )
                                                                                                                                                            == (
                                                                                                                                                                xp.full(
                                                                                                                                                                    (),
                                                                                                                                                                    748243835,
                                                                                                                                                                    dtype=xp.uint32,
                                                                                                                                                                    device=device,
                                                                                                                                                                )
                                                                                                                                                            ),
                                                                                                                                                        )
                                                                                                                                                    ),
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                                                                                                                    ...,
                                                                                                                                                    ux=ux,
                                                                                                                                                )
                                                                                                                                                if xp.any(
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12
                                                                                                                                                ):
                                                                                                                                                    if True:  # scope
                                                                                                                                                        out = utils._apply_where_with_out(
                                                                                                                                                            xp,
                                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                                                                                                                            lambda: (
                                                                                                                                                                xp.full(
                                                                                                                                                                    (),
                                                                                                                                                                    0.000000000010032137,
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
                                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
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

                                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                                                                                                                                                                xp,
                                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                                                                                                                                lambda: (
                                                                                                                                                                    xp.full(
                                                                                                                                                                        (),
                                                                                                                                                                        False,
                                                                                                                                                                        dtype=xp.bool,
                                                                                                                                                                        device=device,
                                                                                                                                                                    )
                                                                                                                                                                ),
                                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                                                                                                                                ...,
                                                                                                                                                            )

                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                                                                                                                                                    xp,
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                                                                                                                                    lambda cond_0_1_2_3_4_5_6_7_8_9_10_11_0, r_return: (
                                                                                                                                                        (
                                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_0
                                                                                                                                                        )
                                                                                                                                                        & (
                                                                                                                                                            ~(
                                                                                                                                                                r_return
                                                                                                                                                            )
                                                                                                                                                        )
                                                                                                                                                    ),
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                                                                                                                                    ...,
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0=cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                                                                                                                                    r_return=r_return,
                                                                                                                                                )

                                                                                                                                            r = utils._apply_where_with_out(
                                                                                                                                                xp,
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                                                                                                                                lambda z: (
                                                                                                                                                    (
                                                                                                                                                        xp.full(
                                                                                                                                                            (),
                                                                                                                                                            2.302585092994046,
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
                                                                                                                                                                2.650949055239199,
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

                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                                                                                                                            xp,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            lambda cond_0_1_2_3_4_5_6_7_8_9_10, r_return: (
                                                                                                                                                (
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10
                                                                                                                                                )
                                                                                                                                                & (
                                                                                                                                                    ~(
                                                                                                                                                        r_return
                                                                                                                                                    )
                                                                                                                                                )
                                                                                                                                            ),
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            ...,
                                                                                                                                            cond_0_1_2_3_4_5_6_7_8_9_10=cond_0_1_2_3_4_5_6_7_8_9_10,
                                                                                                                                            r_return=r_return,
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
                                                                                                                                if True:  # scope
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1: utils.ShapedArray[
                                                                                                                                        Shape,
                                                                                                                                        Device,
                                                                                                                                        utils.bool,
                                                                                                                                    ] = xp.zeros(
                                                                                                                                        (),
                                                                                                                                        dtype=xp.bool,
                                                                                                                                        device=device,
                                                                                                                                    )
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1 = utils._apply_where_with_out(
                                                                                                                                        xp,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                        lambda ux: (
                                                                                                                                            utils._cast_bool(
                                                                                                                                                xp,
                                                                                                                                                (
                                                                                                                                                    ux
                                                                                                                                                )
                                                                                                                                                == (
                                                                                                                                                    xp.full(
                                                                                                                                                        (),
                                                                                                                                                        3069845851,
                                                                                                                                                        dtype=xp.uint32,
                                                                                                                                                        device=device,
                                                                                                                                                    )
                                                                                                                                                ),
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1,
                                                                                                                                        ...,
                                                                                                                                        ux=ux,
                                                                                                                                    )
                                                                                                                                    if xp.any(
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1
                                                                                                                                    ):
                                                                                                                                        if True:  # scope
                                                                                                                                            out = utils._apply_where_with_out(
                                                                                                                                                xp,
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1,
                                                                                                                                                lambda: (
                                                                                                                                                    xp.full(
                                                                                                                                                        (),
                                                                                                                                                        -0.00001716439,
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
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1,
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

                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1 = utils._apply_where_with_out(
                                                                                                                                                    xp,
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1,
                                                                                                                                                    lambda: (
                                                                                                                                                        xp.full(
                                                                                                                                                            (),
                                                                                                                                                            False,
                                                                                                                                                            dtype=xp.bool,
                                                                                                                                                            device=device,
                                                                                                                                                        )
                                                                                                                                                    ),
                                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1,
                                                                                                                                                    ...,
                                                                                                                                                )

                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                                                                                                                                        xp,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                        lambda cond_0_1_2_3_4_5_6_7_8_9_10_0, r_return: (
                                                                                                                                            (
                                                                                                                                                cond_0_1_2_3_4_5_6_7_8_9_10_0
                                                                                                                                            )
                                                                                                                                            & (
                                                                                                                                                ~(
                                                                                                                                                    r_return
                                                                                                                                                )
                                                                                                                                            )
                                                                                                                                        ),
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                        ...,
                                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0=cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                        r_return=r_return,
                                                                                                                                    )

                                                                                                                                r = utils._apply_where_with_out(
                                                                                                                                    xp,
                                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                                                                                                    lambda z: (
                                                                                                                                        (
                                                                                                                                            xp.full(
                                                                                                                                                (),
                                                                                                                                                2.302585092994046,
                                                                                                                                                dtype=xp.float64,
                                                                                                                                                device=device,
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                        + (
                                                                                                                                            (
                                                                                                                                                z
                                                                                                                                            )
                                                                                                                                            * (
                                                                                                                                                (
                                                                                                                                                    xp.full(
                                                                                                                                                        (),
                                                                                                                                                        2.6509490552896504,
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
                                                                                                                                                            2.034678592293455,
                                                                                                                                                            dtype=xp.float64,
                                                                                                                                                            device=device,
                                                                                                                                                        )
                                                                                                                                                    )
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
                                                                                                                    cond_0_1_2_3_4_5_6_7_8,
                                                                                                                    lambda cond_0_1_2_3_4_5_6_7_0: (
                                                                                                                        ~(
                                                                                                                            cond_0_1_2_3_4_5_6_7_0
                                                                                                                        )
                                                                                                                    ),
                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                    ...,
                                                                                                                    cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                                                                                                )
                                                                                                                if xp.any(
                                                                                                                    cond_0_1_2_3_4_5_6_7_8_9_0_1
                                                                                                                ):
                                                                                                                    cp: utils.ShapedArray[
                                                                                                                        tuple[
                                                                                                                            typing.Literal[
                                                                                                                                4
                                                                                                                            ]
                                                                                                                        ],
                                                                                                                        Device,
                                                                                                                        utils.float64,
                                                                                                                    ]
                                                                                                                    cp = xp.stack(
                                                                                                                        [
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                2.3025850929940455,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                2.650949055239199,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                2.034678615732987,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                            xp.full(
                                                                                                                                (),
                                                                                                                                1.1712551489193503,
                                                                                                                                dtype=xp.float64,
                                                                                                                                device=device,
                                                                                                                            ),
                                                                                                                        ],
                                                                                                                        axis=0,
                                                                                                                    )
                                                                                                                    r = utils._apply_where_with_out(
                                                                                                                        xp,
                                                                                                                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                                                                                        lambda cp, z, z2: (
                                                                                                                            (
                                                                                                                                (
                                                                                                                                    utils._index_flat(
                                                                                                                                        xp,
                                                                                                                                        cp,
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
                                                                                                                                            cp,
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
                                                                                                                                            cp,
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
                                                                                                                                                cp,
                                                                                                                                                3,
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                )
                                                                                                                            )
                                                                                                                        ),
                                                                                                                        r,
                                                                                                                        ...,
                                                                                                                        cp=cp,
                                                                                                                        z=z,
                                                                                                                        z2=z2,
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
                                                                                                        cp_0: utils.ShapedArray[
                                                                                                            tuple[
                                                                                                                typing.Literal[
                                                                                                                    5
                                                                                                                ]
                                                                                                            ],
                                                                                                            Device,
                                                                                                            utils.float64,
                                                                                                        ]
                                                                                                        cp_0 = xp.stack(
                                                                                                            [
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    2.302585092994046,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    2.650949055238795,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    2.034678592293874,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    1.1712557955234444,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                                xp.full(
                                                                                                                    (),
                                                                                                                    0.5393829294086526,
                                                                                                                    dtype=xp.float64,
                                                                                                                    device=device,
                                                                                                                ),
                                                                                                            ],
                                                                                                            axis=0,
                                                                                                        )
                                                                                                        r = utils._apply_where_with_out(
                                                                                                            xp,
                                                                                                            cond_0_1_2_3_4_5_6_7_8_0_1,
                                                                                                            lambda cp_0, z, z2: (
                                                                                                                (
                                                                                                                    (
                                                                                                                        utils._index_flat(
                                                                                                                            xp,
                                                                                                                            cp_0,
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
                                                                                                                                cp_0,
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
                                                                                                                                cp_0,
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
                                                                                                                                        cp_0,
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
                                                                                                                                            cp_0,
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
                                                                                                            cp_0=cp_0,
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
                                                                                            cp_0_1: utils.ShapedArray[
                                                                                                tuple[
                                                                                                    typing.Literal[
                                                                                                        6
                                                                                                    ]
                                                                                                ],
                                                                                                Device,
                                                                                                utils.float64,
                                                                                            ]
                                                                                            cp_0_1 = xp.stack(
                                                                                                [
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        2.302585092994046,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        2.6509490552391983,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        2.0346785922348913,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        1.171255148951638,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.5393869237082198,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        0.20699584816918598,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    ),
                                                                                                ],
                                                                                                axis=0,
                                                                                            )
                                                                                            r = utils._apply_where_with_out(
                                                                                                xp,
                                                                                                cond_0_1_2_3_4_5_6_7_0_1,
                                                                                                lambda cp_0_1, z, z2: (
                                                                                                    (
                                                                                                        (
                                                                                                            utils._index_flat(
                                                                                                                xp,
                                                                                                                cp_0_1,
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
                                                                                                                    cp_0_1,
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
                                                                                                                        cp_0_1,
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
                                                                                                                            cp_0_1,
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
                                                                                                                            cp_0_1,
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
                                                                                                                                cp_0_1,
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
                                                                                                cp_0_1=cp_0_1,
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
                                                                                cp_0_1_2: utils.ShapedArray[
                                                                                    tuple[
                                                                                        typing.Literal[
                                                                                            7
                                                                                        ]
                                                                                    ],
                                                                                    Device,
                                                                                    utils.float64,
                                                                                ]
                                                                                cp_0_1_2 = xp.stack(
                                                                                    [
                                                                                        xp.full(
                                                                                            (),
                                                                                            2.302585092994046,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            2.650949055239251,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            2.0346785922933694,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            1.1712551474718793,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.5393829299326581,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.20700578860031116,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.06808936498242465,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        ),
                                                                                    ],
                                                                                    axis=0,
                                                                                )
                                                                                r = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_6_0_1,
                                                                                    lambda cp_0_1_2, z, z2: (
                                                                                        (
                                                                                            (
                                                                                                utils._index_flat(
                                                                                                    xp,
                                                                                                    cp_0_1_2,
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
                                                                                                        cp_0_1_2,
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
                                                                                                            cp_0_1_2,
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
                                                                                                                cp_0_1_2,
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
                                                                                                                cp_0_1_2,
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
                                                                                                                        cp_0_1_2,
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
                                                                                                                            cp_0_1_2,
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
                                                                                    cp_0_1_2=cp_0_1_2,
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
                                                                    cp_0_1_2_3: utils.ShapedArray[
                                                                        tuple[
                                                                            typing.Literal[
                                                                                8
                                                                            ]
                                                                        ],
                                                                        Device,
                                                                        utils.float64,
                                                                    ]
                                                                    cp_0_1_2_3 = xp.stack(
                                                                        [
                                                                            xp.full(
                                                                                (),
                                                                                2.3025850929940455,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                2.6509490552391997,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                2.0346785922965154,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                1.1712551489080671,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.5393829178836791,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.20699585338612078,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.0681028377687012,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.01959769448346071,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                        ],
                                                                        axis=0,
                                                                    )
                                                                    r = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1,
                                                                        lambda cp_0_1_2_3, z, z2: (
                                                                            (
                                                                                (
                                                                                    (
                                                                                        utils._index_flat(
                                                                                            xp,
                                                                                            cp_0_1_2_3,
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
                                                                                                cp_0_1_2_3,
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
                                                                                                cp_0_1_2_3,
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
                                                                                                    cp_0_1_2_3,
                                                                                                    3,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                            + (
                                                                                (
                                                                                    (z2)
                                                                                    * (
                                                                                        z2
                                                                                    )
                                                                                )
                                                                                * (
                                                                                    (
                                                                                        (
                                                                                            utils._index_flat(
                                                                                                xp,
                                                                                                cp_0_1_2_3,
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
                                                                                                    cp_0_1_2_3,
                                                                                                    5,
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
                                                                                                    cp_0_1_2_3,
                                                                                                    6,
                                                                                                )
                                                                                            )
                                                                                            + (
                                                                                                (
                                                                                                    z
                                                                                                )
                                                                                                * (
                                                                                                    utils._index_flat(
                                                                                                        xp,
                                                                                                        cp_0_1_2_3,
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
                                                                        cp_0_1_2_3=cp_0_1_2_3,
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
                                                        cp_0_1_2_3_4: utils.ShapedArray[
                                                            tuple[typing.Literal[9]],
                                                            Device,
                                                            utils.float64,
                                                        ]
                                                        cp_0_1_2_3_4 = xp.stack(
                                                            [
                                                                xp.full(
                                                                    (),
                                                                    2.3025850929940455,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    2.650949055239182,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    2.0346785922935298,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    1.1712551489623777,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.5393829291431032,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.20699580881200672,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.06808937899251749,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.019609449708105794,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                xp.full(
                                                                    (),
                                                                    0.005013928912273835,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                            ],
                                                            axis=0,
                                                        )
                                                        r = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1,
                                                            lambda cp_0_1_2_3_4, z, z2: (
                                                                (
                                                                    (
                                                                        (
                                                                            utils._index_flat(
                                                                                xp,
                                                                                cp_0_1_2_3_4,
                                                                                0,
                                                                            )
                                                                        )
                                                                        + (
                                                                            (z)
                                                                            * (
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    cp_0_1_2_3_4,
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
                                                                                    cp_0_1_2_3_4,
                                                                                    2,
                                                                                )
                                                                            )
                                                                            + (
                                                                                (z)
                                                                                * (
                                                                                    utils._index_flat(
                                                                                        xp,
                                                                                        cp_0_1_2_3_4,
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
                                                                                    cp_0_1_2_3_4,
                                                                                    4,
                                                                                )
                                                                            )
                                                                            + (
                                                                                (z)
                                                                                * (
                                                                                    utils._index_flat(
                                                                                        xp,
                                                                                        cp_0_1_2_3_4,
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
                                                                                        cp_0_1_2_3_4,
                                                                                        6,
                                                                                    )
                                                                                )
                                                                                + (
                                                                                    (z)
                                                                                    * (
                                                                                        (
                                                                                            utils._index_flat(
                                                                                                xp,
                                                                                                cp_0_1_2_3_4,
                                                                                                7,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                z
                                                                                            )
                                                                                            * (
                                                                                                utils._index_flat(
                                                                                                    xp,
                                                                                                    cp_0_1_2_3_4,
                                                                                                    8,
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
                                                            cp_0_1_2_3_4=cp_0_1_2_3_4,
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
                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1_2: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda ux: utils._cast_bool(
                                                        xp,
                                                        (
                                                            (ux)
                                                            << (
                                                                xp.full(
                                                                    (),
                                                                    11,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                        == (
                                                            xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.uint32,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_3_4_0_1_2,
                                                    ...,
                                                    ux=ux,
                                                )
                                                if xp.any(cond_0_1_2_3_4_0_1_2):
                                                    k: utils.ShapedArray[
                                                        Shape, Device, utils.uint32
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                    k = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2,
                                                        lambda ux: (
                                                            (
                                                                (ux)
                                                                >> (
                                                                    xp.full(
                                                                        (),
                                                                        21,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            - (
                                                                xp.full(
                                                                    (),
                                                                    508,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        k,
                                                        ...,
                                                        ux=ux,
                                                    )
                                                    if True:  # scope
                                                        cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2,
                                                            lambda k: utils._cast_bool(
                                                                xp,
                                                                (k)
                                                                <= (
                                                                    xp.full(
                                                                        (),
                                                                        11,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            cond_0_1_2_3_4_5_0_1_2,
                                                            ...,
                                                            k=k,
                                                        )
                                                        if xp.any(
                                                            cond_0_1_2_3_4_5_0_1_2
                                                        ):
                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    0,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    9,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2_3: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    4,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2_3,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    99,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    6,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    999,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    8,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    9999,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    9,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    99999,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    10,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    999999,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda k: (
                                                                        utils._cast_bool(
                                                                            xp,
                                                                            (k)
                                                                            == (
                                                                                xp.full(
                                                                                    (),
                                                                                    11,
                                                                                    dtype=xp.uint32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8,
                                                                    ...,
                                                                    k=k,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8
                                                                ):
                                                                    if True:  # scope
                                                                        out = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    9999999,
                                                                                    dtype=xp.float32,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            out,
                                                                            ...,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_return = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8,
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
                                                                                return (
                                                                                    out
                                                                                )

                                                                            cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_6_0_1_2_3_4_5_6_7_8,
                                                                                ...,
                                                                            )

                                                                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_5_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                        cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2,
                                                            lambda cond_0_1_2_3_4_0_1_2, r_return: (
                                                                (cond_0_1_2_3_4_0_1_2)
                                                                & (~(r_return))
                                                            ),
                                                            cond_0_1_2_3_4_0_1_2,
                                                            ...,
                                                            cond_0_1_2_3_4_0_1_2=cond_0_1_2_3_4_0_1_2,
                                                            r_return=r_return,
                                                        )

                                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_1_2_3_0_1, r_return: (
                                                        (cond_0_1_2_3_0_1)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                    cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                    r_return=r_return,
                                                )

                                            a: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            a = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda iln10h, z: (iln10h) * (z),
                                                a,
                                                ...,
                                                iln10h=iln10h,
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
                                                lambda a, ia, iln10l, z: (
                                                    ((a) - (ia)) + ((iln10l) * (z))
                                                ),
                                                h,
                                                ...,
                                                a=a,
                                                ia=ia,
                                                iln10l=iln10l,
                                                z=z,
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
                                            c0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            c0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda c, h: (
                                                    (utils._index_flat(xp, c, 0))
                                                    + (
                                                        (h)
                                                        * (utils._index_flat(xp, c, 1))
                                                    )
                                                ),
                                                c0,
                                                ...,
                                                c=c,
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
                                                lambda c, h: (
                                                    (utils._index_flat(xp, c, 2))
                                                    + (
                                                        (h)
                                                        * (utils._index_flat(xp, c, 3))
                                                    )
                                                ),
                                                c2,
                                                ...,
                                                c=c,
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
                                                lambda c, h: (
                                                    (utils._index_flat(xp, c, 4))
                                                    + (
                                                        (h)
                                                        * (utils._index_flat(xp, c, 5))
                                                    )
                                                ),
                                                c4,
                                                ...,
                                                c=c,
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
