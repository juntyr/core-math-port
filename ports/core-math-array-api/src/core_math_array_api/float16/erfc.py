# Correctly-rounded complementary error function for the binary16 format
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/erfc/erfcf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

E: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[128]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.0054299011128027, dtype=xp.float64, device=device),
            xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
            xp.full((), 1.016378314910953, dtype=xp.float64, device=device),
            xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
            xp.full((), 1.0274459491187637, dtype=xp.float64, device=device),
            xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
            xp.full((), 1.0386341019613787, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.0499440858006872, dtype=xp.float64, device=device),
            xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
            xp.full((), 1.061377227289262, dtype=xp.float64, device=device),
            xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
            xp.full((), 1.0729348675259756, dtype=xp.float64, device=device),
            xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
            xp.full((), 1.0846183622133092, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 1.0964290818163769, dtype=xp.float64, device=device),
            xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
            xp.full((), 1.1083684117236787, dtype=xp.float64, device=device),
            xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
            xp.full((), 1.1204377524096067, dtype=xp.float64, device=device),
            xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
            xp.full((), 1.1326385195987192, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 1.1449721444318042, dtype=xp.float64, device=device),
            xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
            xp.full((), 1.1574400736337511, dtype=xp.float64, device=device),
            xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
            xp.full((), 1.1700437696832502, dtype=xp.float64, device=device),
            xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
            xp.full((), 1.182784710984341, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 1.1956643920398273, dtype=xp.float64, device=device),
            xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
            xp.full((), 1.2086843236265816, dtype=xp.float64, device=device),
            xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
            xp.full((), 1.2218460329727576, dtype=xp.float64, device=device),
            xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
            xp.full((), 1.2351510639369334, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), 1.2486009771892048, dtype=xp.float64, device=device),
            xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
            xp.full((), 1.2621973503942507, dtype=xp.float64, device=device),
            xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
            xp.full((), 1.275941778396392, dtype=xp.float64, device=device),
            xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
            xp.full((), 1.2898358734066657, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), 1.3038812651919358, dtype=xp.float64, device=device),
            xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
            xp.full((), 1.318079601266064, dtype=xp.float64, device=device),
            xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
            xp.full((), 1.3324325470831615, dtype=xp.float64, device=device),
            xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
            xp.full((), 1.3469417862329458, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 1.3616090206382248, dtype=xp.float64, device=device),
            xp.full((), 1.3690024229745905, dtype=xp.float64, device=device),
            xp.full((), 1.3764359707545302, dtype=xp.float64, device=device),
            xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
            xp.full((), 1.3914243757719262, dtype=xp.float64, device=device),
            xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
            xp.full((), 1.4065759938190154, dtype=xp.float64, device=device),
            xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full((), 1.4218926021691656, dtype=xp.float64, device=device),
            xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
            xp.full((), 1.4373759974489824, dtype=xp.float64, device=device),
            xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
            xp.full((), 1.4530279958490526, dtype=xp.float64, device=device),
            xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
            xp.full((), 1.4688504333369818, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.4848451658727524, dtype=xp.float64, device=device),
            xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
            xp.full((), 1.5010140696264256, dtype=xp.float64, device=device),
            xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
            xp.full((), 1.5173590411982147, dtype=xp.float64, device=device),
            xp.full((), 1.5255981507445384, dtype=xp.float64, device=device),
            xp.full((), 1.533881997840956, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full((), 1.550584877685, dtype=xp.float64, device=device),
            xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
            xp.full((), 1.567469639965553, dtype=xp.float64, device=device),
            xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
            xp.full((), 1.5845382652524937, dtype=xp.float64, device=device),
            xp.full((), 1.593142151342267, dtype=xp.float64, device=device),
            xp.full((), 1.6017927556826934, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), 1.6192351351948637, dtype=xp.float64, device=device),
            xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
            xp.full((), 1.6368674497669644, dtype=xp.float64, device=device),
            xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
            xp.full((), 1.6546917676561943, dtype=xp.float64, device=device),
            xp.full((), 1.6636765803267364, dtype=xp.float64, device=device),
            xp.full((), 1.6727101796415966, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), 1.6909247992693053, dtype=xp.float64, device=device),
            xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
            xp.full((), 1.709337763100463, dtype=xp.float64, device=device),
            xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
            xp.full((), 1.7279512309618377, dtype=xp.float64, device=device),
            xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
            xp.full((), 1.746767386199169, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 1.7657884359332727, dtype=xp.float64, device=device),
            xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
            xp.full((), 1.785016611318935, dtype=xp.float64, device=device),
            xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
            xp.full((), 1.804454167806624, dtype=xp.float64, device=device),
            xp.full((), 1.8142521755003989, dtype=xp.float64, device=device),
            xp.full((), 1.8241033854070534, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 1.843966568958626, dtype=xp.float64, device=device),
            xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
            xp.full((), 1.864046048397789, dtype=xp.float64, device=device),
            xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
            xp.full((), 1.8843441790323345, dtype=xp.float64, device=device),
            xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
            xp.full((), 1.9048633418176741, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
            xp.full((), 1.925605943636125, dtype=xp.float64, device=device),
            xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
            xp.full((), 1.9465744175792332, dtype=xp.float64, device=device),
            xp.full((), 1.9571441241754002, dtype=xp.float64, device=device),
            xp.full((), 1.9677712232331759, dtype=xp.float64, device=device),
            xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
            xp.full((), 1.9891988469672663, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def erfc[Shape: tuple[int, ...], Device: utils.Device](
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded complementary error function for the binary16 format"""
    xp = utils.array_namespace(xf16)
    device = xf16.device
    out = erfc_impl(xp, device, xf16)
    return out


def erfc_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    xf16 = xp.asarray(xf16, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    axd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    axd = xp.astype(ax, xp.float64)
    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2 = (axd) * (axd)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    at: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    at = (utils._view_float32_as_uint32(xp, t)) & (
        xp.full((), 2147483647, dtype=xp.uint32, device=device)
    )
    sgn: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    sgn = (utils._view_float32_as_uint32(xp, t)) >> (
        xp.full((), 31, dtype=xp.uint32, device=device)
    )
    i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i = xp.astype(
        utils._cast_bool(
            xp, (at) > (xp.full((), 1074073600, dtype=xp.uint32, device=device))
        ),
        xp.int64,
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
                lambda t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    > (xp.full((), 3228911562, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                t=t,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda t: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, t))
                            >= (
                                xp.full((), 4286578688, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda t: utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, t))
                                    == (
                                        xp.full(
                                            (),
                                            4286578688,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2,
                                ...,
                                t=t,
                            )
                            if xp.any(cond_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda: xp.full(
                                            (),
                                            2,
                                            dtype=utils._float16(xp),
                                            device=device,
                                        ),
                                        out,
                                        ...,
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

                            cond_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                                cond_0_1,
                                ...,
                                cond_0_1=cond_0_1,
                                r_return=r_return,
                            )

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: xp.astype((x) + (x), utils._float16(xp)),
                                out,
                                ...,
                                x=x,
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
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full((), 2, dtype=utils._float16(xp), device=device),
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
                lambda at: utils._cast_bool(
                    xp,
                    (at) >= (xp.full((), 1092673020, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                at=at,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda at: utils._cast_bool(
                            xp,
                            (at)
                            >= (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        at=at,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda at: utils._cast_bool(
                                    xp,
                                    (at)
                                    == (
                                        xp.full(
                                            (),
                                            2139095040,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2_0,
                                ...,
                                at=at,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (),
                                            0,
                                            dtype=utils._float16(xp),
                                            device=device,
                                        ),
                                        out,
                                        ...,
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
                                lambda x: xp.astype((x) + (x), utils._float16(xp)),
                                out,
                                ...,
                                x=x,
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

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full((), 0, dtype=utils._float16(xp), device=device),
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
                lambda at: utils._cast_bool(
                    xp,
                    (at) <= (xp.full((), 1035468800, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                at=at,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda t: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, t))
                            == (
                                xp.full((), 3077349218, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (), 1, dtype=utils._float16(xp), device=device
                                ),
                                out,
                                ...,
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

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda at: utils._cast_bool(
                            xp,
                            (at)
                            <= (xp.full((), 853729220, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        at=at,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda at: utils._cast_bool(
                                    xp,
                                    (at)
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                at=at,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (),
                                            1,
                                            dtype=utils._float16(xp),
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1,
                                            ...,
                                        )

                            cond_0_1_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda cond_0_1_0_1_2, r_return: (
                                    (cond_0_1_0_1_2) & (~(r_return))
                                ),
                                cond_0_1_0_1_2,
                                ...,
                                cond_0_1_0_1_2=cond_0_1_0_1_2,
                                r_return=r_return,
                            )

                        d: utils.ShapedArray[
                            tuple[typing.Literal[2]], Device, utils.float32
                        ]
                        d = xp.stack(
                            [
                                xp.full(
                                    (),
                                    -0.000000014901161,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    0.000000029802322,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                            ],
                            axis=0,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda d, sgn: xp.astype(
                                    (xp.full((), 1, dtype=xp.float32, device=device))
                                    + (
                                        utils._index_flat(
                                            xp, d, xp.astype(sgn, xp.uint64)
                                        )
                                    ),
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                d=d,
                                sgn=sgn,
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
                                    return out

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2,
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

                c: utils.ShapedArray[tuple[typing.Literal[5]], Device, utils.float64]
                c = xp.stack(
                    [
                        xp.full(
                            (), 1.1283791670955126, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.37612638903148427, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.11283791635934358, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.02686604912025618, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.005206760160490499, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                )
                f0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda x, c, x2: (
                        (xp.astype(x, xp.float64))
                        * (
                            (utils._index_flat(xp, c, 0))
                            + (
                                (x2)
                                * (
                                    (utils._index_flat(xp, c, 1))
                                    + (
                                        (x2)
                                        * (
                                            (utils._index_flat(xp, c, 2))
                                            + (
                                                (x2)
                                                * (
                                                    (utils._index_flat(xp, c, 3))
                                                    + (
                                                        (x2)
                                                        * (utils._index_flat(xp, c, 4))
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
                    x=x,
                    c=c,
                    x2=x2,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda f0: xp.astype(
                            (xp.full((), 1, dtype=xp.float64, device=device)) - (f0),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        f0=f0,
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

        iln2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        iln2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), 1.4426950408889634, dtype=xp.float64, device=device),
            iln2,
            ...,
        )
        ln2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ln2h = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), 0.005415212348111709, dtype=xp.float64, device=device),
            ln2h,
            ...,
        )
        ln2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ln2l = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (), 0.000000000000012864023133262396, dtype=xp.float64, device=device
            ),
            ln2l,
            ...,
        )
        jt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        jt = utils._apply_where_with_out(
            xp,
            cond,
            lambda x2, iln2: utils.mul_add_float64(
                xp,
                x2,
                iln2,
                xp.full((), -1024.00390625, dtype=xp.float64, device=device),
            ),
            jt,
            ...,
            x2=x2,
            iln2=iln2,
        )
        j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: (
                (
                    xp.astype(
                        (utils._view_float64_as_uint64(xp, jt))
                        << (xp.full((), 12, dtype=xp.uint64, device=device)),
                        xp.int64,
                    )
                )
                >> (xp.full((), 48, dtype=xp.int64, device=device))
            ),
            j,
            ...,
            jt=jt,
        )
        S: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        S = utils._apply_where_with_out(
            xp,
            cond,
            lambda j, sgn: utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        ((j) >> (xp.full((), 7, dtype=xp.int64, device=device)))
                        + (
                            xp.astype(
                                (xp.full((), 1023, dtype=xp.uint32, device=device))
                                | (
                                    (sgn)
                                    << (xp.full((), 11, dtype=xp.uint32, device=device))
                                ),
                                xp.int64,
                            )
                        ),
                        xp.uint64,
                    )
                )
                << (xp.full((), 52, dtype=xp.uint64, device=device)),
            ),
            S,
            ...,
            j=j,
            sgn=sgn,
        )
        ch: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
        ch = xp.stack(
            [
                xp.full((), -0.4999999999998181, dtype=xp.float64, device=device),
                xp.full((), 0.16666666666681407, dtype=xp.float64, device=device),
                xp.full((), -0.04166669845578799, dtype=xp.float64, device=device),
                xp.full((), 0.008333328785338493, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        d_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda x2, ln2h, j, ln2l: (
                ((x2) + ((ln2h) * (xp.astype(j, xp.float64))))
                + ((ln2l) * (xp.astype(j, xp.float64)))
            ),
            d_0,
            ...,
            x2=x2,
            ln2h=ln2h,
            j=j,
            ln2l=ln2l,
        )
        d2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d2 = utils._apply_where_with_out(
            xp, cond, lambda d_0: (d_0) * (d_0), d2, ..., d_0=d_0
        )
        e0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda j: utils._index_flat(
                xp,
                utils.Constant.eval(xp, device, E),
                xp.astype(
                    (j) & (xp.full((), 127, dtype=xp.int64, device=device)), xp.uint64
                ),
            ),
            e0,
            ...,
            j=j,
        )
        f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        f = utils._apply_where_with_out(
            xp,
            cond,
            lambda d_0, d2, ch: (
                (d_0)
                + (
                    (d2)
                    * (
                        (
                            (utils._index_flat(xp, ch, 0))
                            + ((d_0) * (utils._index_flat(xp, ch, 1)))
                        )
                        + (
                            (d2)
                            * (
                                (utils._index_flat(xp, ch, 2))
                                + ((d_0) * (utils._index_flat(xp, ch, 3)))
                            )
                        )
                    )
                )
            ),
            f,
            ...,
            d_0=d_0,
            d2=d2,
            ch=ch,
        )
        ct: utils.ShapedArray[
            tuple[typing.Literal[2], typing.Literal[16]], Device, utils.float64
        ]
        ct = xp.stack(
            [
                xp.stack(
                    [
                        xp.full(
                            (), 0.8777023949849978, dtype=xp.float64, device=device
                        ),
                        xp.full((), 3.7, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4634594459136497, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -1.4411533473283251, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 2.4804529237471646, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -3.2268872806885516, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 3.1822789433641323, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -2.3097311555393483, dtype=xp.float64, device=device
                        ),
                        xp.full((), 1.120893497742982, dtype=xp.float64, device=device),
                        xp.full(
                            (), -0.24054063081368343, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0923431569772441, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.07445755843308839, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.001303398643906896, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.016107485379421634, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0011106794945719596, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.003590883161041724, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 4.304476145626969, dtype=xp.float64, device=device),
                        xp.full((), 2.95, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.1277870732084466, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2050575647371633, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.11677187850253941, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.05604779654508989, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.021876078119428374, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.006440300708301159, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0011412012141349293, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.000038348710612507015, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00008722199940010998, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.000015843323715748103, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.000004583168277792045, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.00000213078125377227, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000021255636530549933,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.00000022754647679221864,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
            ],
            axis=0,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda axd, ct, i: (
                (
                    (axd)
                    - (
                        utils._index_flat(
                            xp, utils._index_flat(xp, ct, xp.astype(i, xp.uint64)), 0
                        )
                    )
                )
                / (
                    (axd)
                    + (
                        utils._index_flat(
                            xp, utils._index_flat(xp, ct, xp.astype(i, xp.uint64)), 1
                        )
                    )
                )
            ),
            z,
            ...,
            axd=axd,
            ct=ct,
            i=i,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp, cond, lambda z2: (z2) * (z2), z4, ..., z2=z2
        )
        z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z8 = utils._apply_where_with_out(
            xp, cond, lambda z4: (z4) * (z4), z8, ..., z4=z4
        )
        c_0: utils.ShapedArray[tuple[int], Device, utils.float64]
        c_0 = (utils._index_flat(xp, ct, xp.astype(i, xp.uint64)))[3:, ...]
        s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda c_0, z, z2, z4, z8: (
                (
                    (
                        (
                            (utils._index_flat(xp, c_0, 0))
                            + ((z) * (utils._index_flat(xp, c_0, 1)))
                        )
                        + (
                            (z2)
                            * (
                                (utils._index_flat(xp, c_0, 2))
                                + ((z) * (utils._index_flat(xp, c_0, 3)))
                            )
                        )
                    )
                    + (
                        (z4)
                        * (
                            (
                                (utils._index_flat(xp, c_0, 4))
                                + ((z) * (utils._index_flat(xp, c_0, 5)))
                            )
                            + (
                                (z2)
                                * (
                                    (utils._index_flat(xp, c_0, 6))
                                    + ((z) * (utils._index_flat(xp, c_0, 7)))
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
                                (utils._index_flat(xp, c_0, 8))
                                + ((z) * (utils._index_flat(xp, c_0, 9)))
                            )
                            + (
                                (z2)
                                * (
                                    (utils._index_flat(xp, c_0, 10))
                                    + ((z) * (utils._index_flat(xp, c_0, 11)))
                                )
                            )
                        )
                        + ((z4) * (utils._index_flat(xp, c_0, 12)))
                    )
                )
            ),
            s,
            ...,
            c_0=c_0,
            z=z,
            z2=z2,
            z4=z4,
            z8=z8,
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda ct, i, z, s: (
                (
                    utils._index_flat(
                        xp, utils._index_flat(xp, ct, xp.astype(i, xp.uint64)), 2
                    )
                )
                + ((z) * (s))
            ),
            s,
            ...,
            ct=ct,
            i=i,
            z=z,
            s=s,
        )
        off: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
        off = xp.stack(
            [
                xp.full((), 0, dtype=xp.float64, device=device),
                xp.full((), 2, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda S, e0, f, s: ((S) * ((e0) - ((f) * (e0)))) * (s),
            r,
            ...,
            S=S,
            e0=e0,
            f=f,
            s=s,
        )
        y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        y = utils._apply_where_with_out(
            xp,
            cond,
            lambda off, sgn, r: (
                (utils._index_flat(xp, off, xp.astype(sgn, xp.uint64))) + (r)
            ),
            y,
            ...,
            off=off,
            sgn=sgn,
            r=r,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda y: xp.astype(y, utils._float16(xp)), out, ..., y=y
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
