# Correctly-rounded radix-10 logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log10/log10f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[16]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 10000000000, dtype=xp.float32, device=device),
            xp.full((), 10, dtype=xp.float32, device=device),
            xp.full((), 100, dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
            xp.full((), 1000, dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
            xp.full((), 10000, dtype=xp.float32, device=device),
            xp.full((), 100000, dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
            xp.full((), 1000000, dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
            xp.full((), 10000000, dtype=xp.float32, device=device),
            xp.full((), 100000000, dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
            xp.full((), 1000000000, dtype=xp.float32, device=device),
            xp.full((), 1, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[65]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.9846153855323792, dtype=xp.float64, device=device),
            xp.full((), 0.969696968793869, dtype=xp.float64, device=device),
            xp.full((), 0.9552238807082176, dtype=xp.float64, device=device),
            xp.full((), 0.9411764703691006, dtype=xp.float64, device=device),
            xp.full((), 0.9275362323969603, dtype=xp.float64, device=device),
            xp.full((), 0.9142857138067484, dtype=xp.float64, device=device),
            xp.full((), 0.9014084506779909, dtype=xp.float64, device=device),
            xp.full((), 0.8888888880610466, dtype=xp.float64, device=device),
            xp.full((), 0.876712329685688, dtype=xp.float64, device=device),
            xp.full((), 0.8648648653179407, dtype=xp.float64, device=device),
            xp.full((), 0.8533333335071802, dtype=xp.float64, device=device),
            xp.full((), 0.8421052638441324, dtype=xp.float64, device=device),
            xp.full((), 0.8311688303947449, dtype=xp.float64, device=device),
            xp.full((), 0.8205128200352192, dtype=xp.float64, device=device),
            xp.full((), 0.8101265821605921, dtype=xp.float64, device=device),
            xp.full((), 0.8000000007450581, dtype=xp.float64, device=device),
            xp.full((), 0.7901234570890665, dtype=xp.float64, device=device),
            xp.full((), 0.7804878056049347, dtype=xp.float64, device=device),
            xp.full((), 0.7710843365639448, dtype=xp.float64, device=device),
            xp.full((), 0.7619047611951828, dtype=xp.float64, device=device),
            xp.full((), 0.7529411762952805, dtype=xp.float64, device=device),
            xp.full((), 0.744186045601964, dtype=xp.float64, device=device),
            xp.full((), 0.7356321830302477, dtype=xp.float64, device=device),
            xp.full((), 0.7272727265954018, dtype=xp.float64, device=device),
            xp.full((), 0.7191011235117912, dtype=xp.float64, device=device),
            xp.full((), 0.7111111115664244, dtype=xp.float64, device=device),
            xp.full((), 0.7032967042177916, dtype=xp.float64, device=device),
            xp.full((), 0.6956521738320589, dtype=xp.float64, device=device),
            xp.full((), 0.6881720423698425, dtype=xp.float64, device=device),
            xp.full((), 0.6808510646224022, dtype=xp.float64, device=device),
            xp.full((), 0.673684211447835, dtype=xp.float64, device=device),
            xp.full((), 0.666666666045785, dtype=xp.float64, device=device),
            xp.full((), 0.6597938146442175, dtype=xp.float64, device=device),
            xp.full((), 0.6530612241476774, dtype=xp.float64, device=device),
            xp.full((), 0.6464646458625793, dtype=xp.float64, device=device),
            xp.full((), 0.6400000005960464, dtype=xp.float64, device=device),
            xp.full((), 0.6336633656173944, dtype=xp.float64, device=device),
            xp.full((), 0.627450980246067, dtype=xp.float64, device=device),
            xp.full((), 0.6213592234998941, dtype=xp.float64, device=device),
            xp.full((), 0.615384615957737, dtype=xp.float64, device=device),
            xp.full((), 0.6095238104462624, dtype=xp.float64, device=device),
            xp.full((), 0.6037735845893621, dtype=xp.float64, device=device),
            xp.full((), 0.5981308408081532, dtype=xp.float64, device=device),
            xp.full((), 0.5925925932824612, dtype=xp.float64, device=device),
            xp.full((), 0.5871559642255306, dtype=xp.float64, device=device),
            xp.full((), 0.5818181820213795, dtype=xp.float64, device=device),
            xp.full((), 0.5765765774995089, dtype=xp.float64, device=device),
            xp.full((), 0.5714285708963871, dtype=xp.float64, device=device),
            xp.full((), 0.5663716811686754, dtype=xp.float64, device=device),
            xp.full((), 0.5614035092294216, dtype=xp.float64, device=device),
            xp.full((), 0.5565217398107052, dtype=xp.float64, device=device),
            xp.full((), 0.551724137738347, dtype=xp.float64, device=device),
            xp.full((), 0.5470085479319096, dtype=xp.float64, device=device),
            xp.full((), 0.5423728805035353, dtype=xp.float64, device=device),
            xp.full((), 0.5378151256591082, dtype=xp.float64, device=device),
            xp.full((), 0.533333333209157, dtype=xp.float64, device=device),
            xp.full((), 0.5289256200194359, dtype=xp.float64, device=device),
            xp.full((), 0.5245901644229889, dtype=xp.float64, device=device),
            xp.full((), 0.5203252024948597, dtype=xp.float64, device=device),
            xp.full((), 0.5161290317773819, dtype=xp.float64, device=device),
            xp.full((), 0.5120000001043081, dtype=xp.float64, device=device),
            xp.full((), 0.5079365074634552, dtype=xp.float64, device=device),
            xp.full((), 0.5039370078593493, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[65]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full(
                (), -0.000000000000015987211554602254, dtype=xp.float64, device=device
            ),
            xp.full((), 0.006733382254484161, dtype=xp.float64, device=device),
            xp.full((), 0.01336396196243377, dtype=xp.float64, device=device),
            xp.full((), 0.019894828666364744, dtype=xp.float64, device=device),
            xp.full((), 0.026328938823450224, dtype=xp.float64, device=device),
            xp.full((), 0.032669116513199134, dtype=xp.float64, device=device),
            xp.full((), 0.03891806625786707, dtype=xp.float64, device=device),
            xp.full((), 0.04507837474781176, dtype=xp.float64, device=device),
            xp.full((), 0.051152522851833554, dtype=xp.float64, device=device),
            xp.full((), 0.05714288568152596, dtype=xp.float64, device=device),
            xp.full((), 0.06305174551955964, dtype=xp.float64, device=device),
            xp.full((), 0.06888128931931946, dtype=xp.float64, device=device),
            xp.full((), 0.07463361794297847, dtype=xp.float64, device=device),
            xp.full((), 0.08031075159304697, dtype=xp.float64, device=device),
            xp.full((), 0.0859146289593699, dtype=xp.float64, device=device),
            xp.full((), 0.09144711736973643, dtype=xp.float64, device=device),
            xp.full((), 0.09691001260357217, dtype=xp.float64, device=device),
            xp.full((), 0.10230504473043137, dtype=xp.float64, device=device),
            xp.full((), 0.10763387799534528, dtype=xp.float64, device=device),
            xp.full((), 0.1128981188345579, dtype=xp.float64, device=device),
            xp.full((), 0.11809931248244676, dtype=xp.float64, device=device),
            xp.full((), 0.12323895183150664, dtype=xp.float64, device=device),
            xp.full((), 0.12831847779052916, dtype=xp.float64, device=device),
            xp.full((), 0.13333927915294033, dtype=xp.float64, device=device),
            xp.full((), 0.1383026985707337, dtype=xp.float64, device=device),
            xp.full((), 0.14321003271156815, dtype=xp.float64, device=device),
            xp.full((), 0.1480625351773498, dtype=xp.float64, device=device),
            xp.full((), 0.15286141776840695, dtype=xp.float64, device=device),
            xp.full((), 0.15760785341221065, dtype=xp.float64, device=device),
            xp.full((), 0.16230297497450022, dtype=xp.float64, device=device),
            xp.full((), 0.1669478791102102, dtype=xp.float64, device=device),
            xp.full((), 0.17154363071088186, dtype=xp.float64, device=device),
            xp.full((), 0.17609125946013351, dtype=xp.float64, device=device),
            xp.full((), 0.18059176014330572, dtype=xp.float64, device=device),
            xp.full((), 0.1850461019361051, dtype=xp.float64, device=device),
            xp.full((), 0.18945522101811502, dtype=xp.float64, device=device),
            xp.full((), 0.1938200256116286, dtype=xp.float64, device=device),
            xp.full((), 0.1981414002916851, dtype=xp.float64, device=device),
            xp.full((), 0.20242019787913146, dtype=xp.float64, device=device),
            xp.full((), 0.20665725058223308, dtype=xp.float64, device=device),
            xp.full((), 0.21085336491040893, dtype=xp.float64, device=device),
            xp.full((), 0.215009324428774, dtype=xp.float64, device=device),
            xp.full((), 0.21912589150838047, dtype=xp.float64, device=device),
            xp.full((), 0.2232038039288199, dtype=xp.float64, device=device),
            xp.full((), 0.22724378099746123, dtype=xp.float64, device=device),
            xp.full((), 0.2312465232741803, dtype=xp.float64, device=device),
            xp.full((), 0.2352127110226463, dtype=xp.float64, device=device),
            xp.full((), 0.23914300410757447, dtype=xp.float64, device=device),
            xp.full((), 0.24303804909074672, dtype=xp.float64, device=device),
            xp.full((), 0.24689846968911106, dtype=xp.float64, device=device),
            xp.full((), 0.2507248769986597, dtype=xp.float64, device=device),
            xp.full((), 0.25451786583884395, dtype=xp.float64, device=device),
            xp.full((), 0.2582780153946909, dtype=xp.float64, device=device),
            xp.full((), 0.2620058870291598, dtype=xp.float64, device=device),
            xp.full((), 0.2657020340047624, dtype=xp.float64, device=device),
            xp.full((), 0.2693669877246184, dtype=xp.float64, device=device),
            xp.full((), 0.2730012721648387, dtype=xp.float64, device=device),
            xp.full((), 0.2766053961808713, dtype=xp.float64, device=device),
            xp.full((), 0.2801798562863768, dtype=xp.float64, device=device),
            xp.full((), 0.2837251380874764, dtype=xp.float64, device=device),
            xp.full((), 0.28724171158280015, dtype=xp.float64, device=device),
            xp.full((), 0.29073003893567584, dtype=xp.float64, device=device),
            xp.full((), 0.294190571538128, dtype=xp.float64, device=device),
            xp.full((), 0.29762374698469335, dtype=xp.float64, device=device),
            xp.full((), 0.3010299956639652, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def as_special[Shape: tuple[int, ...], Device: utils.Device](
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
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (ux) << (xp.full((), 1, dtype=xp.uint32, device=device))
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
                lambda ax: utils._cast_bool(
                    xp, (ax) == (xp.full((), 0, dtype=xp.uint32, device=device))
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda: xp.full((), float("-inf"), dtype=xp.float32, device=device),
                    t,
                    ...,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full(
                            (), float("-inf"), dtype=xp.float32, device=device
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
                            return xp.full(
                                (), float("-inf"), dtype=xp.float32, device=device
                            )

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
                lambda ux: utils._cast_bool(
                    xp,
                    (ux) == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda x: x, out, ..., x=x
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

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp, (ax) > (xp.full((), 4278190080, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda x: (x) + (x), out, ..., x=x
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1,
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

        t = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), float("nan"), dtype=xp.float32, device=device),
            t,
            ...,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), float("nan"), dtype=xp.float32, device=device),
                out,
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
                    return xp.full((), float("nan"), dtype=xp.float32, device=device)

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
                return xp.full((), float("nan"), dtype=xp.float32, device=device)

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )


def log10[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded radix-10 logarithm function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log10_impl(xp, device, x)
    return out


def log10_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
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
                    (ux) >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp, cond_0, lambda x: as_special(xp, device, x), tmp, ..., x=x
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0, lambda tmp: tmp, out, ..., tmp=tmp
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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
                lambda ux: utils._cast_bool(
                    xp,
                    (ux)
                    == (
                        utils._view_float32_as_uint32(
                            xp,
                            (utils.Constant.eval(xp, device, lut_0_1))[
                                xp.astype(
                                    (
                                        (ux)
                                        >> (
                                            xp.full(
                                                (), 24, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    & (xp.full((), 15, dtype=xp.uint32, device=device)),
                                    xp.uint64,
                                )
                            ],
                        )
                    ),
                ),
                cond_0_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0):
                je: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                je = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ux: xp.astype(
                        (
                            (xp.astype(ux, xp.int32))
                            >> (xp.full((), 23, dtype=xp.int32, device=device))
                        )
                        - (xp.full((), 126, dtype=xp.int32, device=device)),
                        xp.uint32,
                    ),
                    je,
                    ...,
                    ux=ux,
                )
                je = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda je: (
                        ((je) * (xp.full((), 80807124, dtype=xp.uint32, device=device)))
                        >> (xp.full((), 28, dtype=xp.uint32, device=device))
                    ),
                    je,
                    ...,
                    je=je,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda je: xp.astype(je, xp.float32),
                        out,
                        ...,
                        je=je,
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

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ux: utils._cast_bool(
                    xp, (ux) < (xp.full((), 8388608, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda ux: utils._cast_bool(
                            xp, (ux) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            tmp_0: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: as_special(xp, device, x),
                                tmp_0,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda tmp_0: tmp_0,
                                    out,
                                    ...,
                                    tmp_0=tmp_0,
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

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                n: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                n = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda ux: (
                        (xp.astype(utils.count_leading_zeros_uint32(xp, ux), xp.int32))
                        - (xp.full((), 8, dtype=xp.int32, device=device))
                    ),
                    n,
                    ...,
                    ux=ux,
                )
                ux = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda ux, n: (ux) << (xp.astype(n, xp.uint32)),
                    ux,
                    ...,
                    ux=ux,
                    n=n,
                )
                ux = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda ux, n: (
                        (ux)
                        - (
                            xp.astype(
                                (n) << (xp.full((), 23, dtype=xp.int32, device=device)),
                                xp.uint32,
                            )
                        )
                    ),
                    ux,
                    ...,
                    ux=ux,
                    n=n,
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

        e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        e = utils._apply_where_with_out(
            xp,
            cond,
            lambda ux: (
                (
                    (xp.astype(ux, xp.int32))
                    >> (xp.full((), 23, dtype=xp.int32, device=device))
                )
                - (xp.full((), 127, dtype=xp.int32, device=device))
            ),
            e,
            ...,
            ux=ux,
        )
        m: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond,
            lambda ux: xp.astype(
                (ux) & (xp.full((), 8388607, dtype=xp.uint32, device=device)), xp.int64
            ),
            m,
            ...,
            ux=ux,
        )
        j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond,
            lambda m: (
                ((m) + (xp.full((), 65536, dtype=xp.int64, device=device)))
                >> (xp.full((), 17, dtype=xp.int64, device=device))
            ),
            j,
            ...,
            m=m,
        )
        tz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tz = utils._apply_where_with_out(
            xp,
            cond,
            lambda m: utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (m) << (xp.full((), 29, dtype=xp.int64, device=device)),
                        xp.uint64,
                    )
                )
                | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            tz,
            ...,
            m=m,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda tz, j: (
                (
                    (tz)
                    * ((utils.Constant.eval(xp, device, lut))[xp.astype(j, xp.uint64)])
                )
                - (xp.full((), 1, dtype=xp.float64, device=device))
            ),
            z,
            ...,
            tz=tz,
            j=j,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda e, j, z, z2: (
                (
                    (
                        (
                            (xp.astype(e, xp.float64))
                            * (
                                xp.full(
                                    (),
                                    0.3010299956639812,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                        + (
                            (utils.Constant.eval(xp, device, lut_0))[
                                xp.astype(j, xp.uint64)
                            ]
                        )
                    )
                    + (
                        (z)
                        * (
                            xp.full(
                                (), 0.4342944825305097, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                (), -0.2171537639402152, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    (),
                                    0.14474655973900713,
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
            e=e,
            j=j,
            z=z,
            z2=z2,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp, cond, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond,
            lambda r: xp.astype(
                (r)
                + (
                    xp.full(
                        (),
                        0.00000000009802997302799099,
                        dtype=xp.float64,
                        device=device,
                    )
                ),
                xp.float32,
            ),
            lb,
            ...,
            r=r,
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                cond_0_0_1_2,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0_1_2):
                f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda z, z2: (
                        (z)
                        * (
                            (
                                (
                                    xp.full(
                                        (),
                                        0.4342944819032518,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            (),
                                            -0.2171472409516272,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (z2)
                                * (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                0.14476482730105739,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.10857362030408772,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (z2)
                                        * (
                                            (
                                                (
                                                    xp.full(
                                                        (),
                                                        0.08685889777743865,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            -0.07238812530018697,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.062026410488936715,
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
                    ),
                    f,
                    ...,
                    z=z,
                    z2=z2,
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda f, e: (
                        (f)
                        + (
                            (
                                xp.full(
                                    (),
                                    -0.000000000000000058314879359043,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (xp.astype(e, xp.float64))
                        )
                    ),
                    f,
                    ...,
                    f=f,
                    e=e,
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda f, j: (
                        (f)
                        + (
                            (
                                (utils.Constant.eval(xp, device, lut_0))[
                                    xp.astype(j, xp.uint64)
                                ]
                            )
                            - (
                                xp.full(
                                    (),
                                    -0.000000000000015987211554602254,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    f,
                    ...,
                    f=f,
                    j=j,
                )
                el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                el = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda e: (
                        (xp.astype(e, xp.float64))
                        * (
                            xp.full(
                                (), 0.30102999566398125, dtype=xp.float64, device=device
                            )
                        )
                    ),
                    el,
                    ...,
                    e=e,
                )
                r = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda el, f: (el) + (f), r, ..., el=el, f=f
                )
                ub = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
                )
                tz = utils._apply_where_with_out(
                    xp, cond_0_0_1_2, lambda r: r, tz, ..., r=r
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda tz: utils._cast_bool(
                            xp,
                            (
                                (utils._view_float64_as_uint64(xp, tz))
                                & (
                                    xp.full(
                                        (), 268435455, dtype=xp.uint64, device=device
                                    )
                                )
                            )
                            == (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        tz=tz,
                    )
                    if xp.any(cond_0_1_0):
                        dr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        dr = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda el, r, f: ((el) - (r)) + (f),
                            dr,
                            ...,
                            el=el,
                            r=r,
                            f=f,
                        )
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda r, dr: (
                                (r)
                                + (
                                    (dr)
                                    * (xp.full((), 32, dtype=xp.float64, device=device))
                                )
                            ),
                            r,
                            ...,
                            r=r,
                            dr=dr,
                        )
                        ub = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda r: xp.astype(r, xp.float32),
                            ub,
                            ...,
                            r=r,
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
