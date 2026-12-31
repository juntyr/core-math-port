# Correctly-rounded complementary error function for the binary16 format
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/erfc/erfcf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["erfc"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[2]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, -1.4901161e-8, dtype=xp.float32, device=device),
                xp.full(shape, 2.9802322e-8, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[162]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0054299011128027, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(shape, 1.016378314910953, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 1.0274459491187637, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 1.0386341019613787, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.0499440858006872, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, 1.061377227289262, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, 1.0729348675259756, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, 1.0846183622133092, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, 1.0964290818163769, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 1.1083684117236787, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 1.1204377524096067, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 1.1326385195987192, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 1.1449721444318042, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 1.1574400736337511, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 1.1700437696832502, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 1.182784710984341, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 1.1956643920398273, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, 1.2086843236265816, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(shape, 1.2218460329727576, dtype=xp.float64, device=device),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, 1.2351510639369334, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 1.2486009771892048, dtype=xp.float64, device=device),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(shape, 1.2621973503942507, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 1.275941778396392, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 1.2898358734066657, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 1.3038812651919358, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, 1.318079601266064, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(shape, 1.3324325470831615, dtype=xp.float64, device=device),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 1.3469417862329458, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 1.3616090206382248, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, 1.3764359707545302, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, 1.3914243757719262, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, 1.4065759938190154, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(shape, 1.4218926021691656, dtype=xp.float64, device=device),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(shape, 1.4373759974489824, dtype=xp.float64, device=device),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(shape, 1.4530279958490526, dtype=xp.float64, device=device),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(shape, 1.4688504333369818, dtype=xp.float64, device=device),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, 1.4848451658727524, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, 1.5010140696264256, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(shape, 1.5173590411982147, dtype=xp.float64, device=device),
                xp.full(shape, 1.5255981507445384, dtype=xp.float64, device=device),
                xp.full(shape, 1.533881997840956, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 1.550584877685, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(shape, 1.567469639965553, dtype=xp.float64, device=device),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(shape, 1.5845382652524937, dtype=xp.float64, device=device),
                xp.full(shape, 1.593142151342267, dtype=xp.float64, device=device),
                xp.full(shape, 1.6017927556826934, dtype=xp.float64, device=device),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, 1.6192351351948637, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(shape, 1.6368674497669644, dtype=xp.float64, device=device),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(shape, 1.6546917676561943, dtype=xp.float64, device=device),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 1.6727101796415966, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, 1.6909247992693053, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(shape, 1.709337763100463, dtype=xp.float64, device=device),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, 1.7279512309618377, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 1.746767386199169, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 1.7657884359332727, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 1.785016611318935, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, 1.804454167806624, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, 1.8241033854070534, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 1.843966568958626, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, 1.864046048397789, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, 1.8843441790323345, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(shape, 1.9048633418176741, dtype=xp.float64, device=device),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(shape, 1.925605943636125, dtype=xp.float64, device=device),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 1.9465744175792332, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 1.9677712232331759, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
                xp.full(shape, 1.9891988469672663, dtype=xp.float64, device=device),
                xp.full(shape, 0.8777023949849978, dtype=xp.float64, device=device),
                xp.full(shape, 3.7, dtype=xp.float64, device=device),
                xp.full(shape, 0.4634594459136497, dtype=xp.float64, device=device),
                xp.full(shape, -1.4411533473283251, dtype=xp.float64, device=device),
                xp.full(shape, 2.4804529237471646, dtype=xp.float64, device=device),
                xp.full(shape, -3.2268872806885516, dtype=xp.float64, device=device),
                xp.full(shape, 3.1822789433641323, dtype=xp.float64, device=device),
                xp.full(shape, -2.3097311555393483, dtype=xp.float64, device=device),
                xp.full(shape, 1.120893497742982, dtype=xp.float64, device=device),
                xp.full(shape, -0.24054063081368343, dtype=xp.float64, device=device),
                xp.full(shape, -0.0923431569772441, dtype=xp.float64, device=device),
                xp.full(shape, 0.07445755843308839, dtype=xp.float64, device=device),
                xp.full(shape, 0.001303398643906896, dtype=xp.float64, device=device),
                xp.full(shape, -0.016107485379421634, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011106794945719596, dtype=xp.float64, device=device),
                xp.full(shape, 0.003590883161041724, dtype=xp.float64, device=device),
                xp.full(shape, 4.304476145626969, dtype=xp.float64, device=device),
                xp.full(shape, 2.95, dtype=xp.float64, device=device),
                xp.full(shape, 0.1277870732084466, dtype=xp.float64, device=device),
                xp.full(shape, -0.2050575647371633, dtype=xp.float64, device=device),
                xp.full(shape, 0.11677187850253941, dtype=xp.float64, device=device),
                xp.full(shape, -0.05604779654508989, dtype=xp.float64, device=device),
                xp.full(shape, 0.021876078119428374, dtype=xp.float64, device=device),
                xp.full(shape, -0.006440300708301159, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011412012141349293, dtype=xp.float64, device=device),
                xp.full(shape, 3.8348710612507015e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.722199940010998e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.5843323715748103e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.583168277792045e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.13078125377227e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.1255636530549933e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.2754647679221864e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 2.0, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def erfc[Shape: tuple[int, ...], Device: _utils.Device](
    xf16: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded complementary error function for the binary16 format"""
    xp = _utils.array_namespace(xf16)
    (xf16,) = xp.broadcast_arrays(xf16)
    shape = xf16.shape
    device = xf16.device
    out = erfc_impl(xp, shape, device, xf16)
    return out


def erfc_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xf16: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    xf16 = _utils._copy_array(xp, xf16)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    x: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    ax: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    axd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    axd = xp.astype(ax, xp.float64)
    x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2 = (axd) * (axd)
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    at: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    at = (_utils._view_float32_as_uint32(xp, t)) & (
        xp.full(shape, 2147483647, dtype=xp.uint32, device=device)
    )
    sgn: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    sgn = (_utils._view_float32_as_uint32(xp, t)) >> (
        xp.full(shape, 31, dtype=xp.uint32, device=device)
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i = xp.astype(
        _utils._cast_bool(
            xp, (at) > (xp.full(shape, 1074073600, dtype=xp.uint32, device=device))
        ),
        xp.int64,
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
            lambda shape, t: _utils._cast_bool(
                xp,
                (_utils._view_float32_as_uint32(xp, t))
                > (xp.full(shape, 3228911562, dtype=xp.uint32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, t: _utils._cast_bool(
                    xp,
                    (_utils._view_float32_as_uint32(xp, t))
                    >= (xp.full(shape, 4286578688, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, t: _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, t))
                        == (xp.full(shape, 4286578688, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, 2.0, dtype=_utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x: xp.astype((x) + (x), _utils._float16(xp)),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, 2.0, dtype=_utils._float16(xp), device=device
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
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, at: _utils._cast_bool(
                xp, (at) >= (xp.full(shape, 1092673020, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            at=at,
        )
        if xp.any(cond_0_1_2):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, at: _utils._cast_bool(
                    xp,
                    (at)
                    >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                at=at,
            )
            if xp.any(cond_0_0):
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, at: _utils._cast_bool(
                        xp,
                        (at)
                        == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    at=at,
                )
                if xp.any(cond_0_1_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=_utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                    )

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: xp.astype((x) + (x), _utils._float16(xp)),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(
                    shape, 0.0, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, at: _utils._cast_bool(
                xp, (at) <= (xp.full(shape, 1035468800, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            at=at,
        )
        if xp.any(cond_0_1_2_3):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, t: _utils._cast_bool(
                    xp,
                    (_utils._view_float32_as_uint32(xp, t))
                    == (xp.full(shape, 3077349218, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, 1.0, dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, at: _utils._cast_bool(
                    xp,
                    (at) <= (xp.full(shape, 853729220, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                at=at,
            )
            if xp.any(cond_0_0_1_2):
                cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, at: _utils._cast_bool(
                        xp, (at) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    at=at,
                )
                if xp.any(cond_0_1_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda shape: xp.full(
                            shape, 1.0, dtype=_utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, sgn: xp.astype(
                        (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                xp.astype(sgn, xp.uint64),
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    sgn=sgn,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            f0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x, x2: (
                    (xp.astype(x, xp.float64))
                    * (
                        (
                            xp.full(
                                shape,
                                1.1283791670955126,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.37612638903148427,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x2)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                0.11283791635934358,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (x2)
                                            * (
                                                (
                                                    xp.full(
                                                        shape,
                                                        -0.02686604912025618,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (x2)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            0.005206760160490499,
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
                    )
                ),
                f0,
                ...,
                shape=shape,
                x=x,
                x2=x2,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, f0: xp.astype(
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) - (f0),
                    _utils._float16(xp),
                ),
                out,
                ...,
                shape=shape,
                f0=f0,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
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
        jt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        jt = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2: _utils.mul_add_float64(
                xp,
                x2,
                xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device),
                xp.full(shape, -1024.00390625, dtype=xp.float64, device=device),
            ),
            jt,
            ...,
            shape=shape,
            x2=x2,
        )
        j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        j = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: (
                (
                    xp.astype(
                        (_utils._view_float64_as_uint64(xp, jt))
                        << (xp.full(shape, 12, dtype=xp.uint64, device=device)),
                        xp.int64,
                    )
                )
                >> (xp.full(shape, 48, dtype=xp.int64, device=device))
            ),
            j,
            ...,
            shape=shape,
            jt=jt,
        )
        S: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        S = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j, sgn: _utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        ((j) >> (xp.full(shape, 7, dtype=xp.int64, device=device)))
                        + (
                            xp.astype(
                                (xp.full(shape, 1023, dtype=xp.uint32, device=device))
                                | (
                                    (sgn)
                                    << (
                                        xp.full(
                                            shape, 11, dtype=xp.uint32, device=device
                                        )
                                    )
                                ),
                                xp.int64,
                            )
                        ),
                        xp.uint64,
                    )
                )
                << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
            ),
            S,
            ...,
            shape=shape,
            j=j,
            sgn=sgn,
        )
        d_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2, j: (
                (
                    (x2)
                    + (
                        (
                            xp.full(
                                shape,
                                0.005415212348111709,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(j, xp.float64))
                    )
                )
                + (
                    (
                        xp.full(
                            shape,
                            1.2864023133262396e-14,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (xp.astype(j, xp.float64))
                )
            ),
            d_0,
            ...,
            shape=shape,
            x2=x2,
            j=j,
        )
        d2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d_0: (d_0) * (d_0),
            d2,
            ...,
            shape=shape,
            d_0=d_0,
        )
        e0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        e0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut_0),
                xp.astype(
                    (j) & (xp.full(shape, 127, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            e0,
            ...,
            shape=shape,
            j=j,
        )
        f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        f = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d_0, d2: (
                (d_0)
                + (
                    (d2)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    -0.4999999999998181,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (d_0)
                                * (
                                    xp.full(
                                        shape,
                                        0.16666666666681407,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (d2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.04166669845578799,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            shape,
                                            0.008333328785338493,
                                            dtype=xp.float64,
                                            device=device,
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
            d_0=d_0,
            d2=d2,
        )
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, axd, i: (
                (
                    (axd)
                    - (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            (xp.full(shape, 128, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 16, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                )
                / (
                    (axd)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            (
                                (xp.full(shape, 128, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 16, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                            )
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                )
            ),
            z,
            ...,
            shape=shape,
            axd=axd,
            i=i,
        )
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4,
            ...,
            shape=shape,
            z2=z2,
        )
        z8: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z4: (z4) * (z4),
            z8,
            ...,
            shape=shape,
            z4=z4,
        )
        c_0: _utils.ShapedArray[Shape, Device, _utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        c_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (
                (
                    (xp.full(shape, 128, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full(shape, 16, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 3, dtype=xp.uint64, device=device))
            ),
            c_0,
            ...,
            shape=shape,
            i=i,
        )
        s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c_0, z, z2, z4, z8: (
                (
                    (
                        (
                            (
                                _utils._index_array(
                                    xp, _utils.Constant.eval(xp, device, clut_0), c_0
                                )
                            )
                            + (
                                (z)
                                * (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut_0),
                                        (c_0)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                            )
                        )
                        + (
                            (z2)
                            * (
                                (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut_0),
                                        (c_0)
                                        + (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                )
                            )
                        )
                    )
                    + (
                        (z4)
                        * (
                            (
                                (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut_0),
                                        (c_0)
                                        + (
                                            xp.full(
                                                shape, 4, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    5,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                )
                            )
                            + (
                                (z2)
                                * (
                                    (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    6,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            _utils._index_array(
                                                xp,
                                                _utils.Constant.eval(
                                                    xp, device, clut_0
                                                ),
                                                (c_0)
                                                + (
                                                    xp.full(
                                                        shape,
                                                        7,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
                + (
                    (z8)
                    * (
                        (
                            (
                                (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut_0),
                                        (c_0)
                                        + (
                                            xp.full(
                                                shape, 8, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    9,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                )
                            )
                            + (
                                (z2)
                                * (
                                    (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    10,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            _utils._index_array(
                                                xp,
                                                _utils.Constant.eval(
                                                    xp, device, clut_0
                                                ),
                                                (c_0)
                                                + (
                                                    xp.full(
                                                        shape,
                                                        11,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                    )
                                )
                            )
                        )
                        + (
                            (z4)
                            * (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut_0),
                                    (c_0)
                                    + (
                                        xp.full(
                                            shape, 12, dtype=xp.uint64, device=device
                                        )
                                    ),
                                )
                            )
                        )
                    )
                )
            ),
            s,
            ...,
            shape=shape,
            c_0=c_0,
            z=z,
            z2=z2,
            z4=z4,
            z8=z8,
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i, z, s: (
                (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut_0),
                        (
                            (xp.full(shape, 128, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 16, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                    )
                )
                + ((z) * (s))
            ),
            s,
            ...,
            shape=shape,
            i=i,
            z=z,
            s=s,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, S, e0, f, s: ((S) * ((e0) - ((f) * (e0)))) * (s),
            r,
            ...,
            shape=shape,
            S=S,
            e0=e0,
            f=f,
            s=s,
        )
        y: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        y = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sgn, r: (
                (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut_0),
                        (xp.full(shape, 160, dtype=xp.uint64, device=device))
                        + (xp.astype(sgn, xp.uint64)),
                    )
                )
                + (r)
            ),
            y,
            ...,
            shape=shape,
            sgn=sgn,
            r=r,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, _utils._float16(xp)),
            out,
            ...,
            shape=shape,
            y=y,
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
