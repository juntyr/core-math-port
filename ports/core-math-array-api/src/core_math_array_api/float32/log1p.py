# Correctly-rounded biased argument natural logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/aa7673af82c86099079846d8b76e3fe9d2f8a58c/src/binary32/log1p/log1pf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.9846153259277344, dtype=xp.float64, device=device),
            xp.full((), 0.9552239179611206, dtype=xp.float64, device=device),
            xp.full((), 0.9275362491607666, dtype=xp.float64, device=device),
            xp.full((), 0.9014084339141846, dtype=xp.float64, device=device),
            xp.full((), 0.8767123222351074, dtype=xp.float64, device=device),
            xp.full((), 0.8533333539962769, dtype=xp.float64, device=device),
            xp.full((), 0.8311688899993896, dtype=xp.float64, device=device),
            xp.full((), 0.810126543045044, dtype=xp.float64, device=device),
            xp.full((), 0.790123462677002, dtype=xp.float64, device=device),
            xp.full((), 0.7710843086242676, dtype=xp.float64, device=device),
            xp.full((), 0.7529411315917969, dtype=xp.float64, device=device),
            xp.full((), 0.7356321811676025, dtype=xp.float64, device=device),
            xp.full((), 0.719101071357727, dtype=xp.float64, device=device),
            xp.full((), 0.7032966613769531, dtype=xp.float64, device=device),
            xp.full((), 0.6881721019744873, dtype=xp.float64, device=device),
            xp.full((), 0.6736842393875122, dtype=xp.float64, device=device),
            xp.full((), 0.6597938537597656, dtype=xp.float64, device=device),
            xp.full((), 0.6464647054672241, dtype=xp.float64, device=device),
            xp.full((), 0.6336634159088135, dtype=xp.float64, device=device),
            xp.full((), 0.6213592290878296, dtype=xp.float64, device=device),
            xp.full((), 0.6095237731933594, dtype=xp.float64, device=device),
            xp.full((), 0.5981308221817017, dtype=xp.float64, device=device),
            xp.full((), 0.5871559381484985, dtype=xp.float64, device=device),
            xp.full((), 0.5765765905380249, dtype=xp.float64, device=device),
            xp.full((), 0.5663716793060303, dtype=xp.float64, device=device),
            xp.full((), 0.5565217733383179, dtype=xp.float64, device=device),
            xp.full((), 0.5470085144042969, dtype=xp.float64, device=device),
            xp.full((), 0.5378150939941406, dtype=xp.float64, device=device),
            xp.full((), 0.5289256572723389, dtype=xp.float64, device=device),
            xp.full((), 0.5203251838684082, dtype=xp.float64, device=device),
            xp.full((), 0.5119999647140503, dtype=xp.float64, device=device),
            xp.full((), 0.5039370059967041, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.015504246151250851, dtype=xp.float64, device=device),
            xp.full((), 0.04580949692638588, dtype=xp.float64, device=device),
            xp.full((), 0.07522340262177525, dtype=xp.float64, device=device),
            xp.full((), 0.10379681231873428, dtype=xp.float64, device=device),
            xp.full((), 0.13157636524993893, dtype=xp.float64, device=device),
            xp.full((), 0.15860500597289098, dtype=xp.float64, device=device),
            xp.full((), 0.18492226772413786, dtype=xp.float64, device=device),
            xp.full((), 0.21056481754676373, dtype=xp.float64, device=device),
            xp.full((), 0.2355660638728254, dtype=xp.float64, device=device),
            xp.full((), 0.2599575617004688, dtype=xp.float64, device=device),
            xp.full((), 0.2837682327459302, dtype=xp.float64, device=device),
            xp.full((), 0.3070250390308412, dtype=xp.float64, device=device),
            xp.full((), 0.3297533590262705, dtype=xp.float64, device=device),
            xp.full((), 0.3519764827724638, dtype=xp.float64, device=device),
            xp.full((), 0.37371632412254996, dtype=xp.float64, device=device),
            xp.full((), 0.3949937654106705, dtype=xp.float64, device=device),
            xp.full((), 0.41582783554970704, dtype=xp.float64, device=device),
            xp.full((), 0.43623667551594897, dtype=xp.float64, device=device),
            xp.full((), 0.45623735526113346, dtype=xp.float64, device=device),
            xp.full((), 0.4758458955673773, dtype=xp.float64, device=device),
            xp.full((), 0.4950773264131371, dtype=xp.float64, device=device),
            xp.full((), 0.5139457827778414, dtype=xp.float64, device=device),
            xp.full((), 0.5324648417209502, dtype=xp.float64, device=device),
            xp.full((), 0.5506470937489146, dtype=xp.float64, device=device),
            xp.full((), 0.5685047390885981, dtype=xp.float64, device=device),
            xp.full((), 0.5860489835469292, dtype=xp.float64, device=device),
            xp.full((), 0.6032909110533698, dtype=xp.float64, device=device),
            xp.full((), 0.6202404693671432, dtype=xp.float64, device=device),
            xp.full((), 0.6369073914671951, dtype=xp.float64, device=device),
            xp.full((), 0.6533013092762884, dtype=xp.float64, device=device),
            xp.full((), 0.6694307228711411, dtype=xp.float64, device=device),
            xp.full((), 0.6853040068348488, dtype=xp.float64, device=device),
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
                    == (xp.full((), 3212836864, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                t=t,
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
                lambda t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                t=t,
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

        ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        ax = utils._apply_where_with_out(
            xp,
            cond,
            lambda t: (
                (utils._view_float32_as_uint32(xp, t))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            t=t,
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


def log1p[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded biased argument natural logarithm function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log1p_impl(xp, device, x)
    return out


def log1p_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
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
                    (ux) >= (xp.full((), 3212836864, dtype=xp.uint32, device=device)),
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

        ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        ax = utils._apply_where_with_out(
            xp,
            cond,
            lambda ux: (ux) & (xp.full((), 2147483647, dtype=xp.uint32, device=device)),
            ax,
            ...,
            ux=ux,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax) >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    tmp_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: as_special(xp, device, x),
                        tmp_0,
                        ...,
                        x=x,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_0, lambda tmp_0: tmp_0, out, ..., tmp_0=tmp_0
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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
                    xp, (ax) < (xp.full((), 1015545856, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                ax=ax,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        (), 855638016, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            ax=ax,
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

                            res: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            res = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda x: utils.mul_add_float32(xp, x, -(x), x),
                                res,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_2, lambda res: res, out, ..., res=res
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

                    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z2 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z: (z) * (z), z2, ..., z=z
                    )
                    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z4 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z2: (z2) * (z2), z4, ..., z2=z2
                    )
                    f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    f = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z2, z, z4: (
                            (z2)
                            * (
                                (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                -0.5,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    (),
                                                    0.333333333333704,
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
                                                    (),
                                                    -0.2500000000005929,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.1999999921853749,
                                                        dtype=xp.float64,
                                                        device=device,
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
                                            xp.full(
                                                (),
                                                -0.16666665744658113,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                (
                                                    xp.full(
                                                        (),
                                                        0.1429098594542405,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            -0.125052714602758,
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
                        z4=z4,
                    )
                    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    r = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z, f: (z) + (f), r, ..., z=z, f=f
                    )
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda r: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float64_as_uint64(xp, r))
                                    & (
                                        xp.full(
                                            (),
                                            268435455,
                                            dtype=xp.uint64,
                                            device=device,
                                        )
                                    )
                                )
                                == (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0,
                            ...,
                            r=r,
                        )
                        if xp.any(cond_0_1_2_0):
                            r = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda r, f, z: (
                                    (r)
                                    + (
                                        (
                                            xp.full(
                                                (),
                                                16384,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * ((f) + ((z) - (r)))
                                    )
                                ),
                                r,
                                ...,
                                r=r,
                                f=f,
                                z=z,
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
                            lambda r: xp.astype(r, xp.float32),
                            out,
                            ...,
                            r=r,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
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
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0):
                    tp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tp = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda z: (
                            (z) + (xp.full((), 1, dtype=xp.float64, device=device))
                        ),
                        tp,
                        ...,
                        z=z,
                    )
                    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda tp: xp.astype(
                            (
                                (utils._view_float64_as_uint64(xp, tp))
                                >> (xp.full((), 52, dtype=xp.uint64, device=device))
                            )
                            - (xp.full((), 1023, dtype=xp.uint64, device=device)),
                            xp.int32,
                        ),
                        e,
                        ...,
                        tp=tp,
                    )
                    m52: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    m52 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda tp: (
                            (utils._view_float64_as_uint64(xp, tp))
                            & (
                                xp.full(
                                    (), 4503599627370495, dtype=xp.uint64, device=device
                                )
                            )
                        ),
                        m52,
                        ...,
                        tp=tp,
                    )
                    j: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                        (), dtype=xp.uint32, device=device
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda tp: xp.astype(
                            (
                                (utils._view_float64_as_uint64(xp, tp))
                                >> (xp.full((), 47, dtype=xp.uint64, device=device))
                            )
                            & (xp.full((), 31, dtype=xp.uint64, device=device)),
                            xp.uint32,
                        ),
                        j,
                        ...,
                        tp=tp,
                    )
                    xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    xd = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda m52: utils._view_uint64_as_float64(
                            xp,
                            (m52)
                            | (
                                xp.full(
                                    (),
                                    4607182418800017408,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        xd,
                        ...,
                        m52=m52,
                    )
                    z = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda xd, j: (
                            (
                                (xd)
                                * (
                                    (utils.Constant.eval(xp, device, lut))[
                                        xp.astype(j, xp.uint64)
                                    ]
                                )
                            )
                            - (xp.full((), 1, dtype=xp.float64, device=device))
                        ),
                        z,
                        ...,
                        xd=xd,
                        j=j,
                    )
                    z2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z2_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda z: (z) * (z), z2_0, ..., z=z
                    )
                    r_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    r_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda e, j, z, z2_0: (
                            (
                                (
                                    (
                                        xp.full(
                                            (),
                                            0.6931471805599453,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    * (xp.astype(e, xp.float64))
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
                                    (
                                        (
                                            xp.full(
                                                (),
                                                0.9999999964978914,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.49999999241150506,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (z2_0)
                                        * (
                                            (
                                                xp.full(
                                                    (),
                                                    0.33339251544971726,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        (),
                                                        -0.2500690494115668,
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
                        r_0,
                        ...,
                        e=e,
                        j=j,
                        z=z,
                        z2_0=z2_0,
                    )
                    ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    ub = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda r_0: xp.astype(r_0, xp.float32),
                        ub,
                        ...,
                        r_0=r_0,
                    )
                    lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    lb = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda r_0: xp.astype(
                            (r_0)
                            - (
                                xp.full(
                                    (),
                                    0.000000000021555,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                            xp.float32,
                        ),
                        lb,
                        ...,
                        r_0=r_0,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                            cond_0_1_2_0_1,
                            ...,
                            ub=ub,
                            lb=lb,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            z4_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            z4_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda z2_0: (z2_0) * (z2_0),
                                z4_0,
                                ...,
                                z2_0=z2_0,
                            )
                            f_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            f_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda z2_0, z, z4_0: (
                                    (z2_0)
                                    * (
                                        (
                                            (
                                                (
                                                    xp.full(
                                                        (),
                                                        -0.5,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            0.333333333333704,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (z2_0)
                                                * (
                                                    (
                                                        xp.full(
                                                            (),
                                                            -0.2500000000005929,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                (),
                                                                0.1999999921853749,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (z4_0)
                                            * (
                                                (
                                                    xp.full(
                                                        (),
                                                        -0.16666665744658113,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        (
                                                            xp.full(
                                                                (),
                                                                0.1429098594542405,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    (),
                                                                    -0.125052714602758,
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
                                f_0,
                                ...,
                                z2_0=z2_0,
                                z=z,
                                z4_0=z4_0,
                            )
                            lj: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            lj = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda j: (
                                    (
                                        (utils.Constant.eval(xp, device, lut_0))[
                                            xp.astype(j, xp.uint64)
                                        ]
                                    )
                                    - (
                                        xp.full(
                                            (),
                                            0.00000000001063904520037795,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                ),
                                lj,
                                ...,
                                j=j,
                            )
                            Lh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            Lh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda e: (
                                    (
                                        xp.full(
                                            (),
                                            0.693145751953125,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    * (xp.astype(e, xp.float64))
                                ),
                                Lh,
                                ...,
                                e=e,
                            )
                            Ll: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            Ll = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda e: (
                                    (
                                        xp.full(
                                            (),
                                            0.0000014286068203094173,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    * (xp.astype(e, xp.float64))
                                ),
                                Ll,
                                ...,
                                e=e,
                            )
                            Ll = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda Ll, z: (Ll) + (z),
                                Ll,
                                ...,
                                Ll=Ll,
                                z=z,
                            )
                            rh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            rh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda Lh, lj: (Lh) + (lj),
                                rh,
                                ...,
                                Lh=Lh,
                                lj=lj,
                            )
                            rl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            rl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda Lh, rh, lj, Ll, f_0: (
                                    (((Lh) - (rh)) + (lj)) + ((Ll) + (f_0))
                                ),
                                rl,
                                ...,
                                Lh=Lh,
                                rh=rh,
                                lj=lj,
                                Ll=Ll,
                                f_0=f_0,
                            )
                            fh: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            fh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda rh, rl: xp.astype((rh) + (rl), xp.float32),
                                fh,
                                ...,
                                rh=rh,
                                rl=rl,
                            )
                            Fl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            Fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda rh, fh, rl: (
                                    ((rh) - (xp.astype(fh, xp.float64))) + (rl)
                                ),
                                Fl,
                                ...,
                                rh=rh,
                                fh=fh,
                                rl=rl,
                            )
                            fl: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda Fl: xp.astype(Fl, xp.float32),
                                fl,
                                ...,
                                Fl=Fl,
                            )
                            tfl: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            tfl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda fl: (
                                    (fl)
                                    * (xp.full((), 2, dtype=xp.float32, device=device))
                                ),
                                tfl,
                                ...,
                                fl=fl,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda fh, tfl: utils._cast_bool(
                                        xp, (((fh) + (tfl)) - (fh)) == (tfl)
                                    ),
                                    cond_0_1_2_3_0,
                                    ...,
                                    fh=fh,
                                    tfl=tfl,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    fl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_0,
                                        lambda fl, Fl: (
                                            (fl)
                                            + (
                                                (
                                                    xp.copysign(
                                                        xp.full(
                                                            (),
                                                            0.5,
                                                            dtype=xp.float32,
                                                            device=device,
                                                        ),
                                                        xp.astype(
                                                            (Fl)
                                                            - (
                                                                xp.astype(
                                                                    fl, xp.float64
                                                                )
                                                            ),
                                                            xp.float32,
                                                        ),
                                                    )
                                                )
                                                * (xp.abs(fl))
                                            )
                                        ),
                                        fl,
                                        ...,
                                        fl=fl,
                                        Fl=Fl,
                                    )

                                cond_0_1_2_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda cond_0_1_2_0_1, r_return: (
                                        (cond_0_1_2_0_1) & (~(r_return))
                                    ),
                                    cond_0_1_2_0_1,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                    r_return=r_return,
                                )

                            ub = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda fh, fl: (fh) + (fl),
                                ub,
                                ...,
                                fh=fh,
                                fl=fl,
                            )

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_1_0, lambda ub: ub, out, ..., ub=ub
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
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
