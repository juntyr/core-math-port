# Correctly-rounded half-revolution arc-cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/acospi/acospif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acospi"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[130]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.31830988618379064, dtype=xp.float64, device=device),
                xp.full(shape, 0.05305164769736625, dtype=xp.float64, device=device),
                xp.full(shape, 0.023873241441162645, dtype=xp.float64, device=device),
                xp.full(shape, 0.014210265648377423, dtype=xp.float64, device=device),
                xp.full(shape, 0.00967069454939692, dtype=xp.float64, device=device),
                xp.full(shape, 0.007127294943345352, dtype=xp.float64, device=device),
                xp.full(shape, 0.0054123088854984595, dtype=xp.float64, device=device),
                xp.full(shape, 0.0054941925043860435, dtype=xp.float64, device=device),
                xp.full(shape, 0.49999999998995076, dtype=xp.float64, device=device),
                xp.full(shape, -0.06830988526542055, dtype=xp.float64, device=device),
                xp.full(shape, 0.028345020403629382, dtype=xp.float64, device=device),
                xp.full(shape, -0.016167029449478044, dtype=xp.float64, device=device),
                xp.full(shape, 0.01070943653063092, dtype=xp.float64, device=device),
                xp.full(shape, -0.007652978565306432, dtype=xp.float64, device=device),
                xp.full(shape, 0.005335533266464206, dtype=xp.float64, device=device),
                xp.full(shape, -0.0026333050557125395, dtype=xp.float64, device=device),
                xp.full(shape, 0.49999999952078344, dtype=xp.float64, device=device),
                xp.full(shape, -0.06830986073948833, dtype=xp.float64, device=device),
                xp.full(shape, 0.028344464767354173, dtype=xp.float64, device=device),
                xp.full(shape, -0.016159946510885016, dtype=xp.float64, device=device),
                xp.full(shape, 0.010654488243861775, dtype=xp.float64, device=device),
                xp.full(shape, -0.007393236218625197, dtype=xp.float64, device=device),
                xp.full(shape, 0.004642228742710111, dtype=xp.float64, device=device),
                xp.full(shape, -0.001826894552556536, dtype=xp.float64, device=device),
                xp.full(shape, 0.49999999483623414, dtype=xp.float64, device=device),
                xp.full(shape, -0.06830969111395047, dtype=xp.float64, device=device),
                xp.full(shape, 0.02834181593211837, dtype=xp.float64, device=device),
                xp.full(shape, -0.01613681384471718, dtype=xp.float64, device=device),
                xp.full(shape, 0.010532431562201716, dtype=xp.float64, device=device),
                xp.full(shape, -0.007004045811776552, dtype=xp.float64, device=device),
                xp.full(shape, 0.00394774332469213, dtype=xp.float64, device=device),
                xp.full(shape, -0.00129186689983247, dtype=xp.float64, device=device),
                xp.full(shape, 0.499999972035478, dtype=xp.float64, device=device),
                xp.full(shape, -0.0683090629285235, dtype=xp.float64, device=device),
                xp.full(shape, 0.028334370301561714, dtype=xp.float64, device=device),
                xp.full(shape, -0.016087593321521987, dtype=xp.float64, device=device),
                xp.full(shape, 0.010336417923139498, dtype=xp.float64, device=device),
                xp.full(shape, -0.0065337733449434485, dtype=xp.float64, device=device),
                xp.full(shape, 0.003318343434143512, dtype=xp.float64, device=device),
                xp.full(shape, -0.0009293620753800756, dtype=xp.float64, device=device),
                xp.full(shape, 0.4999998982483317, dtype=xp.float64, device=device),
                xp.full(shape, -0.06830742580615927, dtype=xp.float64, device=device),
                xp.full(shape, 0.02831876408813582, dtype=xp.float64, device=device),
                xp.full(shape, -0.01600473147816068, dtype=xp.float64, device=device),
                xp.full(shape, 0.010071756089994829, dtype=xp.float64, device=device),
                xp.full(shape, -0.006025242185043103, dtype=xp.float64, device=device),
                xp.full(shape, 0.002774074164502572, dtype=xp.float64, device=device),
                xp.full(shape, -0.0006790543452815604, dtype=xp.float64, device=device),
                xp.full(shape, 0.49999971401979315, dtype=xp.float64, device=device),
                xp.full(shape, -0.06830400771647019, dtype=xp.float64, device=device),
                xp.full(shape, 0.028291536785706447, dtype=xp.float64, device=device),
                xp.full(shape, -0.01588402406007313, dtype=xp.float64, device=device),
                xp.full(shape, 0.00975009246422934, dtype=xp.float64, device=device),
                xp.full(shape, -0.005509998564443676, dtype=xp.float64, device=device),
                xp.full(shape, 0.002314724387438669, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005032260093581129, dtype=xp.float64, device=device),
                xp.full(shape, 0.4999993288811753, dtype=xp.float64, device=device),
                xp.full(shape, -0.06829787058456117, dtype=xp.float64, device=device),
                xp.full(shape, 0.02824956969145477, dtype=xp.float64, device=device),
                xp.full(shape, -0.015724378671429857, dtype=xp.float64, device=device),
                xp.full(shape, 0.009385225179622859, dtype=xp.float64, device=device),
                xp.full(shape, -0.005008988611530038, dtype=xp.float64, device=device),
                xp.full(shape, 0.001932016650266531, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003777698015384437, dtype=xp.float64, device=device),
                xp.full(shape, 0.49999862054189037, dtype=xp.float64, device=device),
                xp.full(shape, -0.06828798201035122, dtype=xp.float64, device=device),
                xp.full(shape, 0.028190346834476125, dtype=xp.float64, device=device),
                xp.full(shape, -0.015527129485538686, dtype=xp.float64, device=device),
                xp.full(shape, 0.008990643644453681, dtype=xp.float64, device=device),
                xp.full(shape, -0.004534905112928049, dtype=xp.float64, device=device),
                xp.full(shape, 0.0016152454388246105, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00028696596361868227, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.49999743715562245, dtype=xp.float64, device=device),
                xp.full(shape, -0.0682732854890257, dtype=xp.float64, device=device),
                xp.full(shape, 0.028112062536902023, dtype=xp.float64, device=device),
                xp.full(shape, -0.01529527652877646, dtype=xp.float64, device=device),
                xp.full(shape, 0.008578305783998557, dtype=xp.float64, device=device),
                xp.full(shape, -0.00409455631822447, dtype=xp.float64, device=device),
                xp.full(shape, 0.001353776823971926, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00022037480993851409, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.49999560172579033, dtype=xp.float64, device=device),
                xp.full(shape, -0.06825275950876084, dtype=xp.float64, device=device),
                xp.full(shape, 0.02801362144639405, dtype=xp.float64, device=device),
                xp.full(shape, -0.01503281810632914, dtype=xp.float64, device=device),
                xp.full(shape, 0.008158178849581539, dtype=xp.float64, device=device),
                xp.full(shape, -0.0036907838870853128, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011380495632999778, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00017094592147442263, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.49999291770384074, dtype=xp.float64, device=device),
                xp.full(shape, -0.06822546192844604, dtype=xp.float64, device=device),
                xp.full(shape, 0.027894574076084967, dtype=xp.float64, device=device),
                xp.full(shape, -0.014744230356412454, dtype=xp.float64, device=device),
                xp.full(shape, 0.007738204747834519, dtype=xp.float64, device=device),
                xp.full(shape, -0.003323878775111286, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009598741584255129, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013384370789719762, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.49998917500047757, dtype=xp.float64, device=device),
                xp.full(shape, -0.06819055970415733, dtype=xp.float64, device=device),
                xp.full(shape, 0.027755020451573003, dtype=xp.float64, device=device),
                xp.full(shape, -0.014434092971678629, dtype=xp.float64, device=device),
                xp.full(shape, 0.0073244756411289, dtype=xp.float64, device=device),
                xp.full(shape, -0.0029925745075133816, dtype=xp.float64, device=device),
                xp.full(shape, 0.00081241793688122, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00010570399192569352, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4999841558466798, dtype=xp.float64, device=device),
                xp.full(shape, -0.06814734587118984, dtype=xp.float64, device=device),
                xp.full(shape, 0.027595503682921574, dtype=xp.float64, device=device),
                xp.full(shape, -0.014106838410046394, dtype=xp.float64, device=device),
                xp.full(shape, 0.006921494448252957, dtype=xp.float64, device=device),
                xp.full(shape, -0.0026947204203676355, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006900639292580665, dtype=xp.float64, device=device),
                xp.full(shape, -8.415513850335474e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.4999776401448277, dtype=xp.float64, device=device),
                xp.full(shape, -0.06809524636661032, dtype=xp.float64, device=device),
                xp.full(shape, 0.0274169066792878, dtype=xp.float64, device=device),
                xp.full(shape, -0.013766596827913393, dtype=xp.float64, device=device),
                xp.full(shape, 0.006532451900726738, dtype=xp.float64, device=device),
                xp.full(shape, -0.0024277253159630096, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005882324316513122, dtype=xp.float64, device=device),
                xp.full(shape, -6.750456758710982e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.4999694101123286, dtype=xp.float64, device=device),
                xp.full(shape, -0.06803381928269747, dtype=xp.float64, device=device),
                xp.full(shape, 0.027220359059896233, dtype=xp.float64, device=device),
                xp.full(shape, -0.013417110954495652, dtype=xp.float64, device=device),
                xp.full(shape, 0.006159485915362247, dtype=xp.float64, device=device),
                xp.full(shape, -0.002188841583759408, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005032052395692806, dtype=xp.float64, device=device),
                xp.full(shape, -5.453042765077486e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def acospi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded half-revolution arc-cosine function for binary32 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acospi_impl(xp, shape, device, x)
    return out


def acospi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    az: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    az = xp.astype(ax, xp.float64)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float32_as_uint32(xp, t))
            >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
        )
        & (xp.full(shape, 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: utils._cast_bool(
                xp, (e) >= (xp.full(shape, 127, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp, (x) == (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp, (x) == (xp.full(shape, -1.0, dtype=xp.float32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, 1.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, e, t: (
                    (
                        utils._cast_bool(
                            xp,
                            (e) == (xp.full(shape, 255, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (utils._view_float32_as_uint32(xp, t))
                                << (xp.full(shape, 9, dtype=xp.uint32, device=device))
                            )
                            != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                e=e,
                t=t,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, x: (x) + (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=xp.float32, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (xp.full(shape, 146, dtype=xp.int32, device=device)) - (e),
            s,
            ...,
            shape=shape,
            e=e,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            i,
            ...,
            shape=shape,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s: utils._cast_bool(
                xp, (s) < (xp.full(shape, 32, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            s=s,
        )
        if xp.any(cond_0_1):
            i = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t, s: xp.astype(
                    (
                        (
                            (utils._view_float32_as_uint32(xp, t))
                            & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
                        )
                        | (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
                    )
                    >> (xp.astype(s, xp.uint32)),
                    xp.int32,
                ),
                i,
                ...,
                shape=shape,
                t=t,
                s=s,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        c: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        c = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 8, dtype=xp.uint64, device=device))
            ),
            c,
            ...,
            shape=shape,
            i=i,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4,
            ...,
            shape=shape,
            z2=z2,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: utils._cast_bool(
                xp, (i) == (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            i=i,
        )
        cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2):
            c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c, z2: (
                    (utils._index_array(xp, utils.Constant.eval(xp, device, clut), c))
                    + (
                        (z2)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c0,
                ...,
                shape=shape,
                c=c,
                z2=z2,
            )
            c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c, z2: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        (z2)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c2,
                ...,
                shape=shape,
                c=c,
                z2=z2,
            )
            c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c, z2: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        (z2)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c4,
                ...,
                shape=shape,
                c=c,
                z2=z2,
            )
            c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c6 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c, z2: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        (z2)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 7, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c6,
                ...,
                shape=shape,
                c=c,
                z2=z2,
            )
            c0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c0, c2, z4: (c0) + ((c2) * (z4)),
                c0,
                ...,
                shape=shape,
                c0=c0,
                c2=c2,
                z4=z4,
            )
            c4 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c4, c6, z4: (c4) + ((c6) * (z4)),
                c4,
                ...,
                shape=shape,
                c4=c4,
                c6=c6,
                z4=z4,
            )
            c0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, c4, z4, c0: utils.mul_add_float64(
                    xp, (c4) * (z4), z4, c0
                ),
                c0,
                ...,
                shape=shape,
                c4=c4,
                z4=z4,
                c0=c0,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, z, c0: xp.astype(
                    (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                    - ((z) * (c0)),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                z=z,
                c0=c0,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_0_1_2,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3):
            f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, az: xp.sqrt(
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) - (az)
                ),
                f,
                ...,
                shape=shape,
                az=az,
            )
            c0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c, az: (
                    (utils._index_array(xp, utils.Constant.eval(xp, device, clut), c))
                    + (
                        (az)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c0_0,
                ...,
                shape=shape,
                c=c,
                az=az,
            )
            c2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c2_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c, az: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        (az)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c2_0,
                ...,
                shape=shape,
                c=c,
                az=az,
            )
            c4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c4_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c, az: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        (az)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c4_0,
                ...,
                shape=shape,
                c=c,
                az=az,
            )
            c6_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c6_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c, az: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        (az)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 7, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                c6_0,
                ...,
                shape=shape,
                c=c,
                az=az,
            )
            c0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c0_0, c2_0, z2: (c0_0) + ((c2_0) * (z2)),
                c0_0,
                ...,
                shape=shape,
                c0_0=c0_0,
                c2_0=c2_0,
                z2=z2,
            )
            c4_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c4_0, c6_0, z2: (c4_0) + ((c6_0) * (z2)),
                c4_0,
                ...,
                shape=shape,
                c4_0=c4_0,
                c6_0=c6_0,
                z2=z2,
            )
            c0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, c0_0, c4_0, z4: (c0_0) + ((c4_0) * (z4)),
                c0_0,
                ...,
                shape=shape,
                c0_0=c0_0,
                c4_0=c4_0,
                z4=z4,
            )
            r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, t, c0_0, f, x: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 128, dtype=xp.uint64, device=device))
                            + (
                                xp.astype(
                                    (utils._view_float32_as_uint32(xp, t))
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    ),
                                    xp.uint64,
                                )
                            ),
                        )
                    )
                    + ((c0_0) * (xp.copysign(f, xp.astype(x, xp.float64))))
                ),
                r,
                ...,
                shape=shape,
                t=t,
                c0_0=c0_0,
                f=f,
                x=x,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r: xp.astype(r, xp.float32),
                out,
                ...,
                shape=shape,
                r=r,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_acospif\n", end="")
    raise RuntimeError()
