# Correctly-rounded hyperbolic arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinh/asinhf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

P: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[19], typing.Literal[7]], utils.Device, utils.float32
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1.0000001, dtype=xp.float32, device=device),
                    xp.full((), -0.16666572, dtype=xp.float32, device=device),
                    xp.full((), 0.07489456, dtype=xp.float32, device=device),
                    xp.full((), -0.041408036, dtype=xp.float32, device=device),
                    xp.full((), 0, dtype=xp.float32, device=device),
                    xp.full((), 0, dtype=xp.float32, device=device),
                    xp.full((), 0, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000010981862, dtype=xp.float32, device=device),
                    xp.full((), 0.9997988, dtype=xp.float32, device=device),
                    xp.full((), 0.0014901536, dtype=xp.float32, device=device),
                    xp.full((), -0.17213526, dtype=xp.float32, device=device),
                    xp.full((), 0.008704044, dtype=xp.float32, device=device),
                    xp.full((), 0.07894805, dtype=xp.float32, device=device),
                    xp.full((), -0.036179464, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0011450264, dtype=xp.float32, device=device),
                    xp.full((), 0.9879565, dtype=xp.float32, device=device),
                    xp.full((), 0.053792343, dtype=xp.float32, device=device),
                    xp.full((), -0.29757172, dtype=xp.float32, device=device),
                    xp.full((), 0.18148716, dtype=xp.float32, device=device),
                    xp.full((), -0.050944474, dtype=xp.float32, device=device),
                    xp.full((), 0.0055088997, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.017034091, dtype=xp.float32, device=device),
                    xp.full((), 1.0762161, dtype=xp.float32, device=device),
                    xp.full((), -0.123211, dtype=xp.float32, device=device),
                    xp.full((), -0.11095558, dtype=xp.float32, device=device),
                    xp.full((), 0.07353019, dtype=xp.float32, device=device),
                    xp.full((), -0.019101655, dtype=xp.float32, device=device),
                    xp.full((), 0.0019296271, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.07262002, dtype=xp.float32, device=device),
                    xp.full((), 1.2651182, dtype=xp.float32, device=device),
                    xp.full((), -0.3920521, dtype=xp.float32, device=device),
                    xp.full((), 0.09427462, dtype=xp.float32, device=device),
                    xp.full((), -0.015102643, dtype=xp.float32, device=device),
                    xp.full((), 0.0014205765, dtype=xp.float32, device=device),
                    xp.full((), -0.00005914942, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17535912, dtype=xp.float32, device=device),
                    xp.full((), 0.9193336, dtype=xp.float32, device=device),
                    xp.full((), -0.18639794, dtype=xp.float32, device=device),
                    xp.full((), 0.027407823, dtype=xp.float32, device=device),
                    xp.full((), -0.0025648104, dtype=xp.float32, device=device),
                    xp.full((), 0.0001364624, dtype=xp.float32, device=device),
                    xp.full((), -0.0000031396107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7177639, dtype=xp.float32, device=device),
                    xp.full((), 0.51170397, dtype=xp.float32, device=device),
                    xp.full((), -0.05500074, dtype=xp.float32, device=device),
                    xp.full((), 0.00419335, dtype=xp.float32, device=device),
                    xp.full((), -0.00020108094, dtype=xp.float32, device=device),
                    xp.full((), 0.0000054440316, dtype=xp.float32, device=device),
                    xp.full((), -0.00000006345104, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3704032, dtype=xp.float32, device=device),
                    xp.full((), 0.26292038, dtype=xp.float32, device=device),
                    xp.full((), -0.014323559, dtype=xp.float32, device=device),
                    xp.full((), 0.00055039057, dtype=xp.float32, device=device),
                    xp.full((), -0.0000132637115, dtype=xp.float32, device=device),
                    xp.full((), 0.00000018017057, dtype=xp.float32, device=device),
                    xp.full((), -0.0000000010525036, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.0531888, dtype=xp.float32, device=device),
                    xp.full((), 0.13236953, dtype=xp.float32, device=device),
                    xp.full((), -0.0036179551, dtype=xp.float32, device=device),
                    xp.full((), 0.00006965045, dtype=xp.float32, device=device),
                    xp.full((), -0.0000008403428, dtype=xp.float32, device=device),
                    xp.full((), 0.000000005712732, dtype=xp.float32, device=device),
                    xp.full((), -0.000000000016697376, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.7439477, dtype=xp.float32, device=device),
                    xp.full((), 0.06628462, dtype=xp.float32, device=device),
                    xp.full((), -0.000906422, dtype=xp.float32, device=device),
                    xp.full((), 0.000008727325, dtype=xp.float32, device=device),
                    xp.full((), -0.000000052653643, dtype=xp.float32, device=device),
                    xp.full((), 0.00000000017897342, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.0000000000002615418, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.4365864, dtype=xp.float32, device=device),
                    xp.full((), 0.0331519, dtype=xp.float32, device=device),
                    xp.full((), -0.00022668699, dtype=xp.float32, device=device),
                    xp.full((), 0.0000010912913, dtype=xp.float32, device=device),
                    xp.full((), -0.000000003291804, dtype=xp.float32, device=device),
                    xp.full((), 0.0000000000055941124, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.0000000000000040871076, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.129704, dtype=xp.float32, device=device),
                    xp.full((), 0.016575381, dtype=xp.float32, device=device),
                    xp.full((), -0.0000566645, dtype=xp.float32, device=device),
                    xp.full((), 0.00000013637874, dtype=xp.float32, device=device),
                    xp.full((), -0.00000000020566326, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.00000000000017473021, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (), -0.00000000000000006382203, dtype=xp.float32, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.8232303, dtype=xp.float32, device=device),
                    xp.full((), 0.008284445, dtype=xp.float32, device=device),
                    xp.full((), -0.000014154681, dtype=xp.float32, device=device),
                    xp.full((), 0.000000017026093, dtype=xp.float32, device=device),
                    xp.full((), -0.000000000012832123, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.000000000000005448522, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000009945841,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.5163226, dtype=xp.float32, device=device),
                    xp.full((), 0.004142454, dtype=xp.float32, device=device),
                    xp.full((), -0.0000035390876, dtype=xp.float32, device=device),
                    xp.full((), 0.0000000021286626, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.00000000000080222244, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (), 0.0000000000000001703271, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000015547465,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.209631, dtype=xp.float32, device=device),
                    xp.full((), 0.0020708793, dtype=xp.float32, device=device),
                    xp.full((), -0.0000008844687, dtype=xp.float32, device=device),
                    xp.full((), 0.00000000026594393, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.00000000000005010346, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (), 0.000000000000000005317948, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000002426656,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.902925, dtype=xp.float32, device=device),
                    xp.full((), 0.0010352896, dtype=xp.float32, device=device),
                    xp.full((), -0.000000221053, dtype=xp.float32, device=device),
                    xp.full((), 0.000000000033228482, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.0000000000000031296476, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000016606585,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000037883637,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.596106, dtype=xp.float32, device=device),
                    xp.full((), 0.0005176267, dtype=xp.float32, device=device),
                    xp.full((), -0.000000055259274, dtype=xp.float32, device=device),
                    xp.full((), 0.000000000004153101, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.00000000000000019557353, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000005188564,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000005917938,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.289345, dtype=xp.float32, device=device),
                    xp.full((), 0.00025879, dtype=xp.float32, device=device),
                    xp.full((), -0.000000013812368, dtype=xp.float32, device=device),
                    xp.full((), 0.000000000000519002, dtype=xp.float32, device=device),
                    xp.full(
                        (), -0.00000000000000001221917, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000001620748,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000009242236,
                        dtype=xp.float32,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.982482, dtype=xp.float32, device=device),
                    xp.full((), 0.00012939623, dtype=xp.float32, device=device),
                    xp.full((), -0.0000000034531535, dtype=xp.float32, device=device),
                    xp.full(
                        (), 0.000000000000064876876, dtype=xp.float32, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000076372226,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000050650262,
                        dtype=xp.float32,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000014441602,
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


def asinh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded hyperbolic arc-sine for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = asinh_impl(xp, device, x)
    return out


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
                        xp, cond_0, lambda x: x, out, ..., x=x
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

        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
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
        t = utils._apply_where_with_out(xp, cond, lambda v: v, t, ..., v=v)
        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(xp, cond, lambda t: (t) * (t), tt, ..., t=t)
        y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        p: utils.ShapedArray[tuple[int], Device, utils.float32]
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i: utils._cast_bool(
                    xp, (i) <= (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                i=i,
            )
            if True:  # scope
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_0,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda au: utils._cast_bool(
                                xp,
                                (au)
                                <= (
                                    xp.full(
                                        (), 1027121152, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            au=au,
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
                                            - (
                                                xp.full(
                                                    (),
                                                    0.000000014901161,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                            (v)
                                            + (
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    p = utils._index_flat(xp, utils.Constant.eval(xp, device, P), 0)
                    c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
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
                    c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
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
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_0_1,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0_1):
                    s: utils.ShapedArray[
                        tuple[typing.Literal[2]], Device, utils.float32
                    ]
                    s = xp.stack(
                        [
                            xp.full((), 1, dtype=xp.float32, device=device),
                            xp.full((), -1, dtype=xp.float32, device=device),
                        ],
                        axis=0,
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda t, s, u: (
                            (t)
                            * (
                                utils._index_flat(
                                    xp,
                                    s,
                                    xp.astype(
                                        (u)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                        ),
                        t,
                        ...,
                        t=t,
                        s=s,
                        u=u,
                    )
                    p = utils._index_flat(
                        xp, utils.Constant.eval(xp, device, P), xp.astype(i, xp.uint64)
                    )
                    c4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    c4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda p, t: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 5),
                            t,
                            utils._index_flat(xp, p, 4),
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
                        cond_0_1_0_1,
                        lambda p, t: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 3),
                            t,
                            utils._index_flat(xp, p, 2),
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
                        cond_0_1_0_1,
                        lambda p, t: utils.mul_add_float32(
                            xp,
                            utils._index_flat(xp, p, 1),
                            t,
                            utils._index_flat(xp, p, 0),
                        ),
                        c0,
                        ...,
                        p=p,
                        t=t,
                    )
                    c4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda p, tt, c4: utils.mul_add_float32(
                            xp, utils._index_flat(xp, p, 6), tt, c4
                        ),
                        c4,
                        ...,
                        p=p,
                        tt=tt,
                        c4=c4,
                    )
                    c0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda c2, tt, c0: utils.mul_add_float32(xp, c2, tt, c0),
                        c0,
                        ...,
                        c2=c2,
                        tt=tt,
                        c0=c0,
                    )
                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda c4, tt, c0: utils.mul_add_float32(
                            xp, c4, (tt) * (tt), c0
                        ),
                        y,
                        ...,
                        c4=c4,
                        tt=tt,
                        c0=c0,
                    )
                    if True:  # scope
                        expr: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        expr = utils._apply_where_with_out(
                            xp, cond_0_1_0_1, lambda i: i, expr, ..., i=i
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda expr: utils._cast_bool(
                                    xp,
                                    (expr)
                                    == (xp.full((), 7, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_2_0,
                                ...,
                                expr=expr,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    cond_0_1_2_3_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda au: utils._cast_bool(
                                            xp,
                                            (au)
                                            == (
                                                xp.full(
                                                    (),
                                                    1100177408,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0,
                                        ...,
                                        au=au,
                                    )
                                    if xp.any(cond_0_1_2_3_0):
                                        y = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda: xp.full(
                                                (),
                                                3.6074216,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            y,
                                            ...,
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

                            cond_0_1_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_1_0_1, r_return: (
                                    (cond_0_1_0_1) & (~(r_return))
                                ),
                                cond_0_1_0_1,
                                ...,
                                cond_0_1_0_1=cond_0_1_0_1,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda expr: utils._cast_bool(
                                    xp,
                                    (expr)
                                    == (xp.full((), 10, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                expr=expr,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    cond_0_1_2_3_0_1: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda au: utils._cast_bool(
                                            xp,
                                            (au)
                                            == (
                                                xp.full(
                                                    (),
                                                    1131200512,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1,
                                        ...,
                                        au=au,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1):
                                        y = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda: xp.full(
                                                (),
                                                6.1601567,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            y,
                                            ...,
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

                            cond_0_1_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_1_0_1, r_return: (
                                    (cond_0_1_0_1) & (~(r_return))
                                ),
                                cond_0_1_0_1,
                                ...,
                                cond_0_1_0_1=cond_0_1_0_1,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda expr: utils._cast_bool(
                                    xp,
                                    (expr)
                                    == (xp.full((), 11, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_2_0_1_2,
                                ...,
                                expr=expr,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda au: utils._cast_bool(
                                            xp,
                                            (au)
                                            == (
                                                xp.full(
                                                    (),
                                                    1139867648,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1_2,
                                        ...,
                                        au=au,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2):
                                        y = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2,
                                            lambda: xp.full(
                                                (),
                                                6.8710923,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            y,
                                            ...,
                                        )

                                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda cond_0_1_2_0_1_2, r_return: (
                                            (cond_0_1_2_0_1_2) & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2,
                                        ...,
                                        cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
                                        r_return=r_return,
                                    )

                            cond_0_1_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_1_0_1, r_return: (
                                    (cond_0_1_0_1) & (~(r_return))
                                ),
                                cond_0_1_0_1,
                                ...,
                                cond_0_1_0_1=cond_0_1_0_1,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda expr: utils._cast_bool(
                                    xp,
                                    (expr)
                                    == (xp.full((), 12, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3,
                                ...,
                                expr=expr,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3):
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda au: utils._cast_bool(
                                            xp,
                                            (au)
                                            == (
                                                xp.full(
                                                    (),
                                                    1146650624,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1_2_3,
                                        ...,
                                        au=au,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2_3):
                                        y = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda: xp.full(
                                                (),
                                                7.457032,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            y,
                                            ...,
                                        )

                                    cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda cond_0_1_2_0_1_2_3, r_return: (
                                            (cond_0_1_2_0_1_2_3) & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2_3,
                                        ...,
                                        cond_0_1_2_0_1_2_3=cond_0_1_2_0_1_2_3,
                                        r_return=r_return,
                                    )

                            cond_0_1_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_1_0_1, r_return: (
                                    (cond_0_1_0_1) & (~(r_return))
                                ),
                                cond_0_1_0_1,
                                ...,
                                cond_0_1_0_1=cond_0_1_0_1,
                                r_return=r_return,
                            )

                    y = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda y, s, u: (
                            (y)
                            * (
                                utils._index_flat(
                                    xp,
                                    s,
                                    xp.astype(
                                        (u)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                        ),
                        y,
                        ...,
                        y=y,
                        s=s,
                        u=u,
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
