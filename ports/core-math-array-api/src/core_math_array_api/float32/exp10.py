# Correctly-rounded 10^x function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/exp10/exp10f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1_2_3: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[2]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), float("inf"), dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
lut_0_1_2: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[10]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 10, dtype=xp.float32, device=device),
            xp.full((), 100, dtype=xp.float32, device=device),
            xp.full((), 1000, dtype=xp.float32, device=device),
            xp.full((), 10000, dtype=xp.float32, device=device),
            xp.full((), 100000, dtype=xp.float32, device=device),
            xp.full((), 1000000, dtype=xp.float32, device=device),
            xp.full((), 10000000, dtype=xp.float32, device=device),
            xp.full((), 100000000, dtype=xp.float32, device=device),
            xp.full((), 1000000000, dtype=xp.float32, device=device),
            xp.full((), 10000000000, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 4607182418800017408, dtype=xp.uint64, device=device),
            xp.full((), 4607281034790536564, dtype=xp.uint64, device=device),
            xp.full((), 4607381810190059791, dtype=xp.uint64, device=device),
            xp.full((), 4607484792283487057, dtype=xp.uint64, device=device),
            xp.full((), 4607590029391122811, dtype=xp.uint64, device=device),
            xp.full((), 4607697570891348394, dtype=xp.uint64, device=device),
            xp.full((), 4607807467243790904, dtype=xp.uint64, device=device),
            xp.full((), 4607919770012999393, dtype=xp.uint64, device=device),
            xp.full((), 4608034531892639509, dtype=xp.uint64, device=device),
            xp.full((), 4608151806730217931, dtype=xp.uint64, device=device),
            xp.full((), 4608271649552348194, dtype=xp.uint64, device=device),
            xp.full((), 4608394116590569773, dtype=xp.uint64, device=device),
            xp.full((), 4608519265307732519, dtype=xp.uint64, device=device),
            xp.full((), 4608647154424958850, dtype=xp.uint64, device=device),
            xp.full((), 4608777843949196329, dtype=xp.uint64, device=device),
            xp.full((), 4608911395201373573, dtype=xp.uint64, device=device),
            xp.full((), 4609047870845172685, dtype=xp.uint64, device=device),
            xp.full((), 4609187334916431732, dtype=xp.uint64, device=device),
            xp.full((), 4609329852853191047, dtype=xp.uint64, device=device),
            xp.full((), 4609475491526397459, dtype=xp.uint64, device=device),
            xp.full((), 4609624319271280859, dtype=xp.uint64, device=device),
            xp.full((), 4609776405919417829, dtype=xp.uint64, device=device),
            xp.full((), 4609931822831497360, dtype=xp.uint64, device=device),
            xp.full((), 4610090642930804061, dtype=xp.uint64, device=device),
            xp.full((), 4610252940737434541, dtype=xp.uint64, device=device),
            xp.full((), 4610418792403263047, dtype=xp.uint64, device=device),
            xp.full((), 4610588275747672732, dtype=xp.uint64, device=device),
            xp.full((), 4610761470294069353, dtype=xp.uint64, device=device),
            xp.full((), 4610938457307194503, dtype=xp.uint64, device=device),
            xp.full((), 4611119319831255903, dtype=xp.uint64, device=device),
            xp.full((), 4611304142728892634, dtype=xp.uint64, device=device),
            xp.full((), 4611493012720993600, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
)


def exp10[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded 10^x function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp10_impl(xp, device, x)
    return out


def exp10_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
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
    ux = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full((), 1, dtype=xp.uint32, device=device)
    )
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
                lambda ux: (
                    (
                        utils._cast_bool(
                            xp,
                            (ux)
                            > (xp.full((), 2218017076, dtype=xp.uint32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ux)
                            < (xp.full((), 1924002246, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            < (xp.full((), 1924002246, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda z: xp.astype(
                                    (xp.full((), 1, dtype=xp.float64, device=device))
                                    + (
                                        (z)
                                        * (
                                            (
                                                xp.full(
                                                    (),
                                                    2.302585092994046,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    (
                                                        xp.full(
                                                            (),
                                                            2.650949055239199,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                (),
                                                                2.034678592293476,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    ),
                                    xp.float32,
                                ),
                                out,
                                ...,
                                z=z,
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
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            >= (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda ux: utils._cast_bool(
                                    xp,
                                    (ux)
                                    > (
                                        xp.full(
                                            (),
                                            4278190080,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2,
                                ...,
                                ux=ux,
                            )
                            if xp.any(cond_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda x: (x) + (x),
                                        out,
                                        ...,
                                        x=x,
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
                                lambda cond_0_1_0, r_return: (
                                    (cond_0_1_0) & (~(r_return))
                                ),
                                cond_0_1_0,
                                ...,
                                cond_0_1_0=cond_0_1_0,
                                r_return=r_return,
                            )

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda t: (
                                    utils.Constant.eval(xp, device, lut_0_1_2_3)
                                )[
                                    xp.astype(
                                        (utils._view_float32_as_uint32(xp, t))
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ],
                                out,
                                ...,
                                t=t,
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
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda t: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, t))
                            > (xp.full((), 3258149364, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1_0_1):
                        y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        y = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda z: (
                                (
                                    xp.full(
                                        (),
                                        0.000000000000000000000000000000000000000000001401298464324817,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (
                                        (z)
                                        + (
                                            xp.full(
                                                (),
                                                44.8534693539332,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                    * (
                                        xp.full(
                                            (),
                                            0.0000000000000000000000000000000000000000000023275063689815626,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            ),
                            y,
                            ...,
                            z=z,
                        )
                        y = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda y: utils._fmax(
                                xp,
                                y,
                                xp.full(
                                    (),
                                    0.0000000000000000000000000000000000000000000003503246160812043,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            ),
                            y,
                            ...,
                            y=y,
                        )
                        r: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                            (), dtype=xp.float32, device=device
                        )
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda y: xp.astype(y, xp.float32),
                            r,
                            ...,
                            y=y,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1, lambda r: r, out, ..., r=r
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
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
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda t: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, t))
                            < (xp.full((), 2147483648, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full(
                                    (), float("inf"), dtype=xp.float32, device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (),
                                        float("inf"),
                                        dtype=xp.float32,
                                        device=device,
                                    )

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2,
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
                lambda t: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, t))
                        << (xp.full((), 12, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                t=t,
            )
            if xp.any(cond_0_0):
                k: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                k = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda t: (
                        (
                            (utils._view_float32_as_uint32(xp, t))
                            >> (xp.full((), 20, dtype=xp.uint32, device=device))
                        )
                        - (xp.full((), 1016, dtype=xp.uint32, device=device))
                    ),
                    k,
                    ...,
                    t=t,
                )
                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda k: utils._cast_bool(
                            xp, (k) <= (xp.full((), 26, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        k=k,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        bt: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                            (), dtype=xp.uint32, device=device
                        )
                        bt = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda k: (
                                (xp.full((), 1, dtype=xp.uint32, device=device)) << (k)
                            ),
                            bt,
                            ...,
                            k=k,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda bt: utils._cast_bool(
                                    xp,
                                    (
                                        (bt)
                                        & (
                                            xp.full(
                                                (),
                                                123015425,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2_0,
                                ...,
                                bt=bt,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda bt: (
                                            utils.Constant.eval(xp, device, lut_0_1_2)
                                        )[
                                            xp.astype(
                                                xp.astype(
                                                    utils._bitwise_count(
                                                        xp,
                                                        (
                                                            xp.full(
                                                                (),
                                                                123015425,
                                                                dtype=xp.uint32,
                                                                device=device,
                                                            )
                                                        )
                                                        & (
                                                            (bt)
                                                            - (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                    ),
                                                    xp.int32,
                                                ),
                                                xp.uint64,
                                            )
                                        ],
                                        out,
                                        ...,
                                        bt=bt,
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

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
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

        a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (
                (xp.full((), 106.30169903639559, dtype=xp.float64, device=device)) * (z)
            ),
            a,
            ...,
            z=z,
        )
        ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ia = utils._apply_where_with_out(xp, cond, lambda a: xp.round(a), ia, ..., a=a)
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond, lambda a, ia: (a) - (ia), h, ..., a=a, ia=ia
        )
        ja: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ja = utils._apply_where_with_out(
            xp, cond, lambda ia: xp.astype(ia, xp.int64), ja, ..., ia=ia
        )
        sv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sv = utils._apply_where_with_out(
            xp,
            cond,
            lambda ja: utils._view_uint64_as_float64(
                xp,
                (
                    (utils.Constant.eval(xp, device, lut_0_1))[
                        xp.astype(
                            (ja) & (xp.full((), 31, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    ]
                )
                + (
                    (
                        xp.astype(
                            (ja) >> (xp.full((), 5, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            ja=ja,
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(xp, cond, lambda h: (h) * (h), h2, ..., h=h)
        r_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r_0_1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda h, h2, sv: (
                (
                    (
                        (xp.full((), 1, dtype=xp.float64, device=device))
                        + (
                            (h)
                            * (
                                xp.full(
                                    (),
                                    0.021660849391257477,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                    + (
                        (h2)
                        * (
                            (
                                xp.full(
                                    (),
                                    0.0002345984913513542,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h)
                                * (
                                    xp.full(
                                        (),
                                        0.0000016938658699950235,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                )
                * (sv)
            ),
            r_0_1,
            ...,
            h=h,
            h2=h2,
            sv=sv,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp, cond, lambda r_0_1: xp.astype(r_0_1, xp.float32), ub, ..., r_0_1=r_0_1
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond,
            lambda r_0_1: xp.astype(
                (r_0_1)
                - (
                    (r_0_1)
                    * (xp.full((), 0.000000000145, dtype=xp.float64, device=device))
                ),
                xp.float32,
            ),
            lb,
            ...,
            r_0_1=r_0_1,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                cond_0_0_1,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0_1):
                h = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda z, ia: (
                        (
                            (
                                (
                                    xp.full(
                                        (),
                                        3.3219280913472176,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (z)
                            )
                            - (
                                (ia)
                                * (
                                    xp.full(
                                        (), 0.03125, dtype=xp.float64, device=device
                                    )
                                )
                            )
                        )
                        + (
                            (
                                xp.full(
                                    (),
                                    0.0000000035401447880558664,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        )
                    ),
                    h,
                    ...,
                    z=z,
                    ia=ia,
                )
                s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                s = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda sv: sv, s, ..., sv=sv
                )
                h2 = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda h: (h) * (h), h2, ..., h=h
                )
                w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                w = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda s, h: (s) * (h), w, ..., s=s, h=h
                )
                r_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda s, w, h, h2: (
                        (s)
                        + (
                            (w)
                            * (
                                (
                                    (
                                        xp.full(
                                            (),
                                            0.6931471805599453,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (h)
                                        * (
                                            xp.full(
                                                (),
                                                0.24022650695910072,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (h2)
                                    * (
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    0.05550410866402609,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (h)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.009618129107500536,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (h2)
                                            * (
                                                (
                                                    xp.full(
                                                        (),
                                                        0.001333362331326638,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (h)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            0.00015403602972146417,
                                                            dtype=xp.float64,
                                                            device=device,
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
                    r_0_1,
                    ...,
                    s=s,
                    w=w,
                    h=h,
                    h2=h2,
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda r_0_1: xp.astype(r_0_1, xp.float32),
                    ub,
                    ...,
                    r_0_1=r_0_1,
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
            out = utils._apply_where_with_out(xp, cond, lambda ub: ub, out, ..., ub=ub)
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
