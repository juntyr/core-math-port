# Correctly-rounded inverse hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanh/atanhf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atanh"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[154]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9922480620443821, dtype=xp.float64, device=device),
                xp.full(shape, 0.9770992361009121, dtype=xp.float64, device=device),
                xp.full(shape, 0.9624060150235891, dtype=xp.float64, device=device),
                xp.full(shape, 0.9481481481343508, dtype=xp.float64, device=device),
                xp.full(shape, 0.9343065693974495, dtype=xp.float64, device=device),
                xp.full(shape, 0.9208633098751307, dtype=xp.float64, device=device),
                xp.full(shape, 0.9078014176338911, dtype=xp.float64, device=device),
                xp.full(shape, 0.8951048944145441, dtype=xp.float64, device=device),
                xp.full(shape, 0.8827586211264133, dtype=xp.float64, device=device),
                xp.full(shape, 0.8707483001053333, dtype=xp.float64, device=device),
                xp.full(shape, 0.8590604029595852, dtype=xp.float64, device=device),
                xp.full(shape, 0.8476821184158325, dtype=xp.float64, device=device),
                xp.full(shape, 0.8366013076156378, dtype=xp.float64, device=device),
                xp.full(shape, 0.8258064519613981, dtype=xp.float64, device=device),
                xp.full(shape, 0.815286623314023, dtype=xp.float64, device=device),
                xp.full(shape, 0.8050314467400312, dtype=xp.float64, device=device),
                xp.full(shape, 0.7950310558080673, dtype=xp.float64, device=device),
                xp.full(shape, 0.78527607396245, dtype=xp.float64, device=device),
                xp.full(shape, 0.7757575754076242, dtype=xp.float64, device=device),
                xp.full(shape, 0.7664670664817095, dtype=xp.float64, device=device),
                xp.full(shape, 0.757396450266242, dtype=xp.float64, device=device),
                xp.full(shape, 0.7485380116850138, dtype=xp.float64, device=device),
                xp.full(shape, 0.7398843932896852, dtype=xp.float64, device=device),
                xp.full(shape, 0.7314285710453987, dtype=xp.float64, device=device),
                xp.full(shape, 0.7231638412922621, dtype=xp.float64, device=device),
                xp.full(shape, 0.7150837983936071, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071823198348284, dtype=xp.float64, device=device),
                xp.full(shape, 0.6994535513222218, dtype=xp.float64, device=device),
                xp.full(shape, 0.6918918918818235, dtype=xp.float64, device=device),
                xp.full(shape, 0.6844919789582491, dtype=xp.float64, device=device),
                xp.full(shape, 0.677248677238822, dtype=xp.float64, device=device),
                xp.full(shape, 0.6701570674777031, dtype=xp.float64, device=device),
                xp.full(shape, 0.6632124353200197, dtype=xp.float64, device=device),
                xp.full(shape, 0.6564102564007044, dtype=xp.float64, device=device),
                xp.full(shape, 0.6497461926192045, dtype=xp.float64, device=device),
                xp.full(shape, 0.6432160809636116, dtype=xp.float64, device=device),
                xp.full(shape, 0.6368159204721451, dtype=xp.float64, device=device),
                xp.full(shape, 0.6305418722331524, dtype=xp.float64, device=device),
                xp.full(shape, 0.6243902444839478, dtype=xp.float64, device=device),
                xp.full(shape, 0.6183574870228767, dtype=xp.float64, device=device),
                xp.full(shape, 0.6124401912093163, dtype=xp.float64, device=device),
                xp.full(shape, 0.606635071337223, dtype=xp.float64, device=device),
                xp.full(shape, 0.6009389664977789, dtype=xp.float64, device=device),
                xp.full(shape, 0.5953488368541002, dtype=xp.float64, device=device),
                xp.full(shape, 0.5898617506027222, dtype=xp.float64, device=device),
                xp.full(shape, 0.5844748858362436, dtype=xp.float64, device=device),
                xp.full(shape, 0.5791855212301016, dtype=xp.float64, device=device),
                xp.full(shape, 0.5739910323172808, dtype=xp.float64, device=device),
                xp.full(shape, 0.5688888896256685, dtype=xp.float64, device=device),
                xp.full(shape, 0.5638766512274742, dtype=xp.float64, device=device),
                xp.full(shape, 0.5589519646018744, dtype=xp.float64, device=device),
                xp.full(shape, 0.5541125535964966, dtype=xp.float64, device=device),
                xp.full(shape, 0.5493562240153551, dtype=xp.float64, device=device),
                xp.full(shape, 0.5446808505803347, dtype=xp.float64, device=device),
                xp.full(shape, 0.5400843881070614, dtype=xp.float64, device=device),
                xp.full(shape, 0.5355648528784513, dtype=xp.float64, device=device),
                xp.full(shape, 0.5311203319579363, dtype=xp.float64, device=device),
                xp.full(shape, 0.5267489720135927, dtype=xp.float64, device=device),
                xp.full(shape, 0.5224489793181419, dtype=xp.float64, device=device),
                xp.full(shape, 0.5182186234742403, dtype=xp.float64, device=device),
                xp.full(shape, 0.5140562243759632, dtype=xp.float64, device=device),
                xp.full(shape, 0.5099601596593857, dtype=xp.float64, device=device),
                xp.full(shape, 0.5059288535267115, dtype=xp.float64, device=device),
                xp.full(shape, 0.5019607841968536, dtype=xp.float64, device=device),
                xp.full(shape, 0.0038910702064755593, dtype=xp.float64, device=device),
                xp.full(shape, 0.011583529917253579, dtype=xp.float64, device=device),
                xp.full(shape, 0.01915943215834426, dtype=xp.float64, device=device),
                xp.full(shape, 0.0266222572666821, dtype=xp.float64, device=device),
                xp.full(shape, 0.033975330925150045, dtype=xp.float64, device=device),
                xp.full(shape, 0.041221834321774946, dtype=xp.float64, device=device),
                xp.full(shape, 0.04836481367310897, dtype=xp.float64, device=device),
                xp.full(shape, 0.05540718355577081, dtype=xp.float64, device=device),
                xp.full(shape, 0.06235173900309606, dtype=xp.float64, device=device),
                xp.full(shape, 0.0692011609784502, dtype=xp.float64, device=device),
                xp.full(shape, 0.07595802085284992, dtype=xp.float64, device=device),
                xp.full(shape, 0.08262478691331487, dtype=xp.float64, device=device),
                xp.full(shape, 0.08920382848175064, dtype=xp.float64, device=device),
                xp.full(shape, 0.09569742628881196, dtype=xp.float64, device=device),
                xp.full(shape, 0.10210777126004227, dtype=xp.float64, device=device),
                xp.full(shape, 0.1084369690266159, dtype=xp.float64, device=device),
                xp.full(shape, 0.11468705059063057, dtype=xp.float64, device=device),
                xp.full(shape, 0.12085996822529385, dtype=xp.float64, device=device),
                xp.full(shape, 0.1269576052160364, dtype=xp.float64, device=device),
                xp.full(shape, 0.1329817738483913, dtype=xp.float64, device=device),
                xp.full(shape, 0.13893422513065432, dtype=xp.float64, device=device),
                xp.full(shape, 0.14481664629879729, dtype=xp.float64, device=device),
                xp.full(shape, 0.15063066513628579, dtype=xp.float64, device=device),
                xp.full(shape, 0.15637785526388293, dtype=xp.float64, device=device),
                xp.full(shape, 0.16205973468362792, dtype=xp.float64, device=device),
                xp.full(shape, 0.1676777713025389, dtype=xp.float64, device=device),
                xp.full(shape, 0.17323338410238578, dtype=xp.float64, device=device),
                xp.full(shape, 0.17872794488290744, dtype=xp.float64, device=device),
                xp.full(shape, 0.18416278058662977, dtype=xp.float64, device=device),
                xp.full(shape, 0.1895391762128262, dtype=xp.float64, device=device),
                xp.full(shape, 0.19485837557728855, dtype=xp.float64, device=device),
                xp.full(shape, 0.20012158250006382, dtype=xp.float64, device=device),
                xp.full(shape, 0.20532996242715057, dtype=xp.float64, device=device),
                xp.full(shape, 0.21048464732934077, dtype=xp.float64, device=device),
                xp.full(shape, 0.21558673262018843, dtype=xp.float64, device=device),
                xp.full(shape, 0.22063727996588015, dtype=xp.float64, device=device),
                xp.full(shape, 0.22563732201152162, dtype=xp.float64, device=device),
                xp.full(shape, 0.23058785731370252, dtype=xp.float64, device=device),
                xp.full(shape, 0.23548985714373422, dtype=xp.float64, device=device),
                xp.full(shape, 0.2403442654004717, dtype=xp.float64, device=device),
                xp.full(shape, 0.24515199416811606, dtype=xp.float64, device=device),
                xp.full(shape, 0.24991393457449784, dtype=xp.float64, device=device),
                xp.full(shape, 0.25463095142604886, dtype=xp.float64, device=device),
                xp.full(shape, 0.2593038824023371, dtype=xp.float64, device=device),
                xp.full(shape, 0.2639335452760825, dtype=xp.float64, device=device),
                xp.full(shape, 0.26852073295571777, dtype=xp.float64, device=device),
                xp.full(shape, 0.2730662180496442, dtype=xp.float64, device=device),
                xp.full(shape, 0.2775707529626195, dtype=xp.float64, device=device),
                xp.full(shape, 0.2820350684948413, dtype=xp.float64, device=device),
                xp.full(shape, 0.28645987745028084, dtype=xp.float64, device=device),
                xp.full(shape, 0.29084587023204084, dtype=xp.float64, device=device),
                xp.full(shape, 0.29519372376674946, dtype=xp.float64, device=device),
                xp.full(shape, 0.29950409405906614, dtype=xp.float64, device=device),
                xp.full(shape, 0.3037776255561043, dtype=xp.float64, device=device),
                xp.full(shape, 0.3080149386805166, dtype=xp.float64, device=device),
                xp.full(shape, 0.31221664463895504, dtype=xp.float64, device=device),
                xp.full(shape, 0.31638333477824293, dtype=xp.float64, device=device),
                xp.full(shape, 0.32051558893193816, dtype=xp.float64, device=device),
                xp.full(shape, 0.3246139735744894, dtype=xp.float64, device=device),
                xp.full(shape, 0.32867903636145596, dtype=xp.float64, device=device),
                xp.full(shape, 0.3327113167818623, dtype=xp.float64, device=device),
                xp.full(shape, 0.33671133731504505, dtype=xp.float64, device=device),
                xp.full(shape, 0.34067961262950625, dtype=xp.float64, device=device),
                xp.full(shape, 0.3446166407358198, dtype=xp.float64, device=device),
                xp.full(shape, 0.34657359016697264, dtype=xp.float64, device=device),
                xp.full(shape, 0.6931471804469453, dtype=xp.float64, device=device),
                xp.full(shape, 1.039720770726918, dtype=xp.float64, device=device),
                xp.full(shape, 1.3862943610068905, dtype=xp.float64, device=device),
                xp.full(shape, 1.7328679512868632, dtype=xp.float64, device=device),
                xp.full(shape, 2.079441541566836, dtype=xp.float64, device=device),
                xp.full(shape, 2.4260151318468086, dtype=xp.float64, device=device),
                xp.full(shape, 2.7725887221267813, dtype=xp.float64, device=device),
                xp.full(shape, 3.119162312406754, dtype=xp.float64, device=device),
                xp.full(shape, 3.4657359026867267, dtype=xp.float64, device=device),
                xp.full(shape, 3.8123094929666994, dtype=xp.float64, device=device),
                xp.full(shape, 4.158883083246672, dtype=xp.float64, device=device),
                xp.full(shape, 4.505456673526645, dtype=xp.float64, device=device),
                xp.full(shape, 4.8520302638066175, dtype=xp.float64, device=device),
                xp.full(shape, 5.19860385408659, dtype=xp.float64, device=device),
                xp.full(shape, 5.545177444366563, dtype=xp.float64, device=device),
                xp.full(shape, 5.891751034646535, dtype=xp.float64, device=device),
                xp.full(shape, 6.238324624926507, dtype=xp.float64, device=device),
                xp.full(shape, 6.58489821520648, dtype=xp.float64, device=device),
                xp.full(shape, 6.931471805486453, dtype=xp.float64, device=device),
                xp.full(shape, 7.2780453957664255, dtype=xp.float64, device=device),
                xp.full(shape, 7.624618986046398, dtype=xp.float64, device=device),
                xp.full(shape, 7.971192576326371, dtype=xp.float64, device=device),
                xp.full(shape, 8.317766166606344, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def as_special[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (_utils._view_float32_as_uint32(xp, t)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
    )
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) == (xp.full(shape, 2130706432, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: (
                    (x) / (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, float("nan"), dtype=xp.float32, device=device),
            out,
            ...,
            shape=shape,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out


def atanh[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded inverse hyperbolic tangent function for binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = atanh_impl(xp, shape, device, x)
    return out


def atanh_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ux: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = _utils._view_float32_as_uint32(xp, t)
    ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (ux) << (xp.full(shape, 1, dtype=xp.uint32, device=device))
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: (
                (
                    _utils._cast_bool(
                        xp,
                        (ax)
                        < (xp.full(shape, 2049966080, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (ax)
                        >= (xp.full(shape, 2130706432, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    >= (xp.full(shape, 2130706432, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0):
                impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                impure = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x: as_special(xp, shape, device, x),
                    impure,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, impure: impure,
                    out,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) < (xp.full(shape, 1936799556, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, x: _utils.mul_add_float32(
                        xp,
                        x,
                        xp.full(shape, 2.9802322e-8, dtype=xp.float32, device=device),
                        x,
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: xp.astype(x, xp.float64),
                    z,
                    ...,
                    shape=shape,
                    x=x,
                )
                z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, z: (z) * (z),
                    z2,
                    ...,
                    shape=shape,
                    z=z,
                )
                z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, z2: (z2) * (z2),
                    z4,
                    ...,
                    shape=shape,
                    z2=z2,
                )
                r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                r = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, z2, z4: (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.33333333333333076,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        shape,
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
                                        shape,
                                        0.14285692689117752,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            shape,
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
                    shape=shape,
                    z2=z2,
                    z4=z4,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, z, z2, r: xp.astype(
                        (z) + (((z) * (z2)) * (r)), xp.float32
                    ),
                    out,
                    ...,
                    shape=shape,
                    z=z,
                    z2=z2,
                    r=r,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        sgn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sgn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                xp.astype(
                    (ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                    xp.uint64,
                ),
            ),
            sgn,
            ...,
            shape=shape,
            ux=ux,
        )
        e: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: (
                (ax) >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
            ),
            e,
            ...,
            shape=shape,
            ax=ax,
        )
        md: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        md = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux, e: (
                (
                    ((ux) << (xp.full(shape, 8, dtype=xp.uint32, device=device)))
                    | (xp.full(shape, 2147483648, dtype=xp.uint32, device=device))
                )
                >> ((xp.full(shape, 126, dtype=xp.uint32, device=device)) - (e))
            ),
            md,
            ...,
            shape=shape,
            ux=ux,
            e=e,
        )
        mn: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        mn = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, md: -(md), mn, ..., shape=shape, md=md
        )
        nz: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        nz = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mn: (
                (xp.astype(_utils.count_leading_zeros_uint32(xp, mn), xp.int32))
                + (xp.full(shape, 1, dtype=xp.int32, device=device))
            ),
            nz,
            ...,
            shape=shape,
            mn=mn,
        )
        mn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mn, nz: (mn) << (xp.astype(nz, xp.uint32)),
            mn,
            ...,
            shape=shape,
            mn=mn,
            nz=nz,
        )
        jn: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        jn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mn: (
                (mn) >> (xp.full(shape, 26, dtype=xp.uint32, device=device))
            ),
            jn,
            ...,
            shape=shape,
            mn=mn,
        )
        jd: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        jd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, md: (
                (md) >> (xp.full(shape, 26, dtype=xp.uint32, device=device))
            ),
            jd,
            ...,
            shape=shape,
            md=md,
        )
        tn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mn: _utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    (
                        (xp.astype(mn, xp.int64))
                        << (xp.full(shape, 20, dtype=xp.int64, device=device))
                    )
                    | (
                        xp.full(
                            shape, 4607182418800017408, dtype=xp.int64, device=device
                        )
                    ),
                    xp.uint64,
                ),
            ),
            tn,
            ...,
            shape=shape,
            mn=mn,
        )
        td: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        td = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, md: _utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    (
                        (xp.astype(md, xp.int64))
                        << (xp.full(shape, 20, dtype=xp.int64, device=device))
                    )
                    | (
                        xp.full(
                            shape, 4607182418800017408, dtype=xp.int64, device=device
                        )
                    ),
                    xp.uint64,
                ),
            ),
            td,
            ...,
            shape=shape,
            md=md,
        )
        zn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tn, jn: (
                (
                    (tn)
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            + (xp.astype(jn, xp.uint64)),
                        )
                    )
                )
                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
            ),
            zn,
            ...,
            shape=shape,
            tn=tn,
            jn=jn,
        )
        zd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, td, jd: (
                (
                    (td)
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            + (xp.astype(jd, xp.uint64)),
                        )
                    )
                )
                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
            ),
            zd,
            ...,
            shape=shape,
            td=td,
            jd=jd,
        )
        zn2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zn2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zn: (zn) * (zn),
            zn2,
            ...,
            shape=shape,
            zn=zn,
        )
        zd2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zd2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zd: (zd) * (zd),
            zd2,
            ...,
            shape=shape,
            zd=zd,
        )
        rn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jn, nz, zn, zn2: (
                (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 66, dtype=xp.uint64, device=device))
                                + (xp.astype(jn, xp.uint64)),
                            )
                        )
                        - (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 130, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (nz)
                                        - (
                                            xp.full(
                                                shape, 1, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    )
                    + (
                        (zn)
                        * (
                            xp.full(
                                shape,
                                0.4999999998193859,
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
                                shape,
                                -0.2500075119752796,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (zn)
                            * (
                                xp.full(
                                    shape,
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
            shape=shape,
            jn=jn,
            nz=nz,
            zn=zn,
            zn2=zn2,
        )
        rd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jd, zd, zd2: (
                (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 66, dtype=xp.uint64, device=device))
                            + (xp.astype(jd, xp.uint64)),
                        )
                    )
                    + (
                        (zd)
                        * (
                            xp.full(
                                shape,
                                0.4999999998193859,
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
                                shape,
                                -0.2500075119752796,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (zd)
                            * (
                                xp.full(
                                    shape,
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
            shape=shape,
            jd=jd,
            zd=zd,
            zd2=zd2,
        )
        r_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sgn, rd, rn: (sgn) * ((rd) - (rn)),
            r_0,
            ...,
            shape=shape,
            sgn=sgn,
            rd=rd,
            rn=rn,
        )
        ub: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_0: xp.astype(r_0, xp.float32),
            ub,
            ...,
            shape=shape,
            r_0=r_0,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_0, sgn: xp.astype(
                (r_0)
                + ((sgn) * (xp.full(shape, 2.26e-10, dtype=xp.float64, device=device))),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r_0=r_0,
            sgn=sgn,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub, lb: _utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2_3):
            zn4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            zn4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, zn2: (zn2) * (zn2),
                zn4,
                ...,
                shape=shape,
                zn2=zn2,
            )
            zd4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            zd4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, zd2: (zd2) * (zd2),
                zd4,
                ...,
                shape=shape,
                zd2=zd2,
            )
            fn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fn = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, zn, zn2, zn4: (
                    (zn)
                    * (
                        (
                            (
                                (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                                + (
                                    (zn)
                                    * (
                                        xp.full(
                                            shape,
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
                                            shape,
                                            0.16666666666666946,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (zn)
                                        * (
                                            xp.full(
                                                shape,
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
                                            shape,
                                            0.0999999997586265,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (zn)
                                        * (
                                            xp.full(
                                                shape,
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
                                            shape,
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
                shape=shape,
                zn=zn,
                zn2=zn2,
                zn4=zn4,
            )
            fn = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, fn, nz: (
                    (fn)
                    + (
                        (
                            xp.full(
                                shape,
                                9.320943368621517e-16,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(nz, xp.float64))
                    )
                ),
                fn,
                ...,
                shape=shape,
                fn=fn,
                nz=nz,
            )
            fn = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, fn, jn: (
                    (fn)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 66, dtype=xp.uint64, device=device))
                            + (xp.astype(jn, xp.uint64)),
                        )
                    )
                ),
                fn,
                ...,
                shape=shape,
                fn=fn,
                jn=jn,
            )
            en: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            en = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, nz: (
                    (xp.astype(nz, xp.float64))
                    * (
                        xp.full(
                            shape, 0.3465735902799736, dtype=xp.float64, device=device
                        )
                    )
                ),
                en,
                ...,
                shape=shape,
                nz=nz,
            )
            fd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fd = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, zd, zd2, zd4: (
                    (zd)
                    * (
                        (
                            (
                                (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                                + (
                                    (zd)
                                    * (
                                        xp.full(
                                            shape,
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
                                            shape,
                                            0.16666666666666946,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (zd)
                                        * (
                                            xp.full(
                                                shape,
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
                                            shape,
                                            0.0999999997586265,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (zd)
                                        * (
                                            xp.full(
                                                shape,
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
                                            shape,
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
                shape=shape,
                zd=zd,
                zd2=zd2,
                zd4=zd4,
            )
            fd = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, fd, jd: (
                    (fd)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 66, dtype=xp.uint64, device=device))
                            + (xp.astype(jd, xp.uint64)),
                        )
                    )
                ),
                fd,
                ...,
                shape=shape,
                fd=fd,
                jd=jd,
            )
            r_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, fd, fn, en: ((fd) - (fn)) + (en),
                r_0,
                ...,
                shape=shape,
                fd=fd,
                fn=fn,
                en=en,
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, sgn, r_0: xp.astype((sgn) * (r_0), xp.float32),
                ub,
                ...,
                shape=shape,
                sgn=sgn,
                r_0=r_0,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
