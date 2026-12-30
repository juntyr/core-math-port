# Correctly-rounded arc-cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/50864ddfb13a26e08ae7a963671e7420023023b2/src/binary32/acos/acosf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acos"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[26]], utils.float64]] = (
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
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 3.141592653589793, dtype=xp.float64, device=device),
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
            lambda shape, t: utils._cast_bool(
                xp,
                (utils._view_float32_as_uint32(xp, t))
                == (xp.full(shape, 1065353216, dtype=xp.uint32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond):
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float32, device=device),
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
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: utils._cast_bool(
                xp,
                (utils._view_float32_as_uint32(xp, t))
                == (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
            ),
            cond_0,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(
                    shape, 3.1415927, dtype=xp.float32, device=device
                ),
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ax = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: (
                (utils._view_float32_as_uint32(xp, t))
                << (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            shape=shape,
            t=t,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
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


def acos[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arc-cosine function for binary32 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acos_impl(xp, shape, device, x)
    return out


def acos_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                xp, (ax) >= (xp.full(shape, 2130706432, dtype=xp.uint32, device=device))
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
                xp, (ax) < (xp.full(shape, 2126684636, dtype=xp.uint32, device=device))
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
                    (ax) < (xp.full(shape, 1073741824, dtype=xp.uint32, device=device)),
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
                    lambda shape: xp.full(
                        shape, 1.5707964, dtype=xp.float32, device=device
                    ),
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
                                            0.9999999997220561,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z2)
                                        * (
                                            xp.full(
                                                shape,
                                                0.1666675305523315,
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
                                                0.07491953938381704,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.047534405138862854,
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
                                                -0.024905344107261872,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.6698889818036169,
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
                                                    -5.003757071019054,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        27.02642690834356,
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
                                                -103.66551324982036,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    288.04495822181497,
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
                                                    -580.9121849063603,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        842.6925540871983,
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
                                                    -857.2868238883075,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        581.0567760763246,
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
                                                        -235.92908248702702,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z2)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            43.51567221246845,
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
                lambda shape, r: xp.astype(
                    (
                        xp.full(
                            shape, 1.5707963270725467, dtype=xp.float64, device=device
                        )
                    )
                    - (r),
                    xp.float32,
                ),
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
                lambda shape, r: xp.astype(
                    (
                        xp.full(
                            shape, 1.5707963265172467, dtype=xp.float64, device=device
                        )
                    )
                    - (r),
                    xp.float32,
                ),
                lb,
                ...,
                shape=shape,
                r=r,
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
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    == (xp.full(shape, 847807907, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_1_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(
                        shape, 1.5707964, dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    == (xp.full(shape, 964846114, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_1_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(
                        shape, 1.5705477, dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, xs: (xs) * (xs),
                x2,
                ...,
                shape=shape,
                xs=xs,
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, xs: (
                    (
                        xp.full(
                            shape, 1.5707963267948966, dtype=xp.float64, device=device
                        )
                    )
                    - (xs)
                ),
                impure_0,
                ...,
                shape=shape,
                xs=xs,
            )
            impure_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, xs, x2: (xs) * (x2),
                impure_0_0,
                ...,
                shape=shape,
                xs=xs,
                x2=x2,
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, x2: poly12(
                    xp,
                    shape,
                    device,
                    x2,
                    xp.full(shape, 0, dtype=xp.uint64, device=device),
                ),
                impure_0_1,
                ...,
                shape=shape,
                x2=x2,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, impure_0, impure_0_0, impure_0_1: (
                    (impure_0) - ((impure_0_0) * (impure_0_1))
                ),
                r,
                ...,
                shape=shape,
                impure_0=impure_0,
                impure_0_0=impure_0_0,
                impure_0_1=impure_0_1,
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
            z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, bx: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) - (bx)
                ),
                z_0,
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
                lambda shape, z_0, xs: xp.copysign(xp.sqrt(z_0), xs),
                s,
                ...,
                shape=shape,
                z_0=z_0,
                xs=xs,
            )
            impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, t: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 12, dtype=xp.uint64, device=device))
                    + (
                        xp.astype(
                            (utils._view_float32_as_uint32(xp, t))
                            >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    ),
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                t=t,
            )
            impure_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, s: s,
                impure_0_0_1,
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
                lambda shape, z_0: poly12(
                    xp,
                    shape,
                    device,
                    z_0,
                    xp.full(shape, 14, dtype=xp.uint64, device=device),
                ),
                impure_0_1_0,
                ...,
                shape=shape,
                z_0=z_0,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, impure_0_1_2, impure_0_0_1, impure_0_1_0: (
                    (impure_0_1_2) + ((impure_0_0_1) * (impure_0_1_0))
                ),
                r,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
                impure_0_0_1=impure_0_0_1,
                impure_0_1_0=impure_0_1_0,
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
    print("not all control flow returned in cr_acosf\n", end="")
    raise RuntimeError()
