# Correctly-rounded hyperbolic cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/cosh/coshf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device, shape=(): xp.stack(
        [
            xp.full(shape, 4602678819172646912, dtype=xp.uint64, device=device),
            xp.full(shape, 4602777435163166068, dtype=xp.uint64, device=device),
            xp.full(shape, 4602878210562689295, dtype=xp.uint64, device=device),
            xp.full(shape, 4602981192656116561, dtype=xp.uint64, device=device),
            xp.full(shape, 4603086429763752315, dtype=xp.uint64, device=device),
            xp.full(shape, 4603193971263977898, dtype=xp.uint64, device=device),
            xp.full(shape, 4603303867616420408, dtype=xp.uint64, device=device),
            xp.full(shape, 4603416170385628897, dtype=xp.uint64, device=device),
            xp.full(shape, 4603530932265269013, dtype=xp.uint64, device=device),
            xp.full(shape, 4603648207102847435, dtype=xp.uint64, device=device),
            xp.full(shape, 4603768049924977698, dtype=xp.uint64, device=device),
            xp.full(shape, 4603890516963199277, dtype=xp.uint64, device=device),
            xp.full(shape, 4604015665680362023, dtype=xp.uint64, device=device),
            xp.full(shape, 4604143554797588354, dtype=xp.uint64, device=device),
            xp.full(shape, 4604274244321825833, dtype=xp.uint64, device=device),
            xp.full(shape, 4604407795574003077, dtype=xp.uint64, device=device),
            xp.full(shape, 4604544271217802189, dtype=xp.uint64, device=device),
            xp.full(shape, 4604683735289061236, dtype=xp.uint64, device=device),
            xp.full(shape, 4604826253225820551, dtype=xp.uint64, device=device),
            xp.full(shape, 4604971891899026963, dtype=xp.uint64, device=device),
            xp.full(shape, 4605120719643910363, dtype=xp.uint64, device=device),
            xp.full(shape, 4605272806292047333, dtype=xp.uint64, device=device),
            xp.full(shape, 4605428223204126864, dtype=xp.uint64, device=device),
            xp.full(shape, 4605587043303433565, dtype=xp.uint64, device=device),
            xp.full(shape, 4605749341110064045, dtype=xp.uint64, device=device),
            xp.full(shape, 4605915192775892551, dtype=xp.uint64, device=device),
            xp.full(shape, 4606084676120302236, dtype=xp.uint64, device=device),
            xp.full(shape, 4606257870666698857, dtype=xp.uint64, device=device),
            xp.full(shape, 4606434857679824007, dtype=xp.uint64, device=device),
            xp.full(shape, 4606615720203885407, dtype=xp.uint64, device=device),
            xp.full(shape, 4606800543101522138, dtype=xp.uint64, device=device),
            xp.full(shape, 4606989413093623104, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
)


def cosh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded hyperbolic cosine function for binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cosh_impl(xp, shape, device, x)
    return out


def cosh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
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
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) > (xp.full(shape, 2238032376, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, x: (x) * (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(
                    shape, float("inf"), dtype=xp.float32, device=device
                ),
                out,
                ...,
                shape=shape,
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

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) < (xp.full(shape, 2080374784, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax) < (xp.full(shape, 1946157056, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, ax: utils._cast_bool(
                        xp,
                        (ax)
                        < (xp.full(shape, 1711276032, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape, x: utils.mul_add_float32(
                            xp,
                            xp.abs(x),
                            xp.full(
                                shape, 2.9802322e-8, dtype=xp.float32, device=device
                            ),
                            xp.full(shape, 1.0, dtype=xp.float32, device=device),
                        ),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, x: (
                        (
                            (
                                (xp.full(shape, 0.5, dtype=xp.float32, device=device))
                                * (x)
                            )
                            * (x)
                        )
                        + (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, z2: (z2) * (z2),
                z4,
                ...,
                shape=shape,
                z2=z2,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, z2, z4: xp.astype(
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.4999999999999984,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            shape,
                                            0.04166666666748819,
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
                                            0.0013888887416776143,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z2)
                                        * (
                                            xp.full(
                                                shape,
                                                2.4812354013894482e-5,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                z2=z2,
                z4=z4,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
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
        a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z: (
                (xp.full(shape, 46.16624130844683, dtype=xp.float64, device=device))
                * (z)
            ),
            a,
            ...,
            shape=shape,
            z=z,
        )
        ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ia = utils._apply_where_with_out(
            xp, cond_0, lambda shape, a: xp.round(a), ia, ..., shape=shape, a=a
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond_0, lambda shape, a, ia: (a) - (ia), h, ..., shape=shape, a=a, ia=ia
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        ja: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ja = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ia: (
                (ia)
                + (xp.full(shape, 6755399441055744.0, dtype=xp.float64, device=device))
            ),
            ja,
            ...,
            shape=shape,
            ia=ia,
        )
        jp: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        jp = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ja: xp.astype(
                utils._view_float64_as_uint64(xp, ja), xp.int64
            ),
            jp,
            ...,
            shape=shape,
            ja=ja,
        )
        jm: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        jm = utils._apply_where_with_out(
            xp, cond_0, lambda shape, jp: -(jp), jm, ..., shape=shape, jp=jp
        )
        sp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sp = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, jp: utils._view_uint64_as_float64(
                xp,
                (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            (jp) & (xp.full(shape, 31, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                    )
                )
                + (
                    (
                        xp.astype(
                            (jp) >> (xp.full(shape, 5, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                ),
            ),
            sp,
            ...,
            shape=shape,
            jp=jp,
        )
        sm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sm = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, jm: utils._view_uint64_as_float64(
                xp,
                (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            (jm) & (xp.full(shape, 31, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                    )
                )
                + (
                    (
                        xp.astype(
                            (jm) >> (xp.full(shape, 5, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                ),
            ),
            sm,
            ...,
            shape=shape,
            jm=jm,
        )
        te: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        te = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, h2: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (h2)
                    * (
                        xp.full(
                            shape,
                            0.0002345984913513542,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            te,
            ...,
            shape=shape,
            h2=h2,
        )
        to: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        to = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, h2: (
                (xp.full(shape, 0.021660849391257477, dtype=xp.float64, device=device))
                + (
                    (h2)
                    * (
                        xp.full(
                            shape,
                            1.6938658699950235e-6,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            to,
            ...,
            shape=shape,
            h2=h2,
        )
        rp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rp = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, sp, te, h, to: (sp) * ((te) + ((h) * (to))),
            rp,
            ...,
            shape=shape,
            sp=sp,
            te=te,
            h=h,
            to=to,
        )
        rm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rm = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, sm, te, h, to: (sm) * ((te) - ((h) * (to))),
            rm,
            ...,
            shape=shape,
            sm=sm,
            te=te,
            h=h,
            to=to,
        )
        r_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, rp, rm: (rp) + (rm),
            r_0,
            ...,
            shape=shape,
            rp=rp,
            rm=rm,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_0: xp.astype(r_0, xp.float32),
            ub,
            ...,
            shape=shape,
            r_0=r_0,
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_0: xp.astype(
                (r_0)
                - ((xp.full(shape, 1.45e-10, dtype=xp.float64, device=device)) * (r_0)),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r_0=r_0,
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ub, lb: utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2_3_0,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2_3_0):
            h = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, z, ia: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    46.16624128818512,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        )
                        - (ia)
                    )
                    + (
                        (
                            xp.full(
                                shape,
                                2.026170940661134e-8,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (z)
                    )
                ),
                h,
                ...,
                shape=shape,
                z=z,
                ia=ia,
            )
            h2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, h: (h) * (h),
                h2,
                ...,
                shape=shape,
                h=h,
            )
            te = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, h2: (
                    (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (h2)
                            * (
                                xp.full(
                                    shape,
                                    0.0002345961982022468,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                    + (
                        ((h2) * (h2))
                        * (
                            (
                                xp.full(
                                    shape,
                                    9.172562701702629e-9,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h2)
                                * (
                                    xp.full(
                                        shape,
                                        1.4345723178374038e-13,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                ),
                te,
                ...,
                shape=shape,
                h2=h2,
            )
            to = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, h2: (
                    (
                        xp.full(
                            shape, 0.02166084939249829, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (h2)
                        * (
                            (
                                xp.full(
                                    shape,
                                    1.6938509724129055e-6,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h2)
                                * (
                                    xp.full(
                                        shape,
                                        3.973729405780548e-11,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                ),
                to,
                ...,
                shape=shape,
                h2=h2,
            )
            r_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, sp, te, h, to, sm: (
                    ((sp) * ((te) + ((h) * (to)))) + ((sm) * ((te) - ((h) * (to))))
                ),
                r_0,
                ...,
                shape=shape,
                sp=sp,
                te=te,
                h=h,
                to=to,
                sm=sm,
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, r_0: xp.astype(r_0, xp.float32),
                ub,
                ...,
                shape=shape,
                r_0=r_0,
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
        out = utils._apply_where_with_out(
            xp, cond_0, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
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

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
