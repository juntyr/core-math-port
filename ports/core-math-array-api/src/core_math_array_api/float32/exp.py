# Correctly-rounded natural exponential function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp/expf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1_2: typing.Final[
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
lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 4607182418800017408, dtype=xp.uint64, device=device),
            xp.full((), 4607231459784622177, dtype=xp.uint64, device=device),
            xp.full((), 4607281034790536564, dtype=xp.uint64, device=device),
            xp.full((), 4607331149632871368, dtype=xp.uint64, device=device),
            xp.full((), 4607381810190059791, dtype=xp.uint64, device=device),
            xp.full((), 4607433022404546978, dtype=xp.uint64, device=device),
            xp.full((), 4607484792283487057, dtype=xp.uint64, device=device),
            xp.full((), 4607537125899447776, dtype=xp.uint64, device=device),
            xp.full((), 4607590029391122811, dtype=xp.uint64, device=device),
            xp.full((), 4607643508964051829, dtype=xp.uint64, device=device),
            xp.full((), 4607697570891348394, dtype=xp.uint64, device=device),
            xp.full((), 4607752221514435798, dtype=xp.uint64, device=device),
            xp.full((), 4607807467243790904, dtype=xp.uint64, device=device),
            xp.full((), 4607863314559696093, dtype=xp.uint64, device=device),
            xp.full((), 4607919770012999393, dtype=xp.uint64, device=device),
            xp.full((), 4607976840225882891, dtype=xp.uint64, device=device),
            xp.full((), 4608034531892639509, dtype=xp.uint64, device=device),
            xp.full((), 4608092851780458239, dtype=xp.uint64, device=device),
            xp.full((), 4608151806730217931, dtype=xp.uint64, device=device),
            xp.full((), 4608211403657289719, dtype=xp.uint64, device=device),
            xp.full((), 4608271649552348194, dtype=xp.uint64, device=device),
            xp.full((), 4608332551482191402, dtype=xp.uint64, device=device),
            xp.full((), 4608394116590569773, dtype=xp.uint64, device=device),
            xp.full((), 4608456352099024080, dtype=xp.uint64, device=device),
            xp.full((), 4608519265307732519, dtype=xp.uint64, device=device),
            xp.full((), 4608582863596367015, dtype=xp.uint64, device=device),
            xp.full((), 4608647154424958850, dtype=xp.uint64, device=device),
            xp.full((), 4608712145334773722, dtype=xp.uint64, device=device),
            xp.full((), 4608777843949196329, dtype=xp.uint64, device=device),
            xp.full((), 4608844257974624584, dtype=xp.uint64, device=device),
            xp.full((), 4608911395201373573, dtype=xp.uint64, device=device),
            xp.full((), 4608979263504589349, dtype=xp.uint64, device=device),
            xp.full((), 4609047870845172685, dtype=xp.uint64, device=device),
            xp.full((), 4609117225270712879, dtype=xp.uint64, device=device),
            xp.full((), 4609187334916431732, dtype=xp.uint64, device=device),
            xp.full((), 4609258208006137801, dtype=xp.uint64, device=device),
            xp.full((), 4609329852853191047, dtype=xp.uint64, device=device),
            xp.full((), 4609402277861477986, dtype=xp.uint64, device=device),
            xp.full((), 4609475491526397459, dtype=xp.uint64, device=device),
            xp.full((), 4609549502435857133, dtype=xp.uint64, device=device),
            xp.full((), 4609624319271280859, dtype=xp.uint64, device=device),
            xp.full((), 4609699950808626998, dtype=xp.uint64, device=device),
            xp.full((), 4609776405919417829, dtype=xp.uint64, device=device),
            xp.full((), 4609853693571780176, dtype=xp.uint64, device=device),
            xp.full((), 4609931822831497360, dtype=xp.uint64, device=device),
            xp.full((), 4610010802863072613, dtype=xp.uint64, device=device),
            xp.full((), 4610090642930804061, dtype=xp.uint64, device=device),
            xp.full((), 4610171352399871423, dtype=xp.uint64, device=device),
            xp.full((), 4610252940737434541, dtype=xp.uint64, device=device),
            xp.full((), 4610335417513743867, dtype=xp.uint64, device=device),
            xp.full((), 4610418792403263047, dtype=xp.uint64, device=device),
            xp.full((), 4610503075185803730, dtype=xp.uint64, device=device),
            xp.full((), 4610588275747672732, dtype=xp.uint64, device=device),
            xp.full((), 4610674404082831691, dtype=xp.uint64, device=device),
            xp.full((), 4610761470294069353, dtype=xp.uint64, device=device),
            xp.full((), 4610849484594186620, dtype=xp.uint64, device=device),
            xp.full((), 4610938457307194503, dtype=xp.uint64, device=device),
            xp.full((), 4611028398869525125, dtype=xp.uint64, device=device),
            xp.full((), 4611119319831255903, dtype=xp.uint64, device=device),
            xp.full((), 4611211230857347062, dtype=xp.uint64, device=device),
            xp.full((), 4611304142728892634, dtype=xp.uint64, device=device),
            xp.full((), 4611398066344385063, dtype=xp.uint64, device=device),
            xp.full((), 4611493012720993600, dtype=xp.uint64, device=device),
            xp.full((), 4611588992995856600, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
)


def exp[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded natural exponential function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp_impl(xp, device, x)
    return out


def exp_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    a = (xp.full((), 1.4426950408889634, dtype=xp.float64, device=device)) * (z)
    u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    u = (a) + (xp.full((), 105553116266496, dtype=xp.float64, device=device))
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
                            > (xp.full((), 2237850670, dtype=xp.uint32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ux)
                            < (xp.full((), 1871937854, dtype=xp.uint32, device=device)),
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
                            < (xp.full((), 1871937854, dtype=xp.uint32, device=device)),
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
                                                    1,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.5,
                                                        dtype=xp.float64,
                                                        device=device,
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
                                lambda t: (utils.Constant.eval(xp, device, lut_0_1_2))[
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
                            > (xp.full((), 3268316864, dtype=xp.uint32, device=device)),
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
                                                103.27892990343184,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                    * (
                                        xp.full(
                                            (),
                                            0.0000000000000000000000000000000000000000000010108231726433641,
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
                        lambda t: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float32_as_uint32(xp, t))
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, t))
                                    > (
                                        xp.full(
                                            (),
                                            1118925335,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                )
                            )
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

        ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ia = utils._apply_where_with_out(
            xp,
            cond,
            lambda u: (
                (xp.full((), 105553116266496, dtype=xp.float64, device=device)) - (u)
            ),
            ia,
            ...,
            u=u,
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond, lambda a, ia: (a) + (ia), h, ..., a=a, ia=ia
        )
        sv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sv = utils._apply_where_with_out(
            xp,
            cond,
            lambda u: utils._view_uint64_as_float64(
                xp,
                (
                    (utils.Constant.eval(xp, device, lut_0_1))[
                        (utils._view_float64_as_uint64(xp, u))
                        & (xp.full((), 63, dtype=xp.uint64, device=device))
                    ]
                )
                + (
                    (
                        (utils._view_float64_as_uint64(xp, u))
                        >> (xp.full((), 6, dtype=xp.uint64, device=device))
                    )
                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            u=u,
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
                                    0.6931471805202393,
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
                                    0.2402288551437867,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h)
                                * (
                                    xp.full(
                                        (),
                                        0.05550459682799693,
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
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                cond_0_0,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0):
                h = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda z, ia: (
                        (
                            (
                                (
                                    xp.full(
                                        (),
                                        1.442695040255785,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (z)
                            )
                            + (ia)
                        )
                        + (
                            (
                                xp.full(
                                    (),
                                    0.0000000006331784189566044,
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
                    xp, cond_0_0, lambda sv: sv, s, ..., sv=sv
                )
                h2 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda h: (h) * (h), h2, ..., h=h
                )
                w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                w = utils._apply_where_with_out(
                    xp, cond_0_0, lambda s, h: (s) * (h), w, ..., s=s, h=h
                )
                r_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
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
                    cond_0_0,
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
