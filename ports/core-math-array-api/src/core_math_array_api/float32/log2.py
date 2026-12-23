# Correctly-rounded binary logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log2/log2f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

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
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), -0.02236781168484005, dtype=xp.float64, device=device),
            xp.full((), -0.0443941207020679, dtype=xp.float64, device=device),
            xp.full((), -0.06608919028982063, dtype=xp.float64, device=device),
            xp.full((), -0.08746284158624303, dtype=xp.float64, device=device),
            xp.full((), -0.10852445598039796, dtype=xp.float64, device=device),
            xp.full((), -0.1292830177007496, dtype=xp.float64, device=device),
            xp.full((), -0.14974711954667003, dtype=xp.float64, device=device),
            xp.full((), -0.16992500278592682, dtype=xp.float64, device=device),
            xp.full((), -0.18982455736845097, dtype=xp.float64, device=device),
            xp.full((), -0.20945336487316665, dtype=xp.float64, device=device),
            xp.full((), -0.2288186902019652, dtype=xp.float64, device=device),
            xp.full((), -0.24792751226792284, dtype=xp.float64, device=device),
            xp.full((), -0.2667865420385158, dtype=xp.float64, device=device),
            xp.full((), -0.28540221970200735, dtype=xp.float64, device=device),
            xp.full((), -0.30378074838704267, dtype=xp.float64, device=device),
            xp.full((), -0.3219280935437479, dtype=xp.float64, device=device),
            xp.full((), -0.3398500023387814, dtype=xp.float64, device=device),
            xp.full((), -0.35755200327446923, dtype=xp.float64, device=device),
            xp.full((), -0.3750394328165031, dtype=xp.float64, device=device),
            xp.full((), -0.39231742412237475, dtype=xp.float64, device=device),
            xp.full((), -0.40939093647360536, dtype=xp.float64, device=device),
            xp.full((), -0.4262647564655919, dtype=xp.float64, device=device),
            xp.full((), -0.4429434975702343, dtype=xp.float64, device=device),
            xp.full((), -0.4594316199809117, dtype=xp.float64, device=device),
            xp.full((), -0.47573343113434957, dtype=xp.float64, device=device),
            xp.full((), -0.49185309540593974, dtype=xp.float64, device=device),
            xp.full((), -0.5077946383092384, dtype=xp.float64, device=device),
            xp.full((), -0.5235619562249647, dtype=xp.float64, device=device),
            xp.full((), -0.5391588124516459, dtype=xp.float64, device=device),
            xp.full((), -0.5545888499981193, dtype=xp.float64, device=device),
            xp.full((), -0.5698556063575141, dtype=xp.float64, device=device),
            xp.full((), -0.5849625020647706, dtype=xp.float64, device=device),
            xp.full((), -0.5999128417252602, dtype=xp.float64, device=device),
            xp.full((), -0.6147098448709913, dtype=xp.float64, device=device),
            xp.full((), -0.6293566214232241, dtype=xp.float64, device=device),
            xp.full((), -0.6438561884311103, dtype=xp.float64, device=device),
            xp.full((), -0.6582114843893249, dtype=xp.float64, device=device),
            xp.full((), -0.6724253423073993, dtype=xp.float64, device=device),
            xp.full((), -0.6865005267213509, dtype=xp.float64, device=device),
            xp.full((), -0.7004397167974777, dtype=xp.float64, device=device),
            xp.full((), -0.7142455154827492, dtype=xp.float64, device=device),
            xp.full((), -0.7279204553189823, dtype=xp.float64, device=device),
            xp.full((), -0.74146698715693, dtype=xp.float64, device=device),
            xp.full((), -0.7548875004839505, dtype=xp.float64, device=device),
            xp.full((), -0.7681843225095769, dtype=xp.float64, device=device),
            xp.full((), -0.7813597130208042, dtype=xp.float64, device=device),
            xp.full((), -0.7944158640407686, dtype=xp.float64, device=device),
            xp.full((), -0.8073549234012186, dtype=xp.float64, device=device),
            xp.full((), -0.820178963045007, dtype=xp.float64, device=device),
            xp.full((), -0.832890012989079, dtype=xp.float64, device=device),
            xp.full((), -0.8454900491808812, dtype=xp.float64, device=device),
            xp.full((), -0.8579809956314275, dtype=xp.float64, device=device),
            xp.full((), -0.8703647171481033, dtype=xp.float64, device=device),
            xp.full((), -0.8826430516291907, dtype=xp.float64, device=device),
            xp.full((), -0.8948177643576423, dtype=xp.float64, device=device),
            xp.full((), -0.9068905959444221, dtype=xp.float64, device=device),
            xp.full((), -0.9188632367707391, dtype=xp.float64, device=device),
            xp.full((), -0.9307373362192718, dtype=xp.float64, device=device),
            xp.full((), -0.9425145074386375, dtype=xp.float64, device=device),
            xp.full((), -0.9541963117304897, dtype=xp.float64, device=device),
            xp.full((), -0.9657842843681714, dtype=xp.float64, device=device),
            xp.full((), -0.9772799248435309, dtype=xp.float64, device=device),
            xp.full((), -0.9886846868141538, dtype=xp.float64, device=device),
            xp.full((), -1, dtype=xp.float64, device=device),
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


def log2[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded binary logarithm function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log2_impl(xp, device, x)
    return out


def log2_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                    xp, (ux) < (xp.full((), 8388608, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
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

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
                        r_return=r_return,
                    )

                n: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                n = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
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
                    cond_0_0,
                    lambda ux, n: (ux) << (xp.astype(n, xp.uint32)),
                    ux,
                    ...,
                    ux=ux,
                    n=n,
                )
                ux = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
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
        m: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond,
            lambda ux: (ux) & (xp.full((), 8388607, dtype=xp.uint32, device=device)),
            m,
            ...,
            ux=ux,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda m: utils._cast_bool(
                    xp, (m) == (xp.full((), 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                m=m,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda e: xp.astype(e, xp.float32),
                        out,
                        ...,
                        e=e,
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

        j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond,
            lambda m: xp.astype(
                ((m) + (xp.full((), 65536, dtype=xp.uint32, device=device)))
                >> (xp.full((), 17, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            j,
            ...,
            m=m,
        )
        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp,
            cond,
            lambda m: utils._view_uint64_as_float64(
                xp,
                (
                    (xp.astype(m, xp.uint64))
                    << (xp.full((), 29, dtype=xp.uint64, device=device))
                )
                | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            xd,
            ...,
            m=m,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda xd, j: (
                (
                    (xd)
                    * ((utils.Constant.eval(xp, device, lut))[xp.astype(j, xp.uint64)])
                )
                - (xp.full((), 1, dtype=xp.float64, device=device))
            ),
            z,
            ...,
            xd=xd,
            j=j,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
        el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        el = utils._apply_where_with_out(
            xp,
            cond,
            lambda e, j: (
                (xp.astype(e, xp.float64))
                - ((utils.Constant.eval(xp, device, lut_0))[xp.astype(j, xp.uint64)])
            ),
            el,
            ...,
            e=e,
            j=j,
        )
        f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        f = utils._apply_where_with_out(
            xp,
            cond,
            lambda el, z, z2: (
                (
                    (el)
                    + (
                        (z)
                        * (
                            xp.full(
                                (), 1.4426950429725995, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                (), -0.7213691893530103, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    (),
                                    0.4808376657770807,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            f,
            ...,
            el=el,
            z=z,
            z2=z2,
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp, cond, lambda f: xp.astype(f, xp.float32), lb, ..., f=f
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp,
            cond,
            lambda f: xp.astype(
                (f)
                + (
                    xp.full(
                        (), 0.0000000003256559466535691, dtype=xp.float64, device=device
                    )
                ),
                xp.float32,
            ),
            ub,
            ...,
            f=f,
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                cond_0_0_1_2,
                ...,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1_2, lambda lb: lb, out, ..., lb=lb
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2,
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

        c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (
                (xp.full((), 1.4426950408889683, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.7213475204443797, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c0,
            ...,
            z=z,
        )
        c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (
                (xp.full((), 0.48089834631236367, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.36067376567480197, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c2,
            ...,
            z=z,
        )
        c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c4 = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (
                (xp.full((), 0.2885606699465501, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.24038686869298112, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c4,
            ...,
            z=z,
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c0, z2, c2, c4: (c0) + ((z2) * ((c2) + ((z2) * (c4)))),
            c0,
            ...,
            c0=c0,
            z2=z2,
            c2=c2,
            c4=c4,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda el, z, c0: xp.astype((el) + ((z) * (c0)), xp.float32),
                out,
                ...,
                el=el,
                z=z,
                c0=c0,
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
