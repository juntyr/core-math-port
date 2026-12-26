# Correctly-rounded 10^x function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/exp10/exp10f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[12]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device, shape=(): xp.stack(
        [
            xp.full(shape, float("inf"), dtype=xp.float32, device=device),
            xp.full(shape, 0.0, dtype=xp.float32, device=device),
            xp.full(shape, 10.0, dtype=xp.float32, device=device),
            xp.full(shape, 100.0, dtype=xp.float32, device=device),
            xp.full(shape, 1000.0, dtype=xp.float32, device=device),
            xp.full(shape, 10000.0, dtype=xp.float32, device=device),
            xp.full(shape, 100000.0, dtype=xp.float32, device=device),
            xp.full(shape, 1000000.0, dtype=xp.float32, device=device),
            xp.full(shape, 10000000.0, dtype=xp.float32, device=device),
            xp.full(shape, 100000000.0, dtype=xp.float32, device=device),
            xp.full(shape, 1000000000.0, dtype=xp.float32, device=device),
            xp.full(shape, 10000000000.0, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
clut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device, shape=(): xp.stack(
        [
            xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device),
            xp.full(shape, 4607281034790536564, dtype=xp.uint64, device=device),
            xp.full(shape, 4607381810190059791, dtype=xp.uint64, device=device),
            xp.full(shape, 4607484792283487057, dtype=xp.uint64, device=device),
            xp.full(shape, 4607590029391122811, dtype=xp.uint64, device=device),
            xp.full(shape, 4607697570891348394, dtype=xp.uint64, device=device),
            xp.full(shape, 4607807467243790904, dtype=xp.uint64, device=device),
            xp.full(shape, 4607919770012999393, dtype=xp.uint64, device=device),
            xp.full(shape, 4608034531892639509, dtype=xp.uint64, device=device),
            xp.full(shape, 4608151806730217931, dtype=xp.uint64, device=device),
            xp.full(shape, 4608271649552348194, dtype=xp.uint64, device=device),
            xp.full(shape, 4608394116590569773, dtype=xp.uint64, device=device),
            xp.full(shape, 4608519265307732519, dtype=xp.uint64, device=device),
            xp.full(shape, 4608647154424958850, dtype=xp.uint64, device=device),
            xp.full(shape, 4608777843949196329, dtype=xp.uint64, device=device),
            xp.full(shape, 4608911395201373573, dtype=xp.uint64, device=device),
            xp.full(shape, 4609047870845172685, dtype=xp.uint64, device=device),
            xp.full(shape, 4609187334916431732, dtype=xp.uint64, device=device),
            xp.full(shape, 4609329852853191047, dtype=xp.uint64, device=device),
            xp.full(shape, 4609475491526397459, dtype=xp.uint64, device=device),
            xp.full(shape, 4609624319271280859, dtype=xp.uint64, device=device),
            xp.full(shape, 4609776405919417829, dtype=xp.uint64, device=device),
            xp.full(shape, 4609931822831497360, dtype=xp.uint64, device=device),
            xp.full(shape, 4610090642930804061, dtype=xp.uint64, device=device),
            xp.full(shape, 4610252940737434541, dtype=xp.uint64, device=device),
            xp.full(shape, 4610418792403263047, dtype=xp.uint64, device=device),
            xp.full(shape, 4610588275747672732, dtype=xp.uint64, device=device),
            xp.full(shape, 4610761470294069353, dtype=xp.uint64, device=device),
            xp.full(shape, 4610938457307194503, dtype=xp.uint64, device=device),
            xp.full(shape, 4611119319831255903, dtype=xp.uint64, device=device),
            xp.full(shape, 4611304142728892634, dtype=xp.uint64, device=device),
            xp.full(shape, 4611493012720993600, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
)


def exp10[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded 10^x function for binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp10_impl(xp, shape, device, x)
    return out


def exp10_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ux: (
                (
                    utils._cast_bool(
                        xp,
                        (ux)
                        > (xp.full(shape, 2218017076, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (ux)
                        < (xp.full(shape, 1924002246, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux: utils._cast_bool(
                    xp,
                    (ux) < (xp.full(shape, 1924002246, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, z: xp.astype(
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (z)
                            * (
                                (
                                    xp.full(
                                        shape,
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
                                                shape,
                                                2.650949055239199,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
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
                    shape=shape,
                    z=z,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux: utils._cast_bool(
                    xp,
                    (ux)
                    >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_1_2_3):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, ux: utils._cast_bool(
                        xp,
                        (ux)
                        > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                if xp.any(cond_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, t: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            (utils._view_float32_as_uint32(xp, t))
                            >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        ),
                    ),
                    out,
                    ...,
                    shape=shape,
                    t=t,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    > (xp.full(shape, 3258149364, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_1_2_3_4_0):
                y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape, z: (
                        (
                            xp.full(
                                shape,
                                1.401298464324817e-45,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (
                                (z)
                                + (
                                    xp.full(
                                        shape,
                                        44.8534693539332,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            * (
                                xp.full(
                                    shape,
                                    2.3275063689815626e-45,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    y,
                    ...,
                    shape=shape,
                    z=z,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape, y: utils._fmax(
                        xp,
                        y,
                        xp.full(
                            shape,
                            3.503246160812043e-46,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ),
                    y,
                    ...,
                    shape=shape,
                    y=y,
                )
                r: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape, y: xp.astype(y, xp.float32),
                    r,
                    ...,
                    shape=shape,
                    y=y,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_0, lambda shape, r: r, out, ..., shape=shape, r=r
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    < (xp.full(shape, 2147483648, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_1_2_3_4_5):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, t: utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, t))
                    << (xp.full(shape, 12, dtype=xp.uint32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
            ),
            cond_0_1_2_0,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2_0):
            k: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            k = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, t: (
                    (
                        (utils._view_float32_as_uint32(xp, t))
                        >> (xp.full(shape, 20, dtype=xp.uint32, device=device))
                    )
                    - (xp.full(shape, 1016, dtype=xp.uint32, device=device))
                ),
                k,
                ...,
                shape=shape,
                t=t,
            )
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, k: utils._cast_bool(
                    xp, (k) <= (xp.full(shape, 26, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_0,
                ...,
                shape=shape,
                k=k,
            )
            if xp.any(cond_0_1_2_3_0):
                bt: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    shape, dtype=xp.uint32, device=device
                )
                bt = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda shape, k: (
                        (xp.full(shape, 1, dtype=xp.uint32, device=device)) << (k)
                    ),
                    bt,
                    ...,
                    shape=shape,
                    k=k,
                )
                cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda shape, bt: utils._cast_bool(
                        xp,
                        (
                            (bt)
                            & (
                                xp.full(
                                    shape, 123015425, dtype=xp.uint32, device=device
                                )
                            )
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_0_1,
                    ...,
                    shape=shape,
                    bt=bt,
                )
                if xp.any(cond_0_1_2_3_4_0_1):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_0_1,
                        lambda shape, bt: utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            + (
                                xp.astype(
                                    xp.astype(
                                        utils._bitwise_count(
                                            xp,
                                            (
                                                xp.full(
                                                    shape,
                                                    123015425,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            )
                                            & (
                                                (bt)
                                                - (
                                                    xp.full(
                                                        shape,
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
                            ),
                        ),
                        out,
                        ...,
                        shape=shape,
                        bt=bt,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z: (
                (xp.full(shape, 106.30169903639559, dtype=xp.float64, device=device))
                * (z)
            ),
            a,
            ...,
            shape=shape,
            z=z,
        )
        ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ia = utils._apply_where_with_out(
            xp, cond_0, lambda shape, a: xp.round(a), ia, ..., shape=shape, a=a
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond_0, lambda shape, a, ia: (a) - (ia), h, ..., shape=shape, a=a, ia=ia
        )
        ja: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        ja = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ia: xp.astype(ia, xp.int64),
            ja,
            ...,
            shape=shape,
            ia=ia,
        )
        sv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sv = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ja: utils._view_uint64_as_float64(
                xp,
                (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut_0),
                        xp.astype(
                            (ja) & (xp.full(shape, 31, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                    )
                )
                + (
                    (
                        xp.astype(
                            (ja) >> (xp.full(shape, 5, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            shape=shape,
            ja=ja,
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        r_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, h, h2, sv: (
                (
                    (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (h)
                            * (
                                xp.full(
                                    shape,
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
                                    shape,
                                    0.0002345984913513542,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h)
                                * (
                                    xp.full(
                                        shape,
                                        1.6938658699950235e-6,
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
            shape=shape,
            h=h,
            h2=h2,
            sv=sv,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_0_1: xp.astype(r_0_1, xp.float32),
            ub,
            ...,
            shape=shape,
            r_0_1=r_0_1,
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_0_1: xp.astype(
                (r_0_1)
                - (
                    (r_0_1)
                    * (xp.full(shape, 1.45e-10, dtype=xp.float64, device=device))
                ),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r_0_1=r_0_1,
        )
        cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ub, lb: utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2_3_0_1,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2_3_0_1):
            h = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, z, ia: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    3.3219280913472176,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        )
                        - (
                            (ia)
                            * (xp.full(shape, 0.03125, dtype=xp.float64, device=device))
                        )
                    )
                    + (
                        (
                            xp.full(
                                shape,
                                3.5401447880558664e-9,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (z)
                    )
                ),
                h,
                ...,
                shape=shape,
                z=z,
                ia=ia,
            )
            s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            s = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0_1, lambda shape, sv: sv, s, ..., shape=shape, sv=sv
            )
            h2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, h: (h) * (h),
                h2,
                ...,
                shape=shape,
                h=h,
            )
            w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            w = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, s, h: (s) * (h),
                w,
                ...,
                shape=shape,
                s=s,
                h=h,
            )
            r_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, s, w, h, h2: (
                    (s)
                    + (
                        (w)
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.6931471805599453,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (h)
                                    * (
                                        xp.full(
                                            shape,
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
                                                shape,
                                                0.05550410866402609,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (h)
                                            * (
                                                xp.full(
                                                    shape,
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
                                                    shape,
                                                    0.001333362331326638,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (h)
                                                * (
                                                    xp.full(
                                                        shape,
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
                shape=shape,
                s=s,
                w=w,
                h=h,
                h2=h2,
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, r_0_1: xp.astype(r_0_1, xp.float32),
                ub,
                ...,
                shape=shape,
                r_0_1=r_0_1,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_0,
            ...,
            shape=shape,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
