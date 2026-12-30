# Correctly-rounded arc-sine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/asin/asinf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["asin"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[24]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.1666666666666473, dtype=xp.float64, device=device),
                xp.full(shape, 0.07500000000425495, dtype=xp.float64, device=device),
                xp.full(shape, 0.044642856775806136, dtype=xp.float64, device=device),
                xp.full(shape, 0.030381960865898193, dtype=xp.float64, device=device),
                xp.full(shape, 0.022371723076598973, dtype=xp.float64, device=device),
                xp.full(shape, 0.01736016508415668, dtype=xp.float64, device=device),
                xp.full(shape, 0.01388117521087077, dtype=xp.float64, device=device),
                xp.full(shape, 0.012193412697105537, dtype=xp.float64, device=device),
                xp.full(shape, 0.0064317722535114155, dtype=xp.float64, device=device),
                xp.full(shape, 0.019772599269663224, dtype=xp.float64, device=device),
                xp.full(shape, -0.016582844751635805, dtype=xp.float64, device=device),
                xp.full(shape, 0.03214361520381252, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730947, dtype=xp.float64, device=device),
                xp.full(shape, 0.11785113019794026, dtype=xp.float64, device=device),
                xp.full(shape, 0.026516504277464867, dtype=xp.float64, device=device),
                xp.full(shape, 0.007891817376506467, dtype=xp.float64, device=device),
                xp.full(shape, 0.0026853981502991025, dtype=xp.float64, device=device),
                xp.full(shape, 0.000988848836905083, dtype=xp.float64, device=device),
                xp.full(shape, 0.00038253952347123667, dtype=xp.float64, device=device),
                xp.full(shape, 0.00015842231966484147, dtype=xp.float64, device=device),
                xp.full(shape, 5.141249514992934e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.100236375743145e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.66352623873716e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.1931983490736225e-5, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def as_special[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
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
            lambda shape, ax: utils._cast_bool(
                xp, (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            out = utils._apply_where_with_out(
                xp, cond, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, float("nan"), dtype=xp.float32, device=device),
            out,
            ...,
            shape=shape,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in as_special\n", end="")
    raise RuntimeError()


def poly12[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    z: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[Shape, Device, utils.usize],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    z = utils._copy_array(xp, z)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c0 = (utils._index_array(xp, utils.Constant.eval(xp, device, clut), c)) + (
        (z)
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
            )
        )
    )
    c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2 = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
        )
    ) + (
        (z)
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c) + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
            )
        )
    )
    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c4 = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
        )
    ) + (
        (z)
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c) + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
            )
        )
    )
    c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c6 = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
        )
    ) + (
        (z)
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c) + (xp.full(shape, 7, dtype=xp.uint64, device=device)),
            )
        )
    )
    c8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c8 = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c) + (xp.full(shape, 8, dtype=xp.uint64, device=device)),
        )
    ) + (
        (z)
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c) + (xp.full(shape, 9, dtype=xp.uint64, device=device)),
            )
        )
    )
    c10: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c10 = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c) + (xp.full(shape, 10, dtype=xp.uint64, device=device)),
        )
    ) + (
        (z)
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c) + (xp.full(shape, 11, dtype=xp.uint64, device=device)),
            )
        )
    )
    c0 = (c0) + ((c2) * (z2))
    c4 = (c4) + ((c6) * (z2))
    c8 = (c8) + ((z2) * (c10))
    c0 = (c0) + ((z4) * ((c4) + ((z4) * (c8))))
    out = c0
    return out
    return out


def asin[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arc-sine function for binary32 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = asin_impl(xp, shape, device, x)
    return out


def asin_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    xs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xs = xp.astype(x, xp.float64)
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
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
            lambda shape, ax: utils._cast_bool(
                xp, (ax) > (xp.full(shape, 2130706432, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            impure: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: as_special(xp, shape, device, x),
                impure,
                ...,
                shape=shape,
                x=x,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) < (xp.full(shape, 2126680064, dtype=xp.uint32, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0):
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax) < (xp.full(shape, 1929379840, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: utils.mul_add_float32(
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

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z = utils._apply_where_with_out(
                xp, cond_0, lambda shape, xs: xs, z, ..., shape=shape, xs=xs
            )
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, z2: (z2) * (z2), z4, ..., shape=shape, z2=z2
            )
            z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z8 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, z4: (z4) * (z4), z8, ..., shape=shape, z4=z4
            )
            z16: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z16 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, z8: (z8) * (z8), z16, ..., shape=shape, z8=z8
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, z2, z4, z8, z16: (
                    (z)
                    * (
                        (
                            (
                                (
                                    (
                                        xp.full(
                                            shape,
                                            1.000000000000001,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z2)
                                        * (
                                            xp.full(
                                                shape,
                                                0.16666694674143204,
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
                                                0.07497112542795417,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.0458179575336707,
                                                    dtype=xp.float64,
                                                    device=device,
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
                                            xp.full(
                                                shape,
                                                0.005331008900413985,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.34410258152367046,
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
                                                    -2.680930042099564,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        15.541270760972983,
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
                        + (
                            (z16)
                            * (
                                (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                -63.17329833405016,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    184.79515144873312,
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
                                                    -390.0198166803775,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        589.2790780950768,
                                                        dtype=xp.float64,
                                                        device=device,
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
                                                xp.full(
                                                    shape,
                                                    -621.89777643639,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        435.8403729646551,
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
                                                        -182.48552714860514,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z2)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            34.63705332873756,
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
                r,
                ...,
                shape=shape,
                z=z,
                z2=z2,
                z4=z4,
                z8=z8,
                z16=z16,
            )
            ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r: xp.astype(r, xp.float32),
                ub,
                ...,
                shape=shape,
                r=r,
            )
            lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            lb = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r, z: xp.astype(
                    (r)
                    - (
                        (z)
                        * (
                            xp.full(
                                shape,
                                9.015999891115456e-10,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    xp.float32,
                ),
                lb,
                ...,
                shape=shape,
                r=r,
                z=z,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ub, lb: utils._cast_bool(xp, (ub) == (lb)),
                cond_0_0_1,
                ...,
                shape=shape,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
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

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) < (xp.full(shape, 2113929216, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1_2):
            z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z_0 = utils._apply_where_with_out(
                xp, cond_0_0_1_2, lambda shape, xs: xs, z_0, ..., shape=shape, xs=xs
            )
            z2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, z_0: (z_0) * (z_0),
                z2_0,
                ...,
                shape=shape,
                z_0=z_0,
            )
            c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, z2_0: poly12(
                    xp,
                    shape,
                    device,
                    z2_0,
                    xp.full(shape, 0, dtype=xp.uint64, device=device),
                ),
                impure_0,
                ...,
                shape=shape,
                z2_0=z2_0,
            )
            c0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, impure_0: impure_0,
                c0,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, z_0, z2_0, c0: (z_0) + (((z_0) * (z2_0)) * (c0)),
                r,
                ...,
                shape=shape,
                z_0=z_0,
                z2_0=z2_0,
                c0=c0,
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
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1_2_3):
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    == (xp.full(shape, 2119526538, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (
                        (
                            xp.copysign(
                                xp.full(
                                    shape, 0.72992426, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                        + (
                            xp.copysign(
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    == (xp.full(shape, 2115007540, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x: (
                        (
                            xp.copysign(
                                xp.full(
                                    shape, 0.56112206, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                        + (
                            xp.copysign(
                                xp.full(
                                    shape, 1.4901161e-8, dtype=xp.float32, device=device
                                ),
                                x,
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            bx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            bx = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, xs: xp.abs(xs),
                bx,
                ...,
                shape=shape,
                xs=xs,
            )
            z_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, bx: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) - (bx)
                ),
                z_0_1,
                ...,
                shape=shape,
                bx=bx,
            )
            s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            s = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, z_0_1: xp.sqrt(z_0_1),
                s,
                ...,
                shape=shape,
                z_0_1=z_0_1,
            )
            impure_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, s: s,
                impure_0_0,
                ...,
                shape=shape,
                s=s,
            )
            impure_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, z_0_1: poly12(
                    xp,
                    shape,
                    device,
                    z_0_1,
                    xp.full(shape, 12, dtype=xp.uint64, device=device),
                ),
                impure_0_1_0,
                ...,
                shape=shape,
                z_0_1=z_0_1,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, impure_0_0, impure_0_1_0: (
                    (
                        xp.full(
                            shape, 1.5707963267948966, dtype=xp.float64, device=device
                        )
                    )
                    - ((impure_0_0) * (impure_0_1_0))
                ),
                r,
                ...,
                shape=shape,
                impure_0_0=impure_0_0,
                impure_0_1_0=impure_0_1_0,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r, xs: xp.copysign(r, xs),
                r,
                ...,
                shape=shape,
                r=r,
                xs=xs,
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
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            out,
            ...,
            shape=shape,
            r=r,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_asinf\n", end="")
    raise RuntimeError()
