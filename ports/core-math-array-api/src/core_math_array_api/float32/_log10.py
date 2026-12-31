# Correctly-rounded radix-10 logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log10/log10f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log10"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[16]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 10000000000.0, dtype=xp.float32, device=device),
                xp.full(shape, 10.0, dtype=xp.float32, device=device),
                xp.full(shape, 100.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 1000.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 10000.0, dtype=xp.float32, device=device),
                xp.full(shape, 100000.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 1000000.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 10000000.0, dtype=xp.float32, device=device),
                xp.full(shape, 100000000.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
                xp.full(shape, 1000000000.0, dtype=xp.float32, device=device),
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[130]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9846153855323792, dtype=xp.float64, device=device),
                xp.full(shape, 0.969696968793869, dtype=xp.float64, device=device),
                xp.full(shape, 0.9552238807082176, dtype=xp.float64, device=device),
                xp.full(shape, 0.9411764703691006, dtype=xp.float64, device=device),
                xp.full(shape, 0.9275362323969603, dtype=xp.float64, device=device),
                xp.full(shape, 0.9142857138067484, dtype=xp.float64, device=device),
                xp.full(shape, 0.9014084506779909, dtype=xp.float64, device=device),
                xp.full(shape, 0.8888888880610466, dtype=xp.float64, device=device),
                xp.full(shape, 0.876712329685688, dtype=xp.float64, device=device),
                xp.full(shape, 0.8648648653179407, dtype=xp.float64, device=device),
                xp.full(shape, 0.8533333335071802, dtype=xp.float64, device=device),
                xp.full(shape, 0.8421052638441324, dtype=xp.float64, device=device),
                xp.full(shape, 0.8311688303947449, dtype=xp.float64, device=device),
                xp.full(shape, 0.8205128200352192, dtype=xp.float64, device=device),
                xp.full(shape, 0.8101265821605921, dtype=xp.float64, device=device),
                xp.full(shape, 0.8000000007450581, dtype=xp.float64, device=device),
                xp.full(shape, 0.7901234570890665, dtype=xp.float64, device=device),
                xp.full(shape, 0.7804878056049347, dtype=xp.float64, device=device),
                xp.full(shape, 0.7710843365639448, dtype=xp.float64, device=device),
                xp.full(shape, 0.7619047611951828, dtype=xp.float64, device=device),
                xp.full(shape, 0.7529411762952805, dtype=xp.float64, device=device),
                xp.full(shape, 0.744186045601964, dtype=xp.float64, device=device),
                xp.full(shape, 0.7356321830302477, dtype=xp.float64, device=device),
                xp.full(shape, 0.7272727265954018, dtype=xp.float64, device=device),
                xp.full(shape, 0.7191011235117912, dtype=xp.float64, device=device),
                xp.full(shape, 0.7111111115664244, dtype=xp.float64, device=device),
                xp.full(shape, 0.7032967042177916, dtype=xp.float64, device=device),
                xp.full(shape, 0.6956521738320589, dtype=xp.float64, device=device),
                xp.full(shape, 0.6881720423698425, dtype=xp.float64, device=device),
                xp.full(shape, 0.6808510646224022, dtype=xp.float64, device=device),
                xp.full(shape, 0.673684211447835, dtype=xp.float64, device=device),
                xp.full(shape, 0.666666666045785, dtype=xp.float64, device=device),
                xp.full(shape, 0.6597938146442175, dtype=xp.float64, device=device),
                xp.full(shape, 0.6530612241476774, dtype=xp.float64, device=device),
                xp.full(shape, 0.6464646458625793, dtype=xp.float64, device=device),
                xp.full(shape, 0.6400000005960464, dtype=xp.float64, device=device),
                xp.full(shape, 0.6336633656173944, dtype=xp.float64, device=device),
                xp.full(shape, 0.627450980246067, dtype=xp.float64, device=device),
                xp.full(shape, 0.6213592234998941, dtype=xp.float64, device=device),
                xp.full(shape, 0.615384615957737, dtype=xp.float64, device=device),
                xp.full(shape, 0.6095238104462624, dtype=xp.float64, device=device),
                xp.full(shape, 0.6037735845893621, dtype=xp.float64, device=device),
                xp.full(shape, 0.5981308408081532, dtype=xp.float64, device=device),
                xp.full(shape, 0.5925925932824612, dtype=xp.float64, device=device),
                xp.full(shape, 0.5871559642255306, dtype=xp.float64, device=device),
                xp.full(shape, 0.5818181820213795, dtype=xp.float64, device=device),
                xp.full(shape, 0.5765765774995089, dtype=xp.float64, device=device),
                xp.full(shape, 0.5714285708963871, dtype=xp.float64, device=device),
                xp.full(shape, 0.5663716811686754, dtype=xp.float64, device=device),
                xp.full(shape, 0.5614035092294216, dtype=xp.float64, device=device),
                xp.full(shape, 0.5565217398107052, dtype=xp.float64, device=device),
                xp.full(shape, 0.551724137738347, dtype=xp.float64, device=device),
                xp.full(shape, 0.5470085479319096, dtype=xp.float64, device=device),
                xp.full(shape, 0.5423728805035353, dtype=xp.float64, device=device),
                xp.full(shape, 0.5378151256591082, dtype=xp.float64, device=device),
                xp.full(shape, 0.533333333209157, dtype=xp.float64, device=device),
                xp.full(shape, 0.5289256200194359, dtype=xp.float64, device=device),
                xp.full(shape, 0.5245901644229889, dtype=xp.float64, device=device),
                xp.full(shape, 0.5203252024948597, dtype=xp.float64, device=device),
                xp.full(shape, 0.5161290317773819, dtype=xp.float64, device=device),
                xp.full(shape, 0.5120000001043081, dtype=xp.float64, device=device),
                xp.full(shape, 0.5079365074634552, dtype=xp.float64, device=device),
                xp.full(shape, 0.5039370078593493, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5987211554602254e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.006733382254484161, dtype=xp.float64, device=device),
                xp.full(shape, 0.01336396196243377, dtype=xp.float64, device=device),
                xp.full(shape, 0.019894828666364744, dtype=xp.float64, device=device),
                xp.full(shape, 0.026328938823450224, dtype=xp.float64, device=device),
                xp.full(shape, 0.032669116513199134, dtype=xp.float64, device=device),
                xp.full(shape, 0.03891806625786707, dtype=xp.float64, device=device),
                xp.full(shape, 0.04507837474781176, dtype=xp.float64, device=device),
                xp.full(shape, 0.051152522851833554, dtype=xp.float64, device=device),
                xp.full(shape, 0.05714288568152596, dtype=xp.float64, device=device),
                xp.full(shape, 0.06305174551955964, dtype=xp.float64, device=device),
                xp.full(shape, 0.06888128931931946, dtype=xp.float64, device=device),
                xp.full(shape, 0.07463361794297847, dtype=xp.float64, device=device),
                xp.full(shape, 0.08031075159304697, dtype=xp.float64, device=device),
                xp.full(shape, 0.0859146289593699, dtype=xp.float64, device=device),
                xp.full(shape, 0.09144711736973643, dtype=xp.float64, device=device),
                xp.full(shape, 0.09691001260357217, dtype=xp.float64, device=device),
                xp.full(shape, 0.10230504473043137, dtype=xp.float64, device=device),
                xp.full(shape, 0.10763387799534528, dtype=xp.float64, device=device),
                xp.full(shape, 0.1128981188345579, dtype=xp.float64, device=device),
                xp.full(shape, 0.11809931248244676, dtype=xp.float64, device=device),
                xp.full(shape, 0.12323895183150664, dtype=xp.float64, device=device),
                xp.full(shape, 0.12831847779052916, dtype=xp.float64, device=device),
                xp.full(shape, 0.13333927915294033, dtype=xp.float64, device=device),
                xp.full(shape, 0.1383026985707337, dtype=xp.float64, device=device),
                xp.full(shape, 0.14321003271156815, dtype=xp.float64, device=device),
                xp.full(shape, 0.1480625351773498, dtype=xp.float64, device=device),
                xp.full(shape, 0.15286141776840695, dtype=xp.float64, device=device),
                xp.full(shape, 0.15760785341221065, dtype=xp.float64, device=device),
                xp.full(shape, 0.16230297497450022, dtype=xp.float64, device=device),
                xp.full(shape, 0.1669478791102102, dtype=xp.float64, device=device),
                xp.full(shape, 0.17154363071088186, dtype=xp.float64, device=device),
                xp.full(shape, 0.17609125946013351, dtype=xp.float64, device=device),
                xp.full(shape, 0.18059176014330572, dtype=xp.float64, device=device),
                xp.full(shape, 0.1850461019361051, dtype=xp.float64, device=device),
                xp.full(shape, 0.18945522101811502, dtype=xp.float64, device=device),
                xp.full(shape, 0.1938200256116286, dtype=xp.float64, device=device),
                xp.full(shape, 0.1981414002916851, dtype=xp.float64, device=device),
                xp.full(shape, 0.20242019787913146, dtype=xp.float64, device=device),
                xp.full(shape, 0.20665725058223308, dtype=xp.float64, device=device),
                xp.full(shape, 0.21085336491040893, dtype=xp.float64, device=device),
                xp.full(shape, 0.215009324428774, dtype=xp.float64, device=device),
                xp.full(shape, 0.21912589150838047, dtype=xp.float64, device=device),
                xp.full(shape, 0.2232038039288199, dtype=xp.float64, device=device),
                xp.full(shape, 0.22724378099746123, dtype=xp.float64, device=device),
                xp.full(shape, 0.2312465232741803, dtype=xp.float64, device=device),
                xp.full(shape, 0.2352127110226463, dtype=xp.float64, device=device),
                xp.full(shape, 0.23914300410757447, dtype=xp.float64, device=device),
                xp.full(shape, 0.24303804909074672, dtype=xp.float64, device=device),
                xp.full(shape, 0.24689846968911106, dtype=xp.float64, device=device),
                xp.full(shape, 0.2507248769986597, dtype=xp.float64, device=device),
                xp.full(shape, 0.25451786583884395, dtype=xp.float64, device=device),
                xp.full(shape, 0.2582780153946909, dtype=xp.float64, device=device),
                xp.full(shape, 0.2620058870291598, dtype=xp.float64, device=device),
                xp.full(shape, 0.2657020340047624, dtype=xp.float64, device=device),
                xp.full(shape, 0.2693669877246184, dtype=xp.float64, device=device),
                xp.full(shape, 0.2730012721648387, dtype=xp.float64, device=device),
                xp.full(shape, 0.2766053961808713, dtype=xp.float64, device=device),
                xp.full(shape, 0.2801798562863768, dtype=xp.float64, device=device),
                xp.full(shape, 0.2837251380874764, dtype=xp.float64, device=device),
                xp.full(shape, 0.28724171158280015, dtype=xp.float64, device=device),
                xp.full(shape, 0.29073003893567584, dtype=xp.float64, device=device),
                xp.full(shape, 0.294190571538128, dtype=xp.float64, device=device),
                xp.full(shape, 0.29762374698469335, dtype=xp.float64, device=device),
                xp.full(shape, 0.3010299956639652, dtype=xp.float64, device=device),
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
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            t = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("-inf"), dtype=xp.float32, device=device
                ),
                t,
                ...,
                shape=shape,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("-inf"), dtype=xp.float32, device=device
                ),
                out,
                ...,
                shape=shape,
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
            lambda shape, ux: _utils._cast_bool(
                xp, (ux) == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, x: x, out, ..., shape=shape, x=x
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
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1):
            out = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, float("nan"), dtype=xp.float32, device=device),
            t,
            ...,
            shape=shape,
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


def log10[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded radix-10 logarithm function for binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = log10_impl(xp, shape, device, x)
    return out


def log10_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
            lambda shape, ux: _utils._cast_bool(
                xp, (ux) >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond):
            impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: as_special(xp, shape, device, x),
                impure,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
            lambda shape, ux: _utils._cast_bool(
                xp,
                (ux)
                == (
                    _utils._view_float32_as_uint32(
                        xp,
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (
                                    (ux)
                                    >> (
                                        xp.full(
                                            shape, 24, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                & (xp.full(shape, 15, dtype=xp.uint32, device=device)),
                                xp.uint64,
                            ),
                        ),
                    )
                ),
            ),
            cond_0,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0):
            je: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            je = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ux: xp.astype(
                    (
                        (xp.astype(ux, xp.int32))
                        >> (xp.full(shape, 23, dtype=xp.int32, device=device))
                    )
                    - (xp.full(shape, 126, dtype=xp.int32, device=device)),
                    xp.uint32,
                ),
                je,
                ...,
                shape=shape,
                ux=ux,
            )
            je = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, je: (
                    ((je) * (xp.full(shape, 80807124, dtype=xp.uint32, device=device)))
                    >> (xp.full(shape, 28, dtype=xp.uint32, device=device))
                ),
                je,
                ...,
                shape=shape,
                je=je,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, je: xp.astype(je, xp.float32),
                out,
                ...,
                shape=shape,
                je=je,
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
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: _utils._cast_bool(
                xp, (ux) < (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0_1):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux: _utils._cast_bool(
                    xp, (ux) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_0):
                impure_0: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: as_special(xp, shape, device, x),
                    impure_0,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, impure_0: impure_0,
                    out,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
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
            n: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            n = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux: (
                    (xp.astype(_utils.count_leading_zeros_uint32(xp, ux), xp.int32))
                    - (xp.full(shape, 8, dtype=xp.int32, device=device))
                ),
                n,
                ...,
                shape=shape,
                ux=ux,
            )
            ux = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux, n: (ux) << (xp.astype(n, xp.uint32)),
                ux,
                ...,
                shape=shape,
                ux=ux,
                n=n,
            )
            ux = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux, n: (
                    (ux)
                    - (
                        xp.astype(
                            (n) << (xp.full(shape, 23, dtype=xp.int32, device=device)),
                            xp.uint32,
                        )
                    )
                ),
                ux,
                ...,
                shape=shape,
                ux=ux,
                n=n,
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
        e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: (
                (
                    (xp.astype(ux, xp.int32))
                    >> (xp.full(shape, 23, dtype=xp.int32, device=device))
                )
                - (xp.full(shape, 127, dtype=xp.int32, device=device))
            ),
            e,
            ...,
            shape=shape,
            ux=ux,
        )
        m: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        m = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: xp.astype(
                (ux) & (xp.full(shape, 8388607, dtype=xp.uint32, device=device)),
                xp.int64,
            ),
            m,
            ...,
            shape=shape,
            ux=ux,
        )
        j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        j = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m: (
                ((m) + (xp.full(shape, 65536, dtype=xp.int64, device=device)))
                >> (xp.full(shape, 17, dtype=xp.int64, device=device))
            ),
            j,
            ...,
            shape=shape,
            m=m,
        )
        tz: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tz = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m: _utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (m) << (xp.full(shape, 29, dtype=xp.int64, device=device)),
                        xp.uint64,
                    )
                )
                | (xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            tz,
            ...,
            shape=shape,
            m=m,
        )
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tz, j: (
                (
                    (tz)
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            xp.astype(j, xp.uint64),
                        )
                    )
                )
                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
            ),
            z,
            ...,
            shape=shape,
            tz=tz,
            j=j,
        )
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e, j, z, z2: (
                (
                    (
                        (
                            (xp.astype(e, xp.float64))
                            * (
                                xp.full(
                                    shape,
                                    0.3010299956639812,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0),
                                (xp.full(shape, 65, dtype=xp.uint64, device=device))
                                + (xp.astype(j, xp.uint64)),
                            )
                        )
                    )
                    + (
                        (z)
                        * (
                            xp.full(
                                shape,
                                0.4342944825305097,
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
                            xp.full(
                                shape,
                                -0.2171537639402152,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    shape,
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
            shape=shape,
            e=e,
            j=j,
            z=z,
            z2=z2,
        )
        ub: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            ub,
            ...,
            shape=shape,
            r=r,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(
                (r)
                + (
                    xp.full(
                        shape, 9.802997302799099e-11, dtype=xp.float64, device=device
                    )
                ),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r=r,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub, lb: _utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2):
            f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, z, z2: (
                    (z)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.4342944819032518,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        shape,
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
                                            shape,
                                            0.14476482730105739,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                shape,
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
                                                    shape,
                                                    0.08685889777743865,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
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
                                                    shape,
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
                shape=shape,
                z=z,
                z2=z2,
            )
            f = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, f, e: (
                    (f)
                    + (
                        (
                            xp.full(
                                shape,
                                -5.8314879359043e-17,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(e, xp.float64))
                    )
                ),
                f,
                ...,
                shape=shape,
                f=f,
                e=e,
            )
            f = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, f, j: (
                    (f)
                    + (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0),
                                (xp.full(shape, 65, dtype=xp.uint64, device=device))
                                + (xp.astype(j, xp.uint64)),
                            )
                        )
                        - (
                            xp.full(
                                shape,
                                -1.5987211554602254e-14,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                f,
                ...,
                shape=shape,
                f=f,
                j=j,
            )
            el: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            el = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, e: (
                    (xp.astype(e, xp.float64))
                    * (
                        xp.full(
                            shape, 0.30102999566398125, dtype=xp.float64, device=device
                        )
                    )
                ),
                el,
                ...,
                shape=shape,
                e=e,
            )
            r = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, el, f: (el) + (f),
                r,
                ...,
                shape=shape,
                el=el,
                f=f,
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r: xp.astype(r, xp.float32),
                ub,
                ...,
                shape=shape,
                r=r,
            )
            tz = _utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, r: r, tz, ..., shape=shape, r=r
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, tz: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, tz))
                        & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                    )
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                tz=tz,
            )
            if xp.any(cond_0_0_1):
                dr: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dr = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, el, r, f: ((el) - (r)) + (f),
                    dr,
                    ...,
                    shape=shape,
                    el=el,
                    r=r,
                    f=f,
                )
                r = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r, dr: (
                        (r)
                        + (
                            (dr)
                            * (xp.full(shape, 32.0, dtype=xp.float64, device=device))
                        )
                    ),
                    r,
                    ...,
                    shape=shape,
                    r=r,
                    dr=dr,
                )
                ub = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r: xp.astype(r, xp.float32),
                    ub,
                    ...,
                    shape=shape,
                    r=r,
                )

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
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
