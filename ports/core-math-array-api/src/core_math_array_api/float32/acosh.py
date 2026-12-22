# Correctly-rounded inverse hyperbolic cosine function for binary32 format.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/acosh/acoshf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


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
                    == (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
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
                        lambda: xp.full((), 0, dtype=xp.float32, device=device),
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
                lambda t: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, t))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    > (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                t=t,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda x: (x) + (x), out, ..., x=x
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
                lambda t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                t=t,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda x: x, out, ..., x=x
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


def acosh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded inverse hyperbolic cosine function for binary32 format."""
    xp = utils.array_namespace(x)
    device = x.device
    out = acosh_impl(xp, device, x)
    return out


def acosh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ix: utils.ShapedArray[tuple[typing.Literal[129]], Device, utils.float64]
    ix = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.9922480620152783, dtype=xp.float64, device=device),
            xp.full((), 0.9846153846156085, dtype=xp.float64, device=device),
            xp.full((), 0.977099236639333, dtype=xp.float64, device=device),
            xp.full((), 0.9696969696960878, dtype=xp.float64, device=device),
            xp.full((), 0.962406015038141, dtype=xp.float64, device=device),
            xp.full((), 0.9552238805918023, dtype=xp.float64, device=device),
            xp.full((), 0.9481481481489027, dtype=xp.float64, device=device),
            xp.full((), 0.9411764705873793, dtype=xp.float64, device=device),
            xp.full((), 0.9343065693392418, dtype=xp.float64, device=device),
            xp.full((), 0.9275362318876432, dtype=xp.float64, device=device),
            xp.full((), 0.9208633093512617, dtype=xp.float64, device=device),
            xp.full((), 0.9142857142869616, dtype=xp.float64, device=device),
            xp.full((), 0.9078014184342464, dtype=xp.float64, device=device),
            xp.full((), 0.9014084507070947, dtype=xp.float64, device=device),
            xp.full((), 0.8951048950984841, dtype=xp.float64, device=device),
            xp.full((), 0.8888888888905058, dtype=xp.float64, device=device),
            xp.full((), 0.8827586206898559, dtype=xp.float64, device=device),
            xp.full((), 0.8767123287689174, dtype=xp.float64, device=device),
            xp.full((), 0.8707482993195299, dtype=xp.float64, device=device),
            xp.full((), 0.8648648648668313, dtype=xp.float64, device=device),
            xp.full((), 0.8590604026830988, dtype=xp.float64, device=device),
            xp.full((), 0.8533333333325572, dtype=xp.float64, device=device),
            xp.full((), 0.8476821192016359, dtype=xp.float64, device=device),
            xp.full((), 0.8421052631601924, dtype=xp.float64, device=device),
            xp.full((), 0.8366013071936322, dtype=xp.float64, device=device),
            xp.full((), 0.8311688311659964, dtype=xp.float64, device=device),
            xp.full((), 0.8258064516121522, dtype=xp.float64, device=device),
            xp.full((), 0.8205128205154324, dtype=xp.float64, device=device),
            xp.full((), 0.8152866242016898, dtype=xp.float64, device=device),
            xp.full((), 0.8101265822770074, dtype=xp.float64, device=device),
            xp.full((), 0.8050314465363044, dtype=xp.float64, device=device),
            xp.full((), 0.8000000000029104, dtype=xp.float64, device=device),
            xp.full((), 0.7950310558953788, dtype=xp.float64, device=device),
            xp.full((), 0.7901234567834763, dtype=xp.float64, device=device),
            xp.full((), 0.7852760736132041, dtype=xp.float64, device=device),
            xp.full((), 0.7804878048773389, dtype=xp.float64, device=device),
            xp.full((), 0.7757575757568702, dtype=xp.float64, device=device),
            xp.full((), 0.7710843373497482, dtype=xp.float64, device=device),
            xp.full((), 0.766467065870529, dtype=xp.float64, device=device),
            xp.full((), 0.7619047619082266, dtype=xp.float64, device=device),
            xp.full((), 0.7573964496987173, dtype=xp.float64, device=device),
            xp.full((), 0.7529411764699034, dtype=xp.float64, device=device),
            xp.full((), 0.7485380116995657, dtype=xp.float64, device=device),
            xp.full((), 0.7441860465187347, dtype=xp.float64, device=device),
            xp.full((), 0.7398843930568546, dtype=xp.float64, device=device),
            xp.full((), 0.7356321839033626, dtype=xp.float64, device=device),
            xp.full((), 0.7314285714237485, dtype=xp.float64, device=device),
            xp.full((), 0.7272727272793418, dtype=xp.float64, device=device),
            xp.full((), 0.7231638418015791, dtype=xp.float64, device=device),
            xp.full((), 0.7191011235991027, dtype=xp.float64, device=device),
            xp.full((), 0.7150837988883723, dtype=xp.float64, device=device),
            xp.full((), 0.711111111115315, dtype=xp.float64, device=device),
            xp.full((), 0.7071823204460088, dtype=xp.float64, device=device),
            xp.full((), 0.7032967033010209, dtype=xp.float64, device=device),
            xp.full((), 0.6994535519188503, dtype=xp.float64, device=device),
            xp.full((), 0.6956521739193704, dtype=xp.float64, device=device),
            xp.full((), 0.6918918918963755, dtype=xp.float64, device=device),
            xp.full((), 0.6881720430101268, dtype=xp.float64, device=device),
            xp.full((), 0.6844919786090031, dtype=xp.float64, device=device),
            xp.full((), 0.6808510638365988, dtype=xp.float64, device=device),
            xp.full((), 0.6772486772533739, dtype=xp.float64, device=device),
            xp.full((), 0.6736842105310643, dtype=xp.float64, device=device),
            xp.full((), 0.6701570680597797, dtype=xp.float64, device=device),
            xp.full((), 0.6666666666715173, dtype=xp.float64, device=device),
            xp.full((), 0.6632124352327082, dtype=xp.float64, device=device),
            xp.full((), 0.6597938144259388, dtype=xp.float64, device=device),
            xp.full((), 0.6564102564152563, dtype=xp.float64, device=device),
            xp.full((), 0.6530612244969234, dtype=xp.float64, device=device),
            xp.full((), 0.6497461928956909, dtype=xp.float64, device=device),
            xp.full((), 0.6464646464592079, dtype=xp.float64, device=device),
            xp.full((), 0.6432160803960869, dtype=xp.float64, device=device),
            xp.full((), 0.6399999999994179, dtype=xp.float64, device=device),
            xp.full((), 0.6368159203993855, dtype=xp.float64, device=device),
            xp.full((), 0.6336633663304383, dtype=xp.float64, device=device),
            xp.full((), 0.6305418719275622, dtype=xp.float64, device=device),
            xp.full((), 0.6274509803915862, dtype=xp.float64, device=device),
            xp.full((), 0.6243902439018711, dtype=xp.float64, device=device),
            xp.full((), 0.6213592232961673, dtype=xp.float64, device=device),
            xp.full((), 0.6183574879250955, dtype=xp.float64, device=device),
            xp.full((), 0.6153846153902123, dtype=xp.float64, device=device),
            xp.full((), 0.6124401913839392, dtype=xp.float64, device=device),
            xp.full((), 0.6095238095294917, dtype=xp.float64, device=device),
            xp.full((), 0.6066350710898405, dtype=xp.float64, device=device),
            xp.full((), 0.6037735849095043, dtype=xp.float64, device=device),
            xp.full((), 0.6009389671380632, dtype=xp.float64, device=device),
            xp.full((), 0.5981308411282953, dtype=xp.float64, device=device),
            xp.full((), 0.5953488372033462, dtype=xp.float64, device=device),
            xp.full((), 0.5925925925985212, dtype=xp.float64, device=device),
            xp.full((), 0.589861751155695, dtype=xp.float64, device=device),
            xp.full((), 0.58715596330876, dtype=xp.float64, device=device),
            xp.full((), 0.5844748858507955, dtype=xp.float64, device=device),
            xp.full((), 0.5818181818176527, dtype=xp.float64, device=device),
            xp.full((), 0.5791855203569867, dtype=xp.float64, device=device),
            xp.full((), 0.5765765765827382, dtype=xp.float64, device=device),
            xp.full((), 0.5739910313859582, dtype=xp.float64, device=device),
            xp.full((), 0.571428571434808, dtype=xp.float64, device=device),
            xp.full((), 0.5688888888835208, dtype=xp.float64, device=device),
            xp.full((), 0.566371681416058, dtype=xp.float64, device=device),
            xp.full((), 0.5638766519841738, dtype=xp.float64, device=device),
            xp.full((), 0.5614035087783122, dtype=xp.float64, device=device),
            xp.full((), 0.5589519650675356, dtype=xp.float64, device=device),
            xp.full((), 0.5565217391267652, dtype=xp.float64, device=device),
            xp.full((), 0.5541125541058136, dtype=xp.float64, device=device),
            xp.full((), 0.551724137927522, dtype=xp.float64, device=device),
            xp.full((), 0.549356223171344, dtype=xp.float64, device=device),
            xp.full((), 0.5470085470151389, dtype=xp.float64, device=device),
            xp.full((), 0.5446808510605479, dtype=xp.float64, device=device),
            xp.full((), 0.5423728813620983, dtype=xp.float64, device=device),
            xp.full((), 0.540084388179821, dtype=xp.float64, device=device),
            xp.full((), 0.5378151260520099, dtype=xp.float64, device=device),
            xp.full((), 0.5355648535623914, dtype=xp.float64, device=device),
            xp.full((), 0.5333333333401242, dtype=xp.float64, device=device),
            xp.full((), 0.5311203319433844, dtype=xp.float64, device=device),
            xp.full((), 0.528925619830261, dtype=xp.float64, device=device),
            xp.full((), 0.5267489711986855, dtype=xp.float64, device=device),
            xp.full((), 0.5245901639282238, dtype=xp.float64, device=device),
            xp.full((), 0.5224489795946283, dtype=xp.float64, device=device),
            xp.full((), 0.5203252032515593, dtype=xp.float64, device=device),
            xp.full((), 0.5182186234887922, dtype=xp.float64, device=device),
            xp.full((), 0.5161290322575951, dtype=xp.float64, device=device),
            xp.full((), 0.5140562248998322, dtype=xp.float64, device=device),
            xp.full((), 0.5120000000024447, dtype=xp.float64, device=device),
            xp.full((), 0.5099601593683474, dtype=xp.float64, device=device),
            xp.full((), 0.5079365079436684, dtype=xp.float64, device=device),
            xp.full((), 0.5059288537595421, dtype=xp.float64, device=device),
            xp.full((), 0.5039370078739012, dtype=xp.float64, device=device),
            xp.full((), 0.501960784313269, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    lix: utils.ShapedArray[tuple[typing.Literal[129]], Device, utils.float64]
    lix = xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), 0.007782140442282323, dtype=xp.float64, device=device),
            xp.full((), 0.01550418653573788, dtype=xp.float64, device=device),
            xp.full((), 0.023167059283467056, dtype=xp.float64, device=device),
            xp.full((), 0.030771658667663182, dtype=xp.float64, device=device),
            xp.full((), 0.03831886430156817, dtype=xp.float64, device=device),
            xp.full((), 0.04580953603675117, dtype=xp.float64, device=device),
            xp.full((), 0.05324451451801648, dtype=xp.float64, device=device),
            xp.full((), 0.060624621817344335, dtype=xp.float64, device=device),
            xp.full((), 0.06795066191260048, dtype=xp.float64, device=device),
            xp.full((), 0.07522342123372218, dtype=xp.float64, device=device),
            xp.full((), 0.08244366921243883, dtype=xp.float64, device=device),
            xp.full((), 0.0896121586883229, dtype=xp.float64, device=device),
            xp.full((), 0.09672962646457652, dtype=xp.float64, device=device),
            xp.full((), 0.10379679367846033, dtype=xp.float64, device=device),
            xp.full((), 0.11081436634745238, dtype=xp.float64, device=device),
            xp.full((), 0.11778303565456447, dtype=xp.float64, device=device),
            xp.full((), 0.12470347850072987, dtype=xp.float64, device=device),
            xp.full((), 0.1315763577866729, dtype=xp.float64, device=device),
            xp.full((), 0.1384023228593465, dtype=xp.float64, device=device),
            xp.full((), 0.14518200984222415, dtype=xp.float64, device=device),
            xp.full((), 0.15191604202754727, dtype=xp.float64, device=device),
            xp.full((), 0.15860503017754807, dtype=xp.float64, device=device),
            xp.full((), 0.16524957289962727, dtype=xp.float64, device=device),
            xp.full((), 0.17185025692393074, dtype=xp.float64, device=device),
            xp.full((), 0.17840765746792978, dtype=xp.float64, device=device),
            xp.full((), 0.1849223384974226, dtype=xp.float64, device=device),
            xp.full((), 0.19139485300053896, dtype=xp.float64, device=device),
            xp.full((), 0.19782574332673664, dtype=xp.float64, device=device),
            xp.full((), 0.20421554143130569, dtype=xp.float64, device=device),
            xp.full((), 0.21056476910916863, dtype=xp.float64, device=device),
            xp.full((), 0.2168739383062987, dtype=xp.float64, device=device),
            xp.full((), 0.22314355131057179, dtype=xp.float64, device=device),
            xp.full((), 0.22937410107143966, dtype=xp.float64, device=device),
            xp.full((), 0.23556607132117974, dtype=xp.float64, device=device),
            xp.full((), 0.2417199368953306, dtype=xp.float64, device=device),
            xp.full((), 0.24783616390549076, dtype=xp.float64, device=device),
            xp.full((), 0.25391520998187295, dtype=xp.float64, device=device),
            xp.full((), 0.2599575244364713, dtype=xp.float64, device=device),
            xp.full((), 0.2659635484941821, dtype=xp.float64, device=device),
            xp.full((), 0.2719337154790943, dtype=xp.float64, device=device),
            xp.full((), 0.2778684510106186, dtype=xp.float64, device=device),
            xp.full((), 0.2837681731315541, dtype=xp.float64, device=device),
            xp.full((), 0.2896332925781541, dtype=xp.float64, device=device),
            xp.full((), 0.2954642128842862, dtype=xp.float64, device=device),
            xp.full((), 0.30126133058725674, dtype=xp.float64, device=device),
            xp.full((), 0.30702503530127834, dtype=xp.float64, device=device),
            xp.full((), 0.31275571001049074, dtype=xp.float64, device=device),
            xp.full((), 0.31845373110943964, dtype=xp.float64, device=device),
            xp.full((), 0.32411946866296587, dtype=xp.float64, device=device),
            xp.full((), 0.32975328636746576, dtype=xp.float64, device=device),
            xp.full((), 0.33535554191317973, dtype=xp.float64, device=device),
            xp.full((), 0.3409265869646815, dtype=xp.float64, device=device),
            xp.full((), 0.34646676734052423, dtype=xp.float64, device=device),
            xp.full((), 0.3519764231510391, dtype=xp.float64, device=device),
            xp.full((), 0.35745588891282254, dtype=xp.float64, device=device),
            xp.full((), 0.3629054936802735, dtype=xp.float64, device=device),
            xp.full((), 0.3683255611522275, dtype=xp.float64, device=device),
            xp.full((), 0.37371640979449355, dtype=xp.float64, device=device),
            xp.full((), 0.37907835293587894, dtype=xp.float64, device=device),
            xp.full((), 0.3844116989003276, dtype=xp.float64, device=device),
            xp.full((), 0.3897167511330903, dtype=xp.float64, device=device),
            xp.full((), 0.3949938082338204, dtype=xp.float64, device=device),
            xp.full((), 0.4002431641315602, dtype=xp.float64, device=device),
            xp.full((), 0.4054651081008884, dtype=xp.float64, device=device),
            xp.full((), 0.4106599249859505, dtype=xp.float64, device=device),
            xp.full((), 0.41582789515439755, dtype=xp.float64, device=device),
            xp.full((), 0.4209692946365126, dtype=xp.float64, device=device),
            xp.full((), 0.42608439529998615, dtype=xp.float64, device=device),
            xp.full((), 0.43117346481484703, dtype=xp.float64, device=device),
            xp.full((), 0.4362367667833309, dtype=xp.float64, device=device),
            xp.full((), 0.44127456081408384, dtype=xp.float64, device=device),
            xp.full((), 0.446287102629329, dtype=xp.float64, device=device),
            xp.full((), 0.4512746441372985, dtype=xp.float64, device=device),
            xp.full((), 0.45623743349136464, dtype=xp.float64, device=device),
            xp.full((), 0.461175715112052, dtype=xp.float64, device=device),
            xp.full((), 0.46608972992550873, dtype=xp.float64, device=device),
            xp.full((), 0.4709797152197005, dtype=xp.float64, device=device),
            xp.full((), 0.4758459048776946, dtype=xp.float64, device=device),
            xp.full((), 0.48068852934188655, dtype=xp.float64, device=device),
            xp.full((), 0.4855078157726059, dtype=xp.float64, device=device),
            xp.full((), 0.49030398805110553, dtype=xp.float64, device=device),
            xp.full((), 0.4950772667885292, dtype=xp.float64, device=device),
            xp.full((), 0.49982786955679037, dtype=xp.float64, device=device),
            xp.full((), 0.5045560107460288, dtype=xp.float64, device=device),
            xp.full((), 0.5092619017866247, dtype=xp.float64, device=device),
            xp.full((), 0.5139457510908656, dtype=xp.float64, device=device),
            xp.full((), 0.5186077642180501, dtype=xp.float64, device=device),
            xp.full((), 0.5232481437545434, dtype=xp.float64, device=device),
            xp.full((), 0.5278670896147033, dtype=xp.float64, device=device),
            xp.full((), 0.53246479885924, dtype=xp.float64, device=device),
            xp.full((), 0.5370414658865381, dtype=xp.float64, device=device),
            xp.full((), 0.5415972824336539, dtype=xp.float64, device=device),
            xp.full((), 0.5461324376067759, dtype=xp.float64, device=device),
            xp.full((), 0.5506471179419757, dtype=xp.float64, device=device),
            xp.full((), 0.5551415075477776, dtype=xp.float64, device=device),
            xp.full((), 0.5596157879245087, dtype=xp.float64, device=device),
            xp.full((), 0.564070138294239, dtype=xp.float64, device=device),
            xp.full((), 0.5685047353524414, dtype=xp.float64, device=device),
            xp.full((), 0.5729197535586023, dtype=xp.float64, device=device),
            xp.full((), 0.5773153650234549, dtype=xp.float64, device=device),
            xp.full((), 0.5816917396309845, dtype=xp.float64, device=device),
            xp.full((), 0.5860490450101721, dtype=xp.float64, device=device),
            xp.full((), 0.5903874466143408, dtype=xp.float64, device=device),
            xp.full((), 0.5947071077530592, dtype=xp.float64, device=device),
            xp.full((), 0.5990081896544962, dtype=xp.float64, device=device),
            xp.full((), 0.6032908514260334, dtype=xp.float64, device=device),
            xp.full((), 0.6075552502305672, dtype=xp.float64, device=device),
            xp.full((), 0.6118015410946243, dtype=xp.float64, device=device),
            xp.full((), 0.6160298772263143, dtype=xp.float64, device=device),
            xp.full((), 0.6202404097489017, dtype=xp.float64, device=device),
            xp.full((), 0.6244332880008658, dtype=xp.float64, device=device),
            xp.full((), 0.6286086594096412, dtype=xp.float64, device=device),
            xp.full((), 0.6327666695838844, dtype=xp.float64, device=device),
            xp.full((), 0.636907462245482, dtype=xp.float64, device=device),
            xp.full((), 0.6410311794109268, dtype=xp.float64, device=device),
            xp.full((), 0.6451379613854081, dtype=xp.float64, device=device),
            xp.full((), 0.6492279466197666, dtype=xp.float64, device=device),
            xp.full((), 0.6533012720136552, dtype=xp.float64, device=device),
            xp.full((), 0.6573580726948313, dtype=xp.float64, device=device),
            xp.full((), 0.6613984822462745, dtype=xp.float64, device=device),
            xp.full((), 0.6654226325446357, dtype=xp.float64, device=device),
            xp.full((), 0.6694306539378544, dtype=xp.float64, device=device),
            xp.full((), 0.673422675200798, dtype=xp.float64, device=device),
            xp.full((), 0.677398823577709, dtype=xp.float64, device=device),
            xp.full((), 0.6813592247988082, dtype=xp.float64, device=device),
            xp.full((), 0.6853040030991467, dtype=xp.float64, device=device),
            xp.full((), 0.6892332812397185, dtype=xp.float64, device=device),
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
        ],
        axis=0,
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
                    <= (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                t=t,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: cond_0, cond_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1):
                    if True:  # scope
                        tmp: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                            (), dtype=xp.float32, device=device
                        )
                        tmp = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda x: as_special(xp, device, x),
                            tmp,
                            ...,
                            x=x,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda tmp: tmp, out, ..., tmp=tmp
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
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda t: utils._cast_bool(
                                xp,
                                (utils._view_float32_as_uint32(xp, t))
                                <= (
                                    xp.full(
                                        (), 1067047715, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_0,
                            ...,
                            t=t,
                        )
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0: cond_0_0,
                                cond_0_1_2,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2):
                                zf: utils.ShapedArray[Shape, Device, utils.float32] = (
                                    xp.zeros((), dtype=xp.float32, device=device)
                                )
                                zf = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda x: (
                                        (x)
                                        - (
                                            xp.full(
                                                (), 1, dtype=xp.float32, device=device
                                            )
                                        )
                                    ),
                                    zf,
                                    ...,
                                    x=x,
                                )
                                z: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                z = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda zf: xp.astype(zf, xp.float64),
                                    z,
                                    ...,
                                    zf=zf,
                                )
                                a: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                a = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda z: xp.sqrt(
                                        (
                                            xp.full(
                                                (), 2, dtype=xp.float64, device=device
                                            )
                                        )
                                        * (z)
                                    ),
                                    a,
                                    ...,
                                    z=z,
                                )
                                c: utils.ShapedArray[
                                    tuple[typing.Literal[8]], Device, utils.float64
                                ]
                                c = xp.stack(
                                    [
                                        xp.full(
                                            (),
                                            -0.08333333333328993,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.018749999994215116,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.0055803568456194285,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.0018988638601201038,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.0006990184157670764,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.00027017646829586764,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.00010420707647055027,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.00003116411306139845,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                    ],
                                    axis=0,
                                )
                                z2: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                z2 = utils._apply_where_with_out(
                                    xp, cond_0_1_2, lambda z: (z) * (z), z2, ..., z=z
                                )
                                z4: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                z4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda z2: (z2) * (z2),
                                    z4,
                                    ...,
                                    z2=z2,
                                )
                                f: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                f = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda c, z, z2, z4: (
                                        (
                                            (
                                                (utils._index_flat(xp, c, 0))
                                                + ((z) * (utils._index_flat(xp, c, 1)))
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    (utils._index_flat(xp, c, 2))
                                                    + (
                                                        (z)
                                                        * (utils._index_flat(xp, c, 3))
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (z4)
                                            * (
                                                (
                                                    (utils._index_flat(xp, c, 4))
                                                    + (
                                                        (z)
                                                        * (utils._index_flat(xp, c, 5))
                                                    )
                                                )
                                                + (
                                                    (z2)
                                                    * (
                                                        (utils._index_flat(xp, c, 6))
                                                        + (
                                                            (z)
                                                            * (
                                                                utils._index_flat(
                                                                    xp, c, 7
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
                                    c=c,
                                    z=z,
                                    z2=z2,
                                    z4=z4,
                                )
                                r: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                r = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda a, z, f: (a) + (((a) * (z)) * (f)),
                                    r,
                                    ...,
                                    a=a,
                                    z=z,
                                    f=f,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda r: xp.astype(r, xp.float32),
                                        out,
                                        ...,
                                        r=r,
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
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0: ~(cond_0_0),
                                cond_0_1_2_0,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    cond_0_1_0_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda t: utils._cast_bool(
                                            xp,
                                            (utils._view_float32_as_uint32(xp, t))
                                            < (
                                                xp.full(
                                                    (),
                                                    2139095040,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0,
                                        ...,
                                        t=t,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0_0: cond_0_1_0_0,
                                            cond_0_1_2_3,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3):
                                            xd: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            xd = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda x: xp.astype(x, xp.float64),
                                                xd,
                                                ...,
                                                x=x,
                                            )
                                            x2: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            x2 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda xd: (xd) * (xd),
                                                x2,
                                                ...,
                                                xd=xd,
                                            )
                                            tp: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            tp = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda xd, x2: (
                                                    (xd)
                                                    + (
                                                        xp.sqrt(
                                                            (x2)
                                                            - (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                    )
                                                ),
                                                tp,
                                                ...,
                                                xd=xd,
                                                x2=x2,
                                            )
                                            m: utils.ShapedArray[
                                                Shape, Device, utils.uint64
                                            ] = xp.zeros(
                                                (), dtype=xp.uint64, device=device
                                            )
                                            m = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda tp: (
                                                    (
                                                        utils._view_float64_as_uint64(
                                                            xp, tp
                                                        )
                                                    )
                                                    & (
                                                        xp.full(
                                                            (),
                                                            4503599627370495,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                                m,
                                                ...,
                                                tp=tp,
                                            )
                                            j: utils.ShapedArray[
                                                Shape, Device, utils.int32
                                            ] = xp.zeros(
                                                (), dtype=xp.int32, device=device
                                            )
                                            j = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda m: xp.astype(
                                                    (
                                                        (m)
                                                        + (
                                                            xp.full(
                                                                (),
                                                                17592186044416,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            45,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.int32,
                                                ),
                                                j,
                                                ...,
                                                m=m,
                                            )
                                            e: utils.ShapedArray[
                                                Shape, Device, utils.int32
                                            ] = xp.zeros(
                                                (), dtype=xp.int32, device=device
                                            )
                                            e = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda tp: xp.astype(
                                                    (
                                                        (
                                                            utils._view_float64_as_uint64(
                                                                xp, tp
                                                            )
                                                        )
                                                        >> (
                                                            xp.full(
                                                                (),
                                                                52,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    - (
                                                        xp.full(
                                                            (),
                                                            1023,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.int32,
                                                ),
                                                e,
                                                ...,
                                                tp=tp,
                                            )
                                            w: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            w = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda m: utils._view_uint64_as_float64(
                                                    xp,
                                                    (m)
                                                    | (
                                                        xp.full(
                                                            (),
                                                            4607182418800017408,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                w,
                                                ...,
                                                m=m,
                                            )
                                            z_0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            z_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda w, ix, j: (
                                                    (
                                                        (w)
                                                        * (
                                                            utils._index_flat(
                                                                xp,
                                                                ix,
                                                                xp.astype(j, xp.uint64),
                                                            )
                                                        )
                                                    )
                                                    - (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                                z_0,
                                                ...,
                                                w=w,
                                                ix=ix,
                                                j=j,
                                            )
                                            c_0: utils.ShapedArray[
                                                tuple[typing.Literal[3]],
                                                Device,
                                                utils.float64,
                                            ]
                                            c_0 = xp.stack(
                                                [
                                                    xp.full(
                                                        (),
                                                        1.0000000000932958,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        -0.5000037855050093,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.33332252602066714,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                ],
                                                axis=0,
                                            )
                                            z2_0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            z2_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda z_0: (z_0) * (z_0),
                                                z2_0,
                                                ...,
                                                z_0=z_0,
                                            )
                                            r_0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            r_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda lix, e, j, z_0, c_0, z2_0: (
                                                    (
                                                        (
                                                            (
                                                                (
                                                                    utils._index_flat(
                                                                        xp, lix, 128
                                                                    )
                                                                )
                                                                * (
                                                                    xp.astype(
                                                                        e, xp.float64
                                                                    )
                                                                )
                                                            )
                                                            + (
                                                                utils._index_flat(
                                                                    xp,
                                                                    lix,
                                                                    xp.astype(
                                                                        j, xp.uint64
                                                                    ),
                                                                )
                                                            )
                                                        )
                                                        + (
                                                            (z_0)
                                                            * (
                                                                utils._index_flat(
                                                                    xp, c_0, 0
                                                                )
                                                            )
                                                        )
                                                    )
                                                    + (
                                                        (z2_0)
                                                        * (
                                                            (
                                                                utils._index_flat(
                                                                    xp, c_0, 1
                                                                )
                                                            )
                                                            + (
                                                                (z_0)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, c_0, 2
                                                                    )
                                                                )
                                                            )
                                                        )
                                                    )
                                                ),
                                                r_0,
                                                ...,
                                                lix=lix,
                                                e=e,
                                                j=j,
                                                z_0=z_0,
                                                c_0=c_0,
                                                z2_0=z2_0,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3,
                                                    lambda r_0: utils._cast_bool(
                                                        xp,
                                                        (
                                                            (
                                                                (
                                                                    utils._view_float64_as_uint64(
                                                                        xp, r_0
                                                                    )
                                                                )
                                                                + (
                                                                    xp.full(
                                                                        (),
                                                                        259000,
                                                                        dtype=xp.uint64,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            & (
                                                                xp.full(
                                                                    (),
                                                                    268435455,
                                                                    dtype=xp.uint64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                        < (
                                                            xp.full(
                                                                (),
                                                                260000,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_3_4,
                                                    ...,
                                                    r_0=r_0,
                                                )
                                                if xp.any(cond_0_1_2_3_4):
                                                    cp: utils.ShapedArray[
                                                        tuple[typing.Literal[6]],
                                                        Device,
                                                        utils.float64,
                                                    ]
                                                    cp = xp.stack(
                                                        [
                                                            xp.full(
                                                                (),
                                                                1,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            xp.full(
                                                                (),
                                                                -0.5,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            xp.full(
                                                                (),
                                                                0.33333333331462334,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            xp.full(
                                                                (),
                                                                -0.24999999997581948,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            xp.full(
                                                                (),
                                                                0.20000326978745125,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            xp.full(
                                                                (),
                                                                -0.16666993701509006,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                        ],
                                                        axis=0,
                                                    )
                                                    z2_0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda z_0: (z_0) * (z_0),
                                                        z2_0,
                                                        ...,
                                                        z_0=z_0,
                                                    )
                                                    c0: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    c0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda cp, z_0: (
                                                            (
                                                                utils._index_flat(
                                                                    xp, cp, 0
                                                                )
                                                            )
                                                            + (
                                                                (z_0)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, cp, 1
                                                                    )
                                                                )
                                                            )
                                                        ),
                                                        c0,
                                                        ...,
                                                        cp=cp,
                                                        z_0=z_0,
                                                    )
                                                    c2: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    c2 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda cp, z_0: (
                                                            (
                                                                utils._index_flat(
                                                                    xp, cp, 2
                                                                )
                                                            )
                                                            + (
                                                                (z_0)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, cp, 3
                                                                    )
                                                                )
                                                            )
                                                        ),
                                                        c2,
                                                        ...,
                                                        cp=cp,
                                                        z_0=z_0,
                                                    )
                                                    c4: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    c4 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda cp, z_0: (
                                                            (
                                                                utils._index_flat(
                                                                    xp, cp, 4
                                                                )
                                                            )
                                                            + (
                                                                (z_0)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, cp, 5
                                                                    )
                                                                )
                                                            )
                                                        ),
                                                        c4,
                                                        ...,
                                                        cp=cp,
                                                        z_0=z_0,
                                                    )
                                                    c0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda c0, z2_0, c2, c4: (
                                                            (c0)
                                                            + (
                                                                (z2_0)
                                                                * (
                                                                    (c2)
                                                                    + ((z2_0) * (c4))
                                                                )
                                                            )
                                                        ),
                                                        c0,
                                                        ...,
                                                        c0=c0,
                                                        z2_0=z2_0,
                                                        c2=c2,
                                                        c4=c4,
                                                    )
                                                    ln2l: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    ln2l = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda: xp.full(
                                                            (),
                                                            0.0000014286068203094173,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        ),
                                                        ln2l,
                                                        ...,
                                                    )
                                                    ln2h: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    ln2h = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda: xp.full(
                                                            (),
                                                            0.693145751953125,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        ),
                                                        ln2h,
                                                        ...,
                                                    )
                                                    Lh: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    Lh = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda ln2h, e: (
                                                            (ln2h)
                                                            * (xp.astype(e, xp.float64))
                                                        ),
                                                        Lh,
                                                        ...,
                                                        ln2h=ln2h,
                                                        e=e,
                                                    )
                                                    Ll: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    Ll = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda ln2l, e: (
                                                            (ln2l)
                                                            * (xp.astype(e, xp.float64))
                                                        ),
                                                        Ll,
                                                        ...,
                                                        ln2l=ln2l,
                                                        e=e,
                                                    )
                                                    r_0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda z_0, c0, Ll, lix, j, Lh: (
                                                            (
                                                                ((z_0) * (c0))
                                                                + (
                                                                    (Ll)
                                                                    + (
                                                                        utils._index_flat(
                                                                            xp,
                                                                            lix,
                                                                            xp.astype(
                                                                                j,
                                                                                xp.uint64,
                                                                            ),
                                                                        )
                                                                    )
                                                                )
                                                            )
                                                            + (Lh)
                                                        ),
                                                        r_0,
                                                        ...,
                                                        z_0=z_0,
                                                        c0=c0,
                                                        Ll=Ll,
                                                        lix=lix,
                                                        j=j,
                                                        Lh=Lh,
                                                    )
                                                    if True:  # scope
                                                        cond_0_1_2_3_4_5: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda r_0: (
                                                                utils._cast_bool(
                                                                    xp,
                                                                    (
                                                                        (
                                                                            utils._view_float64_as_uint64(
                                                                                xp, r_0
                                                                            )
                                                                        )
                                                                        & (
                                                                            xp.full(
                                                                                (),
                                                                                268435455,
                                                                                dtype=xp.uint64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                    )
                                                                    == (
                                                                        xp.full(
                                                                            (),
                                                                            0,
                                                                            dtype=xp.uint64,
                                                                            device=device,
                                                                        )
                                                                    ),
                                                                )
                                                            ),
                                                            cond_0_1_2_3_4_5,
                                                            ...,
                                                            r_0=r_0,
                                                        )
                                                        if xp.any(cond_0_1_2_3_4_5):
                                                            h: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.float64,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                            h = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_5,
                                                                lambda z_0, c0, Ll, lix, j, Lh, r_0: (
                                                                    (
                                                                        ((z_0) * (c0))
                                                                        + (
                                                                            (Ll)
                                                                            + (
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    lix,
                                                                                    xp.astype(
                                                                                        j,
                                                                                        xp.uint64,
                                                                                    ),
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                    + ((Lh) - (r_0))
                                                                ),
                                                                h,
                                                                ...,
                                                                z_0=z_0,
                                                                c0=c0,
                                                                Ll=Ll,
                                                                lix=lix,
                                                                j=j,
                                                                Lh=Lh,
                                                                r_0=r_0,
                                                            )
                                                            r_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_5,
                                                                lambda r_0, h: (
                                                                    (r_0)
                                                                    + (
                                                                        (
                                                                            xp.full(
                                                                                (),
                                                                                64,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                        * (h)
                                                                    )
                                                                ),
                                                                r_0,
                                                                ...,
                                                                r_0=r_0,
                                                                h=h,
                                                            )

                                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda cond_0_1_2_3_4, r_return: (
                                                                (cond_0_1_2_3_4)
                                                                & (~(r_return))
                                                            ),
                                                            cond_0_1_2_3_4,
                                                            ...,
                                                            cond_0_1_2_3_4=cond_0_1_2_3_4,
                                                            r_return=r_return,
                                                        )

                                                cond_0_1_2_3 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda cond_0_1_2_3, r_return: (
                                                            (cond_0_1_2_3)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3,
                                                        ...,
                                                        cond_0_1_2_3=cond_0_1_2_3,
                                                        r_return=r_return,
                                                    )
                                                )

                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3,
                                                    lambda r_0: xp.astype(
                                                        r_0, xp.float32
                                                    ),
                                                    out,
                                                    ...,
                                                    r_0=r_0,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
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
                                                    )
                                                    if xp.all(r_return):
                                                        return out

                                                    cond_0_1_2_3 = (
                                                        utils._apply_where_with_out(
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
                                                    )

                                        cond_0_1_2_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_2_0, r_return: (
                                                (cond_0_1_2_0) & (~(r_return))
                                            ),
                                            cond_0_1_2_0,
                                            ...,
                                            cond_0_1_2_0=cond_0_1_2_0,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0):
                                            if True:  # scope
                                                tmp_0: utils.ShapedArray[
                                                    Shape, Device, utils.float32
                                                ] = xp.zeros(
                                                    (), dtype=xp.float32, device=device
                                                )
                                                tmp_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda x: as_special(xp, device, x),
                                                    tmp_0,
                                                    ...,
                                                    x=x,
                                                )
                                                if True:  # scope
                                                    out = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda tmp_0: tmp_0,
                                                        out,
                                                        ...,
                                                        tmp_0=tmp_0,
                                                    )
                                                    if True:  # scope
                                                        r_return = (
                                                            utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_0,
                                                                lambda: xp.full(
                                                                    (),
                                                                    True,
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                ),
                                                                r_return,
                                                                ...,
                                                            )
                                                        )
                                                        if xp.all(r_return):
                                                            return out

                                                        cond_0_1_2_3_0 = (
                                                            utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_0,
                                                                lambda: xp.full(
                                                                    (),
                                                                    False,
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                ),
                                                                cond_0_1_2_3_0,
                                                                ...,
                                                            )
                                                        )

                                        cond_0_1_2_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_2_0, r_return: (
                                                (cond_0_1_2_0) & (~(r_return))
                                            ),
                                            cond_0_1_2_0,
                                            ...,
                                            cond_0_1_2_0=cond_0_1_2_0,
                                            r_return=r_return,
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
