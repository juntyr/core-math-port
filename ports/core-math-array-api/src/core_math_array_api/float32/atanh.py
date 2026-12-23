# Correctly-rounded inverse hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanh/atanhf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1_2_3: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[2]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), -1, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.9922480620443821, dtype=xp.float64, device=device),
            xp.full((), 0.9770992361009121, dtype=xp.float64, device=device),
            xp.full((), 0.9624060150235891, dtype=xp.float64, device=device),
            xp.full((), 0.9481481481343508, dtype=xp.float64, device=device),
            xp.full((), 0.9343065693974495, dtype=xp.float64, device=device),
            xp.full((), 0.9208633098751307, dtype=xp.float64, device=device),
            xp.full((), 0.9078014176338911, dtype=xp.float64, device=device),
            xp.full((), 0.8951048944145441, dtype=xp.float64, device=device),
            xp.full((), 0.8827586211264133, dtype=xp.float64, device=device),
            xp.full((), 0.8707483001053333, dtype=xp.float64, device=device),
            xp.full((), 0.8590604029595852, dtype=xp.float64, device=device),
            xp.full((), 0.8476821184158325, dtype=xp.float64, device=device),
            xp.full((), 0.8366013076156378, dtype=xp.float64, device=device),
            xp.full((), 0.8258064519613981, dtype=xp.float64, device=device),
            xp.full((), 0.815286623314023, dtype=xp.float64, device=device),
            xp.full((), 0.8050314467400312, dtype=xp.float64, device=device),
            xp.full((), 0.7950310558080673, dtype=xp.float64, device=device),
            xp.full((), 0.78527607396245, dtype=xp.float64, device=device),
            xp.full((), 0.7757575754076242, dtype=xp.float64, device=device),
            xp.full((), 0.7664670664817095, dtype=xp.float64, device=device),
            xp.full((), 0.757396450266242, dtype=xp.float64, device=device),
            xp.full((), 0.7485380116850138, dtype=xp.float64, device=device),
            xp.full((), 0.7398843932896852, dtype=xp.float64, device=device),
            xp.full((), 0.7314285710453987, dtype=xp.float64, device=device),
            xp.full((), 0.7231638412922621, dtype=xp.float64, device=device),
            xp.full((), 0.7150837983936071, dtype=xp.float64, device=device),
            xp.full((), 0.7071823198348284, dtype=xp.float64, device=device),
            xp.full((), 0.6994535513222218, dtype=xp.float64, device=device),
            xp.full((), 0.6918918918818235, dtype=xp.float64, device=device),
            xp.full((), 0.6844919789582491, dtype=xp.float64, device=device),
            xp.full((), 0.677248677238822, dtype=xp.float64, device=device),
            xp.full((), 0.6701570674777031, dtype=xp.float64, device=device),
            xp.full((), 0.6632124353200197, dtype=xp.float64, device=device),
            xp.full((), 0.6564102564007044, dtype=xp.float64, device=device),
            xp.full((), 0.6497461926192045, dtype=xp.float64, device=device),
            xp.full((), 0.6432160809636116, dtype=xp.float64, device=device),
            xp.full((), 0.6368159204721451, dtype=xp.float64, device=device),
            xp.full((), 0.6305418722331524, dtype=xp.float64, device=device),
            xp.full((), 0.6243902444839478, dtype=xp.float64, device=device),
            xp.full((), 0.6183574870228767, dtype=xp.float64, device=device),
            xp.full((), 0.6124401912093163, dtype=xp.float64, device=device),
            xp.full((), 0.606635071337223, dtype=xp.float64, device=device),
            xp.full((), 0.6009389664977789, dtype=xp.float64, device=device),
            xp.full((), 0.5953488368541002, dtype=xp.float64, device=device),
            xp.full((), 0.5898617506027222, dtype=xp.float64, device=device),
            xp.full((), 0.5844748858362436, dtype=xp.float64, device=device),
            xp.full((), 0.5791855212301016, dtype=xp.float64, device=device),
            xp.full((), 0.5739910323172808, dtype=xp.float64, device=device),
            xp.full((), 0.5688888896256685, dtype=xp.float64, device=device),
            xp.full((), 0.5638766512274742, dtype=xp.float64, device=device),
            xp.full((), 0.5589519646018744, dtype=xp.float64, device=device),
            xp.full((), 0.5541125535964966, dtype=xp.float64, device=device),
            xp.full((), 0.5493562240153551, dtype=xp.float64, device=device),
            xp.full((), 0.5446808505803347, dtype=xp.float64, device=device),
            xp.full((), 0.5400843881070614, dtype=xp.float64, device=device),
            xp.full((), 0.5355648528784513, dtype=xp.float64, device=device),
            xp.full((), 0.5311203319579363, dtype=xp.float64, device=device),
            xp.full((), 0.5267489720135927, dtype=xp.float64, device=device),
            xp.full((), 0.5224489793181419, dtype=xp.float64, device=device),
            xp.full((), 0.5182186234742403, dtype=xp.float64, device=device),
            xp.full((), 0.5140562243759632, dtype=xp.float64, device=device),
            xp.full((), 0.5099601596593857, dtype=xp.float64, device=device),
            xp.full((), 0.5059288535267115, dtype=xp.float64, device=device),
            xp.full((), 0.5019607841968536, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.0038910702064755593, dtype=xp.float64, device=device),
            xp.full((), 0.011583529917253579, dtype=xp.float64, device=device),
            xp.full((), 0.01915943215834426, dtype=xp.float64, device=device),
            xp.full((), 0.0266222572666821, dtype=xp.float64, device=device),
            xp.full((), 0.033975330925150045, dtype=xp.float64, device=device),
            xp.full((), 0.041221834321774946, dtype=xp.float64, device=device),
            xp.full((), 0.04836481367310897, dtype=xp.float64, device=device),
            xp.full((), 0.05540718355577081, dtype=xp.float64, device=device),
            xp.full((), 0.06235173900309606, dtype=xp.float64, device=device),
            xp.full((), 0.0692011609784502, dtype=xp.float64, device=device),
            xp.full((), 0.07595802085284992, dtype=xp.float64, device=device),
            xp.full((), 0.08262478691331487, dtype=xp.float64, device=device),
            xp.full((), 0.08920382848175064, dtype=xp.float64, device=device),
            xp.full((), 0.09569742628881196, dtype=xp.float64, device=device),
            xp.full((), 0.10210777126004227, dtype=xp.float64, device=device),
            xp.full((), 0.1084369690266159, dtype=xp.float64, device=device),
            xp.full((), 0.11468705059063057, dtype=xp.float64, device=device),
            xp.full((), 0.12085996822529385, dtype=xp.float64, device=device),
            xp.full((), 0.1269576052160364, dtype=xp.float64, device=device),
            xp.full((), 0.1329817738483913, dtype=xp.float64, device=device),
            xp.full((), 0.13893422513065432, dtype=xp.float64, device=device),
            xp.full((), 0.14481664629879729, dtype=xp.float64, device=device),
            xp.full((), 0.15063066513628579, dtype=xp.float64, device=device),
            xp.full((), 0.15637785526388293, dtype=xp.float64, device=device),
            xp.full((), 0.16205973468362792, dtype=xp.float64, device=device),
            xp.full((), 0.1676777713025389, dtype=xp.float64, device=device),
            xp.full((), 0.17323338410238578, dtype=xp.float64, device=device),
            xp.full((), 0.17872794488290744, dtype=xp.float64, device=device),
            xp.full((), 0.18416278058662977, dtype=xp.float64, device=device),
            xp.full((), 0.1895391762128262, dtype=xp.float64, device=device),
            xp.full((), 0.19485837557728855, dtype=xp.float64, device=device),
            xp.full((), 0.20012158250006382, dtype=xp.float64, device=device),
            xp.full((), 0.20532996242715057, dtype=xp.float64, device=device),
            xp.full((), 0.21048464732934077, dtype=xp.float64, device=device),
            xp.full((), 0.21558673262018843, dtype=xp.float64, device=device),
            xp.full((), 0.22063727996588015, dtype=xp.float64, device=device),
            xp.full((), 0.22563732201152162, dtype=xp.float64, device=device),
            xp.full((), 0.23058785731370252, dtype=xp.float64, device=device),
            xp.full((), 0.23548985714373422, dtype=xp.float64, device=device),
            xp.full((), 0.2403442654004717, dtype=xp.float64, device=device),
            xp.full((), 0.24515199416811606, dtype=xp.float64, device=device),
            xp.full((), 0.24991393457449784, dtype=xp.float64, device=device),
            xp.full((), 0.25463095142604886, dtype=xp.float64, device=device),
            xp.full((), 0.2593038824023371, dtype=xp.float64, device=device),
            xp.full((), 0.2639335452760825, dtype=xp.float64, device=device),
            xp.full((), 0.26852073295571777, dtype=xp.float64, device=device),
            xp.full((), 0.2730662180496442, dtype=xp.float64, device=device),
            xp.full((), 0.2775707529626195, dtype=xp.float64, device=device),
            xp.full((), 0.2820350684948413, dtype=xp.float64, device=device),
            xp.full((), 0.28645987745028084, dtype=xp.float64, device=device),
            xp.full((), 0.29084587023204084, dtype=xp.float64, device=device),
            xp.full((), 0.29519372376674946, dtype=xp.float64, device=device),
            xp.full((), 0.29950409405906614, dtype=xp.float64, device=device),
            xp.full((), 0.3037776255561043, dtype=xp.float64, device=device),
            xp.full((), 0.3080149386805166, dtype=xp.float64, device=device),
            xp.full((), 0.31221664463895504, dtype=xp.float64, device=device),
            xp.full((), 0.31638333477824293, dtype=xp.float64, device=device),
            xp.full((), 0.32051558893193816, dtype=xp.float64, device=device),
            xp.full((), 0.3246139735744894, dtype=xp.float64, device=device),
            xp.full((), 0.32867903636145596, dtype=xp.float64, device=device),
            xp.full((), 0.3327113167818623, dtype=xp.float64, device=device),
            xp.full((), 0.33671133731504505, dtype=xp.float64, device=device),
            xp.full((), 0.34067961262950625, dtype=xp.float64, device=device),
            xp.full((), 0.3446166407358198, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[24]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.34657359016697264, dtype=xp.float64, device=device),
            xp.full((), 0.6931471804469453, dtype=xp.float64, device=device),
            xp.full((), 1.039720770726918, dtype=xp.float64, device=device),
            xp.full((), 1.3862943610068905, dtype=xp.float64, device=device),
            xp.full((), 1.7328679512868632, dtype=xp.float64, device=device),
            xp.full((), 2.079441541566836, dtype=xp.float64, device=device),
            xp.full((), 2.4260151318468086, dtype=xp.float64, device=device),
            xp.full((), 2.7725887221267813, dtype=xp.float64, device=device),
            xp.full((), 3.119162312406754, dtype=xp.float64, device=device),
            xp.full((), 3.4657359026867267, dtype=xp.float64, device=device),
            xp.full((), 3.8123094929666994, dtype=xp.float64, device=device),
            xp.full((), 4.158883083246672, dtype=xp.float64, device=device),
            xp.full((), 4.505456673526645, dtype=xp.float64, device=device),
            xp.full((), 4.8520302638066175, dtype=xp.float64, device=device),
            xp.full((), 5.19860385408659, dtype=xp.float64, device=device),
            xp.full((), 5.545177444366563, dtype=xp.float64, device=device),
            xp.full((), 5.891751034646535, dtype=xp.float64, device=device),
            xp.full((), 6.238324624926507, dtype=xp.float64, device=device),
            xp.full((), 6.58489821520648, dtype=xp.float64, device=device),
            xp.full((), 6.931471805486453, dtype=xp.float64, device=device),
            xp.full((), 7.2780453957664255, dtype=xp.float64, device=device),
            xp.full((), 7.624618986046398, dtype=xp.float64, device=device),
            xp.full((), 7.971192576326371, dtype=xp.float64, device=device),
            xp.full((), 8.317766166606344, dtype=xp.float64, device=device),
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
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) << (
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
                lambda ax: utils._cast_bool(
                    xp,
                    (ax) == (xp.full((), 2130706432, dtype=xp.uint32, device=device)),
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
                        lambda x: (
                            (x) / (xp.full((), 0, dtype=xp.float32, device=device))
                        ),
                        out,
                        ...,
                        x=x,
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

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp, (ax) > (xp.full((), 4278190080, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda x: (x) + (x), out, ..., x=x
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


def atanh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded inverse hyperbolic tangent function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = atanh_impl(xp, device, x)
    return out


def atanh_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                lambda ax: (
                    (
                        utils._cast_bool(
                            xp,
                            (ax)
                            < (xp.full((), 2049966080, dtype=xp.uint32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ax)
                            >= (
                                xp.full((), 2130706432, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            >= (
                                xp.full((), 2130706432, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        ax=ax,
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

                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            < (xp.full((), 1936799556, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        ax=ax,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda cond_0_1_0: cond_0_1_0,
                            cond_0_1_2,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ax: utils._cast_bool(
                                        xp,
                                        (ax)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint32, device=device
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
                                    lambda x: utils.mul_add_float32(
                                        xp,
                                        x,
                                        xp.full(
                                            (),
                                            0.000000029802322,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        x,
                                    ),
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
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda cond_0_1_0: ~(cond_0_1_0),
                            cond_0_1_2_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                        )
                        if xp.any(cond_0_1_2_0):
                            z: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda x: xp.astype(x, xp.float64),
                                z,
                                ...,
                                x=x,
                            )
                            z2: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z2 = utils._apply_where_with_out(
                                xp, cond_0_1_2_0, lambda z: (z) * (z), z2, ..., z=z
                            )
                            z4: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z4 = utils._apply_where_with_out(
                                xp, cond_0_1_2_0, lambda z2: (z2) * (z2), z4, ..., z2=z2
                            )
                            r: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            r = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda z2, z4: (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                0.33333333333333076,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    (),
                                                    0.20000000005949592,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (z4)
                                        * (
                                            (
                                                xp.full(
                                                    (),
                                                    0.14285692689117752,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.11136190102118979,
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
                                z2=z2,
                                z4=z4,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda z, z2, r: xp.astype(
                                        (z) + (((z) * (z2)) * (r)), xp.float32
                                    ),
                                    out,
                                    ...,
                                    z=z,
                                    z2=z2,
                                    r=r,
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

        sgn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond,
            lambda ux: (utils.Constant.eval(xp, device, lut_0_1_2_3))[
                xp.astype(
                    (ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)), xp.uint64
                )
            ],
            sgn,
            ...,
            ux=ux,
        )
        e: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        e = utils._apply_where_with_out(
            xp,
            cond,
            lambda ax: (ax) >> (xp.full((), 24, dtype=xp.uint32, device=device)),
            e,
            ...,
            ax=ax,
        )
        md: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        md = utils._apply_where_with_out(
            xp,
            cond,
            lambda ux, e: (
                (
                    ((ux) << (xp.full((), 8, dtype=xp.uint32, device=device)))
                    | (xp.full((), 2147483648, dtype=xp.uint32, device=device))
                )
                >> ((xp.full((), 126, dtype=xp.uint32, device=device)) - (e))
            ),
            md,
            ...,
            ux=ux,
            e=e,
        )
        mn: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        mn = utils._apply_where_with_out(xp, cond, lambda md: -(md), mn, ..., md=md)
        nz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        nz = utils._apply_where_with_out(
            xp,
            cond,
            lambda mn: (
                (xp.astype(utils.count_leading_zeros_uint32(xp, mn), xp.int32))
                + (xp.full((), 1, dtype=xp.int32, device=device))
            ),
            nz,
            ...,
            mn=mn,
        )
        mn = utils._apply_where_with_out(
            xp,
            cond,
            lambda mn, nz: (mn) << (xp.astype(nz, xp.uint32)),
            mn,
            ...,
            mn=mn,
            nz=nz,
        )
        jn: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        jn = utils._apply_where_with_out(
            xp,
            cond,
            lambda mn: (mn) >> (xp.full((), 26, dtype=xp.uint32, device=device)),
            jn,
            ...,
            mn=mn,
        )
        jd: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        jd = utils._apply_where_with_out(
            xp,
            cond,
            lambda md: (md) >> (xp.full((), 26, dtype=xp.uint32, device=device)),
            jd,
            ...,
            md=md,
        )
        tn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tn = utils._apply_where_with_out(
            xp,
            cond,
            lambda mn: utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    (
                        (xp.astype(mn, xp.int64))
                        << (xp.full((), 20, dtype=xp.int64, device=device))
                    )
                    | (xp.full((), 4607182418800017408, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            tn,
            ...,
            mn=mn,
        )
        td: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        td = utils._apply_where_with_out(
            xp,
            cond,
            lambda md: utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    (
                        (xp.astype(md, xp.int64))
                        << (xp.full((), 20, dtype=xp.int64, device=device))
                    )
                    | (xp.full((), 4607182418800017408, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            td,
            ...,
            md=md,
        )
        zn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zn = utils._apply_where_with_out(
            xp,
            cond,
            lambda tn, jn: (
                (
                    (tn)
                    * ((utils.Constant.eval(xp, device, lut))[xp.astype(jn, xp.uint64)])
                )
                - (xp.full((), 1, dtype=xp.float64, device=device))
            ),
            zn,
            ...,
            tn=tn,
            jn=jn,
        )
        zd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zd = utils._apply_where_with_out(
            xp,
            cond,
            lambda td, jd: (
                (
                    (td)
                    * ((utils.Constant.eval(xp, device, lut))[xp.astype(jd, xp.uint64)])
                )
                - (xp.full((), 1, dtype=xp.float64, device=device))
            ),
            zd,
            ...,
            td=td,
            jd=jd,
        )
        zn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zn2 = utils._apply_where_with_out(
            xp, cond, lambda zn: (zn) * (zn), zn2, ..., zn=zn
        )
        zd2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zd2 = utils._apply_where_with_out(
            xp, cond, lambda zd: (zd) * (zd), zd2, ..., zd=zd
        )
        rn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rn = utils._apply_where_with_out(
            xp,
            cond,
            lambda jn, nz, zn, zn2: (
                (
                    (
                        (
                            (utils.Constant.eval(xp, device, lut_0))[
                                xp.astype(jn, xp.uint64)
                            ]
                        )
                        - (
                            (utils.Constant.eval(xp, device, lut_0_1))[
                                xp.astype(
                                    (nz)
                                    - (xp.full((), 1, dtype=xp.int32, device=device)),
                                    xp.uint64,
                                )
                            ]
                        )
                    )
                    + (
                        (zn)
                        * (
                            xp.full(
                                (), 0.4999999998193859, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (zn2)
                    * (
                        (
                            xp.full(
                                (), -0.2500075119752796, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (zn)
                            * (
                                xp.full(
                                    (),
                                    0.1666756818257912,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            rn,
            ...,
            jn=jn,
            nz=nz,
            zn=zn,
            zn2=zn2,
        )
        rd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rd = utils._apply_where_with_out(
            xp,
            cond,
            lambda jd, zd, zd2: (
                (
                    ((utils.Constant.eval(xp, device, lut_0))[xp.astype(jd, xp.uint64)])
                    + (
                        (zd)
                        * (
                            xp.full(
                                (), 0.4999999998193859, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (zd2)
                    * (
                        (
                            xp.full(
                                (), -0.2500075119752796, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (zd)
                            * (
                                xp.full(
                                    (),
                                    0.1666756818257912,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            rd,
            ...,
            jd=jd,
            zd=zd,
            zd2=zd2,
        )
        r_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda sgn, rd, rn: (sgn) * ((rd) - (rn)),
            r_0,
            ...,
            sgn=sgn,
            rd=rd,
            rn=rn,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp, cond, lambda r_0: xp.astype(r_0, xp.float32), ub, ..., r_0=r_0
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond,
            lambda r_0, sgn: xp.astype(
                (r_0)
                + (
                    (sgn)
                    * (xp.full((), 0.000000000226, dtype=xp.float64, device=device))
                ),
                xp.float32,
            ),
            lb,
            ...,
            r_0=r_0,
            sgn=sgn,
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
                zn4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                zn4 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda zn2: (zn2) * (zn2), zn4, ..., zn2=zn2
                )
                zd4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                zd4 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda zd2: (zd2) * (zd2), zd4, ..., zd2=zd2
                )
                fn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                fn = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda zn, zn2, zn4: (
                        (zn)
                        * (
                            (
                                (
                                    (xp.full((), 0.5, dtype=xp.float64, device=device))
                                    + (
                                        (zn)
                                        * (
                                            xp.full(
                                                (),
                                                -0.2500000000000015,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (zn2)
                                    * (
                                        (
                                            xp.full(
                                                (),
                                                0.16666666666666946,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (zn)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.12499999980249463,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                            + (
                                (zn4)
                                * (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                0.0999999997586265,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (zn)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.08333990646672795,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (zn2)
                                        * (
                                            xp.full(
                                                (),
                                                0.07143514433126309,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    fn,
                    ...,
                    zn=zn,
                    zn2=zn2,
                    zn4=zn4,
                )
                fn = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda fn, nz: (
                        (fn)
                        + (
                            (
                                xp.full(
                                    (),
                                    0.0000000000000009320943368621517,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (xp.astype(nz, xp.float64))
                        )
                    ),
                    fn,
                    ...,
                    fn=fn,
                    nz=nz,
                )
                fn = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda fn, jn: (
                        (fn)
                        + (
                            (utils.Constant.eval(xp, device, lut_0))[
                                xp.astype(jn, xp.uint64)
                            ]
                        )
                    ),
                    fn,
                    ...,
                    fn=fn,
                    jn=jn,
                )
                en: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                en = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda nz: (
                        (xp.astype(nz, xp.float64))
                        * (
                            xp.full(
                                (), 0.3465735902799736, dtype=xp.float64, device=device
                            )
                        )
                    ),
                    en,
                    ...,
                    nz=nz,
                )
                fd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                fd = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda zd, zd2, zd4: (
                        (zd)
                        * (
                            (
                                (
                                    (xp.full((), 0.5, dtype=xp.float64, device=device))
                                    + (
                                        (zd)
                                        * (
                                            xp.full(
                                                (),
                                                -0.2500000000000015,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (zd2)
                                    * (
                                        (
                                            xp.full(
                                                (),
                                                0.16666666666666946,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (zd)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.12499999980249463,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                            + (
                                (zd4)
                                * (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                0.0999999997586265,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (zd)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.08333990646672795,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (zd2)
                                        * (
                                            xp.full(
                                                (),
                                                0.07143514433126309,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    fd,
                    ...,
                    zd=zd,
                    zd2=zd2,
                    zd4=zd4,
                )
                fd = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda fd, jd: (
                        (fd)
                        + (
                            (utils.Constant.eval(xp, device, lut_0))[
                                xp.astype(jd, xp.uint64)
                            ]
                        )
                    ),
                    fd,
                    ...,
                    fd=fd,
                    jd=jd,
                )
                r_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda fd, fn, en: ((fd) - (fn)) + (en),
                    r_0,
                    ...,
                    fd=fd,
                    fn=fn,
                    en=en,
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda sgn, r_0: xp.astype((sgn) * (r_0), xp.float32),
                    ub,
                    ...,
                    sgn=sgn,
                    r_0=r_0,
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
