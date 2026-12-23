# Correctly-rounded hyperbolic cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/cosh/coshf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 4602678819172646912, dtype=xp.uint64, device=device),
            xp.full((), 4602777435163166068, dtype=xp.uint64, device=device),
            xp.full((), 4602878210562689295, dtype=xp.uint64, device=device),
            xp.full((), 4602981192656116561, dtype=xp.uint64, device=device),
            xp.full((), 4603086429763752315, dtype=xp.uint64, device=device),
            xp.full((), 4603193971263977898, dtype=xp.uint64, device=device),
            xp.full((), 4603303867616420408, dtype=xp.uint64, device=device),
            xp.full((), 4603416170385628897, dtype=xp.uint64, device=device),
            xp.full((), 4603530932265269013, dtype=xp.uint64, device=device),
            xp.full((), 4603648207102847435, dtype=xp.uint64, device=device),
            xp.full((), 4603768049924977698, dtype=xp.uint64, device=device),
            xp.full((), 4603890516963199277, dtype=xp.uint64, device=device),
            xp.full((), 4604015665680362023, dtype=xp.uint64, device=device),
            xp.full((), 4604143554797588354, dtype=xp.uint64, device=device),
            xp.full((), 4604274244321825833, dtype=xp.uint64, device=device),
            xp.full((), 4604407795574003077, dtype=xp.uint64, device=device),
            xp.full((), 4604544271217802189, dtype=xp.uint64, device=device),
            xp.full((), 4604683735289061236, dtype=xp.uint64, device=device),
            xp.full((), 4604826253225820551, dtype=xp.uint64, device=device),
            xp.full((), 4604971891899026963, dtype=xp.uint64, device=device),
            xp.full((), 4605120719643910363, dtype=xp.uint64, device=device),
            xp.full((), 4605272806292047333, dtype=xp.uint64, device=device),
            xp.full((), 4605428223204126864, dtype=xp.uint64, device=device),
            xp.full((), 4605587043303433565, dtype=xp.uint64, device=device),
            xp.full((), 4605749341110064045, dtype=xp.uint64, device=device),
            xp.full((), 4605915192775892551, dtype=xp.uint64, device=device),
            xp.full((), 4606084676120302236, dtype=xp.uint64, device=device),
            xp.full((), 4606257870666698857, dtype=xp.uint64, device=device),
            xp.full((), 4606434857679824007, dtype=xp.uint64, device=device),
            xp.full((), 4606615720203885407, dtype=xp.uint64, device=device),
            xp.full((), 4606800543101522138, dtype=xp.uint64, device=device),
            xp.full((), 4606989413093623104, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
)


def cosh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded hyperbolic cosine function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = cosh_impl(xp, device, x)
    return out


def cosh_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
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
                    xp, (ax) > (xp.full((), 2238032376, dtype=xp.uint32, device=device))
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
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda x: (x) * (x), out, ..., x=x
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
                        lambda: xp.full(
                            (), float("inf"), dtype=xp.float32, device=device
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
                                (), float("inf"), dtype=xp.float32, device=device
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
                lambda ax: utils._cast_bool(
                    xp, (ax) < (xp.full((), 2080374784, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            < (xp.full((), 1946157056, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda ax: utils._cast_bool(
                                    xp,
                                    (ax)
                                    < (
                                        xp.full(
                                            (),
                                            1711276032,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2,
                                ...,
                                ax=ax,
                            )
                            if xp.any(cond_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda x: utils.mul_add_float32(
                                            xp,
                                            xp.abs(x),
                                            xp.full(
                                                (),
                                                0.000000029802322,
                                                dtype=xp.float32,
                                                device=device,
                                            ),
                                            xp.full(
                                                (), 1, dtype=xp.float32, device=device
                                            ),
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
                                lambda x: (
                                    (
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    0.5,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            )
                                            * (x)
                                        )
                                        * (x)
                                    )
                                    + (xp.full((), 1, dtype=xp.float32, device=device))
                                ),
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

                z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z2 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z: (z) * (z), z2, ..., z=z
                )
                z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z4 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z2: (z2) * (z2), z4, ..., z2=z2
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda z2, z4: xp.astype(
                            (xp.full((), 1, dtype=xp.float64, device=device))
                            + (
                                (z2)
                                * (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                0.4999999999999984,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    (),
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
                                                    (),
                                                    0.0013888887416776143,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.000024812354013894482,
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
                        z2=z2,
                        z4=z4,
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

        a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (
                (xp.full((), 46.16624130844683, dtype=xp.float64, device=device)) * (z)
            ),
            a,
            ...,
            z=z,
        )
        ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ia = utils._apply_where_with_out(xp, cond, lambda a: xp.round(a), ia, ..., a=a)
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond, lambda a, ia: (a) - (ia), h, ..., a=a, ia=ia
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(xp, cond, lambda h: (h) * (h), h2, ..., h=h)
        ja: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ja = utils._apply_where_with_out(
            xp,
            cond,
            lambda ia: (
                (ia) + (xp.full((), 6755399441055744, dtype=xp.float64, device=device))
            ),
            ja,
            ...,
            ia=ia,
        )
        jp: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jp = utils._apply_where_with_out(
            xp,
            cond,
            lambda ja: xp.astype(utils._view_float64_as_uint64(xp, ja), xp.int64),
            jp,
            ...,
            ja=ja,
        )
        jm: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jm = utils._apply_where_with_out(xp, cond, lambda jp: -(jp), jm, ..., jp=jp)
        sp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sp = utils._apply_where_with_out(
            xp,
            cond,
            lambda jp: utils._view_uint64_as_float64(
                xp,
                (
                    (utils.Constant.eval(xp, device, lut_0_1))[
                        xp.astype(
                            (jp) & (xp.full((), 31, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    ]
                )
                + (
                    (
                        xp.astype(
                            (jp) >> (xp.full((), 5, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                ),
            ),
            sp,
            ...,
            jp=jp,
        )
        sm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sm = utils._apply_where_with_out(
            xp,
            cond,
            lambda jm: utils._view_uint64_as_float64(
                xp,
                (
                    (utils.Constant.eval(xp, device, lut_0_1))[
                        xp.astype(
                            (jm) & (xp.full((), 31, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    ]
                )
                + (
                    (
                        xp.astype(
                            (jm) >> (xp.full((), 5, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                ),
            ),
            sm,
            ...,
            jm=jm,
        )
        te: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        te = utils._apply_where_with_out(
            xp,
            cond,
            lambda h2: (
                (xp.full((), 1, dtype=xp.float64, device=device))
                + (
                    (h2)
                    * (
                        xp.full(
                            (), 0.0002345984913513542, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            te,
            ...,
            h2=h2,
        )
        to: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        to = utils._apply_where_with_out(
            xp,
            cond,
            lambda h2: (
                (xp.full((), 0.021660849391257477, dtype=xp.float64, device=device))
                + (
                    (h2)
                    * (
                        xp.full(
                            (),
                            0.0000016938658699950235,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            to,
            ...,
            h2=h2,
        )
        rp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rp = utils._apply_where_with_out(
            xp,
            cond,
            lambda sp, te, h, to: (sp) * ((te) + ((h) * (to))),
            rp,
            ...,
            sp=sp,
            te=te,
            h=h,
            to=to,
        )
        rm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rm = utils._apply_where_with_out(
            xp,
            cond,
            lambda sm, te, h, to: (sm) * ((te) - ((h) * (to))),
            rm,
            ...,
            sm=sm,
            te=te,
            h=h,
            to=to,
        )
        r_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r_0 = utils._apply_where_with_out(
            xp, cond, lambda rp, rm: (rp) + (rm), r_0, ..., rp=rp, rm=rm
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
            lambda r_0: xp.astype(
                (r_0)
                - (
                    (xp.full((), 0.000000000145, dtype=xp.float64, device=device))
                    * (r_0)
                ),
                xp.float32,
            ),
            lb,
            ...,
            r_0=r_0,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                cond_0_0_1,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0_1):
                h = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda z, ia: (
                        (
                            (
                                (
                                    xp.full(
                                        (),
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
                                    (),
                                    0.00000002026170940661134,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        )
                    ),
                    h,
                    ...,
                    z=z,
                    ia=ia,
                )
                h2 = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda h: (h) * (h), h2, ..., h=h
                )
                te = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda h2: (
                        (
                            (xp.full((), 1, dtype=xp.float64, device=device))
                            + (
                                (h2)
                                * (
                                    xp.full(
                                        (),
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
                                        (),
                                        0.000000009172562701702629,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (h2)
                                    * (
                                        xp.full(
                                            (),
                                            0.00000000000014345723178374038,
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
                    h2=h2,
                )
                to = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda h2: (
                        (
                            xp.full(
                                (), 0.02166084939249829, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (h2)
                            * (
                                (
                                    xp.full(
                                        (),
                                        0.0000016938509724129055,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (h2)
                                    * (
                                        xp.full(
                                            (),
                                            0.00000000003973729405780548,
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
                    h2=h2,
                )
                r_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda sp, te, h, to, sm: (
                        ((sp) * ((te) + ((h) * (to)))) + ((sm) * ((te) - ((h) * (to))))
                    ),
                    r_0,
                    ...,
                    sp=sp,
                    te=te,
                    h=h,
                    to=to,
                    sm=sm,
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda r_0: xp.astype(r_0, xp.float32),
                    ub,
                    ...,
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
