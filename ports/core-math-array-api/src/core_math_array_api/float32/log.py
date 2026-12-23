# Correctly-rounded logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log/logf.c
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
            xp.full((), -0.000000000000035, dtype=xp.float64, device=device),
            xp.full((), 0.01550418560460768, dtype=xp.float64, device=device),
            xp.full((), 0.030771659598041262, dtype=xp.float64, device=device),
            xp.full((), 0.04580953591484388, dtype=xp.float64, device=device),
            xp.full((), 0.060624622049230484, dtype=xp.float64, device=device),
            xp.full((), 0.07522342068457975, dtype=xp.float64, device=device),
            xp.full((), 0.08961215921352109, dtype=xp.float64, device=device),
            xp.full((), 0.10379679371071239, dtype=xp.float64, device=device),
            xp.full((), 0.11778303658767103, dtype=xp.float64, device=device),
            xp.full((), 0.13157635674094637, dtype=xp.float64, device=device),
            xp.full((), 0.14518200932059394, dtype=xp.float64, device=device),
            xp.full((), 0.15860502997287676, dtype=xp.float64, device=device),
            xp.full((), 0.17185025611171698, dtype=xp.float64, device=device),
            xp.full((), 0.18492233942529956, dtype=xp.float64, device=device),
            xp.full((), 0.19782574391196148, dtype=xp.float64, device=device),
            xp.full((), 0.2105647692528338, dtype=xp.float64, device=device),
            xp.full((), 0.2231435503828522, dtype=xp.float64, device=device),
            xp.full((), 0.23556607093438212, dtype=xp.float64, device=device),
            xp.full((), 0.2478361629732237, dtype=xp.float64, device=device),
            xp.full((), 0.25995752545552514, dtype=xp.float64, device=device),
            xp.full((), 0.27193371641492936, dtype=xp.float64, device=device),
            xp.full((), 0.28376817336344023, dtype=xp.float64, device=device),
            xp.full((), 0.29546421411616175, dtype=xp.float64, device=device),
            xp.full((), 0.3070250364881339, dtype=xp.float64, device=device),
            xp.full((), 0.3184537320498222, dtype=xp.float64, device=device),
            xp.full((), 0.32975328648884833, dtype=xp.float64, device=device),
            xp.full((), 0.34092658633027395, dtype=xp.float64, device=device),
            xp.full((), 0.3519764218474708, dtype=xp.float64, device=device),
            xp.full((), 0.36290549380574877, dtype=xp.float64, device=device),
            xp.full((), 0.37371641072487166, dtype=xp.float64, device=device),
            xp.full((), 0.3844116977461438, dtype=xp.float64, device=device),
            xp.full((), 0.39499380687295393, dtype=xp.float64, device=device),
            xp.full((), 0.40546510903945193, dtype=xp.float64, device=device),
            xp.full((), 0.41582789482353383, dtype=xp.float64, device=device),
            xp.full((), 0.426084395834734, dtype=xp.float64, device=device),
            xp.full((), 0.4362367677062056, dtype=xp.float64, device=device),
            xp.full((), 0.4462871016970619, dtype=xp.float64, device=device),
            xp.full((), 0.456237434616602, dtype=xp.float64, device=device),
            xp.full((), 0.46608973015739485, dtype=xp.float64, device=device),
            xp.full((), 0.47584590454978676, dtype=xp.float64, device=device),
            xp.full((), 0.4855078148503432, dtype=xp.float64, device=device),
            xp.full((), 0.4950772652844173, dtype=xp.float64, device=device),
            xp.full((), 0.5045560112762293, dtype=xp.float64, device=device),
            xp.full((), 0.5139457516260683, dtype=xp.float64, device=device),
            xp.full((), 0.5232481426003596, dtype=xp.float64, device=device),
            xp.full((), 0.53246479729783, dtype=xp.float64, device=device),
            xp.full((), 0.5415972820834634, dtype=xp.float64, device=device),
            xp.full((), 0.5506471163519167, dtype=xp.float64, device=device),
            xp.full((), 0.5596157888667103, dtype=xp.float64, device=device),
            xp.full((), 0.5685047357891911, dtype=xp.float64, device=device),
            xp.full((), 0.5773153642198814, dtype=xp.float64, device=device),
            xp.full((), 0.5860490437811823, dtype=xp.float64, device=device),
            xp.full((), 0.5947071080959038, dtype=xp.float64, device=device),
            xp.full((), 0.6032908497500271, dtype=xp.float64, device=device),
            xp.full((), 0.6118015426775647, dtype=xp.float64, device=device),
            xp.full((), 0.6202404104794182, dtype=xp.float64, device=device),
            xp.full((), 0.6286086596551698, dtype=xp.float64, device=device),
            xp.full((), 0.6369074618877882, dtype=xp.float64, device=device),
            xp.full((), 0.6451379604422272, dtype=xp.float64, device=device),
            xp.full((), 0.6533012734679021, dtype=xp.float64, device=device),
            xp.full((), 0.6613984831766526, dtype=xp.float64, device=device),
            xp.full((), 0.6694306537388675, dtype=xp.float64, device=device),
            xp.full((), 0.6773988245230937, dtype=xp.float64, device=device),
            xp.full((), 0.6853040031279882, dtype=xp.float64, device=device),
            xp.full((), 0.6931471805599103, dtype=xp.float64, device=device),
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


def log[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded logarithm function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log_impl(xp, device, x)
    return out


def log_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                lambda ux: (
                    (
                        utils._cast_bool(
                            xp,
                            (ux)
                            < (xp.full((), 8388608, dtype=xp.uint32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ux)
                            >= (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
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
                        lambda ux: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (ux)
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (ux)
                                    >= (
                                        xp.full(
                                            (),
                                            2139095040,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                )
                            )
                        ),
                        cond_0_1,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            tmp: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: as_special(xp, device, x),
                                tmp,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1, lambda tmp: tmp, out, ..., tmp=tmp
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

                n: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                n = utils._apply_where_with_out(
                    xp,
                    cond_0,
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
                    cond_0,
                    lambda ux, n: (ux) << (xp.astype(n, xp.uint32)),
                    ux,
                    ...,
                    ux=ux,
                    n=n,
                )
                ux = utils._apply_where_with_out(
                    xp,
                    cond_0,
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

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ux: utils._cast_bool(
                    xp,
                    (ux) == (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full((), 0, dtype=xp.float32, device=device),
                        out,
                        ...,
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
                            return xp.full((), 0, dtype=xp.float32, device=device)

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
        j: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond,
            lambda m: (
                ((m) + (xp.full((), 65536, dtype=xp.uint32, device=device)))
                >> (xp.full((), 17, dtype=xp.uint32, device=device))
            ),
            j,
            ...,
            m=m,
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
        tz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tz = utils._apply_where_with_out(
            xp,
            cond,
            lambda m: utils._view_uint64_as_float64(
                xp,
                (
                    (xp.astype(m, xp.uint64))
                    | (xp.full((), 8581545984, dtype=xp.uint64, device=device))
                )
                << (xp.full((), 29, dtype=xp.uint64, device=device)),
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
                                    0.6931471805599453,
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
                                (), 1.0000000014444432, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (z2)
                    * (
                        (
                            xp.full(
                                (), -0.5000150201101822, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    (),
                                    0.3332912677830366,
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
                        0.00000000022572521629626863,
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
                f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda z2, z: (
                        (z2)
                        * (
                            (
                                (xp.full((), -0.5, dtype=xp.float64, device=device))
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            (),
                                            0.3333333333337377,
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
                                                -0.25000000000064687,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    (),
                                                    0.1999999917184808,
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
                                                        -0.16666665689564816,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            0.14291141156288886,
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
                                                        -0.12505426680916787,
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
                    z2=z2,
                    z=z,
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x: utils._cast_bool(
                            xp,
                            (
                                xp.abs(
                                    (x)
                                    - (xp.full((), 1, dtype=xp.float32, device=device))
                                )
                            )
                            < (
                                xp.full(
                                    (), 0.0009765625, dtype=xp.float32, device=device
                                )
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda z, f: xp.astype((z) + (f), xp.float32),
                                out,
                                ...,
                                z=z,
                                f=f,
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

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda f, e: (
                        (f)
                        - (
                            (
                                xp.full(
                                    (),
                                    0.0000000000000018641886737243033,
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
                    xp, cond_0_0_1, lambda f, z: (f) + (z), f, ..., f=f, z=z
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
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
                                    -0.000000000000035,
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
                    cond_0_0_1,
                    lambda e: (
                        (xp.astype(e, xp.float64))
                        * (
                            xp.full(
                                (), 0.6931471805599472, dtype=xp.float64, device=device
                            )
                        )
                    ),
                    el,
                    ...,
                    e=e,
                )
                r = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda el, f: (el) + (f), r, ..., el=el, f=f
                )
                ub = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
                )
                tz = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda r: r, tz, ..., r=r
                )
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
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
                        cond_0_1_0_1,
                        ...,
                        tz=tz,
                    )
                    if xp.any(cond_0_1_0_1):
                        dr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        dr = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda el, r, f: ((el) - (r)) + (f),
                            dr,
                            ...,
                            el=el,
                            r=r,
                            f=f,
                        )
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda r, dr: (
                                (r)
                                + (
                                    (dr)
                                    * (xp.full((), 64, dtype=xp.float64, device=device))
                                )
                            ),
                            r,
                            ...,
                            r=r,
                            dr=dr,
                        )
                        ub = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda r: xp.astype(r, xp.float32),
                            ub,
                            ...,
                            r=r,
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
