# Correctly-rounded power function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/33b3f73d7eeec90c59b1698ecbc96ad364cb0f7a/src/binary16/pow/powf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["pow"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[192]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 2.220446049250313e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.1862853408003084e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.153159805333637e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.1210230918211945e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.0898315757650005e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.0595441616234788e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.0301221021717148e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.0015288331270428e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9737298215558337e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9466924267400004e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9203857723245952e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.8947806286936006e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.8698493046318425e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.8455655474288318e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.8219044506669235e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.7988423690129118e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.7763568394002506e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.75442650804963e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.7330310628295127e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.7121511705062656e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.691768418476429e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.6718652606120004e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.652424966883954e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.6334315764600004e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.6148698540002277e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5967252488991015e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5789838572446671e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5616323862859346e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.544658121217609e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5280488941077425e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5117930548087238e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.495879443705474e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.4802973661668753e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.4650365685775261e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.450087215836939e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.4354398702224247e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.4210854715202004e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.407015318336832e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3932210505100003e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3796946325438837e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3664283380001927e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3534147347811433e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.340646671245472e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.328117263102991e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3158198810372225e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3037481390093582e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.291895883200182e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.28025718154973e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.2688263138573217e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.257597762407257e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.246566203087895e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.2357264969740873e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.2250736823450003e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.2146029671112825e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.2043097216272884e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1941894718657145e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1842378929335003e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1744508029092565e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1648241569837709e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.155354041886342e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1460366705808067e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1368683772161603e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1278456123176193e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1189649382048822e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.015504186535965254, dtype=xp.float64, device=device),
                xp.full(shape, 0.030771658666753687, dtype=xp.float64, device=device),
                xp.full(shape, 0.0458095360312942, dtype=xp.float64, device=device),
                xp.full(shape, 0.06062462181643484, dtype=xp.float64, device=device),
                xp.full(shape, 0.07522342123758753, dtype=xp.float64, device=device),
                xp.full(shape, 0.08961215868968714, dtype=xp.float64, device=device),
                xp.full(shape, 0.10379679368164356, dtype=xp.float64, device=device),
                xp.full(shape, 0.11778303565638346, dtype=xp.float64, device=device),
                xp.full(shape, 0.13157635778871926, dtype=xp.float64, device=device),
                xp.full(shape, 0.1451820098444979, dtype=xp.float64, device=device),
                xp.full(shape, 0.15860503017663857, dtype=xp.float64, device=device),
                xp.full(shape, 0.17185025692665923, dtype=xp.float64, device=device),
                xp.full(shape, 0.184922338494012, dtype=xp.float64, device=device),
                xp.full(shape, 0.19782574332991987, dtype=xp.float64, device=device),
                xp.full(shape, 0.21056476910734964, dtype=xp.float64, device=device),
                xp.full(shape, 0.22314355131420976, dtype=xp.float64, device=device),
                xp.full(shape, 0.2355660713127669, dtype=xp.float64, device=device),
                xp.full(shape, 0.24783616390458127, dtype=xp.float64, device=device),
                xp.full(shape, 0.25995752443692605, dtype=xp.float64, device=device),
                xp.full(shape, 0.27193371548364176, dtype=xp.float64, device=device),
                xp.full(shape, 0.2837681731306446, dtype=xp.float64, device=device),
                xp.full(shape, 0.2954642128938359, dtype=xp.float64, device=device),
                xp.full(shape, 0.3070250352949119, dtype=xp.float64, device=device),
                xp.full(shape, 0.3184537311185346, dtype=xp.float64, device=device),
                xp.full(shape, 0.329753286372468, dtype=xp.float64, device=device),
                xp.full(shape, 0.3409265869705932, dtype=xp.float64, device=device),
                xp.full(shape, 0.3519764231571782, dtype=xp.float64, device=device),
                xp.full(shape, 0.3629054936893685, dtype=xp.float64, device=device),
                xp.full(shape, 0.37371640979358406, dtype=xp.float64, device=device),
                xp.full(shape, 0.38441169891033206, dtype=xp.float64, device=device),
                xp.full(shape, 0.394993808240869, dtype=xp.float64, device=device),
                xp.full(shape, 0.4054651081081644, dtype=xp.float64, device=device),
                xp.full(shape, 0.415827895143711, dtype=xp.float64, device=device),
                xp.full(shape, 0.4260843953109001, dtype=xp.float64, device=device),
                xp.full(shape, 0.43623676677491807, dtype=xp.float64, device=device),
                xp.full(shape, 0.44628710262841953, dtype=xp.float64, device=device),
                xp.full(shape, 0.4562374334815876, dtype=xp.float64, device=device),
                xp.full(shape, 0.46608972992459924, dtype=xp.float64, device=device),
                xp.full(shape, 0.4758459048699639, dtype=xp.float64, device=device),
                xp.full(shape, 0.4855078157817008, dtype=xp.float64, device=device),
                xp.full(shape, 0.4950772667978515, dtype=xp.float64, device=device),
                xp.full(shape, 0.5045560107523953, dtype=xp.float64, device=device),
                xp.full(shape, 0.5139457511022343, dtype=xp.float64, device=device),
                xp.full(shape, 0.5232481437645479, dtype=xp.float64, device=device),
                xp.full(shape, 0.5324647988694718, dtype=xp.float64, device=device),
                xp.full(shape, 0.5415972824327444, dtype=xp.float64, device=device),
                xp.full(shape, 0.5506471179526623, dtype=xp.float64, device=device),
                xp.full(shape, 0.5596157879354227, dtype=xp.float64, device=device),
                xp.full(shape, 0.5685047353526688, dtype=xp.float64, device=device),
                xp.full(shape, 0.5773153650348236, dtype=xp.float64, device=device),
                xp.full(shape, 0.5860490450035782, dtype=xp.float64, device=device),
                xp.full(shape, 0.5947071077466928, dtype=xp.float64, device=device),
                xp.full(shape, 0.6032908514380843, dtype=xp.float64, device=device),
                xp.full(shape, 0.6118015411059929, dtype=xp.float64, device=device),
                xp.full(shape, 0.6202404097518576, dtype=xp.float64, device=device),
                xp.full(shape, 0.6286086594223741, dtype=xp.float64, device=device),
                xp.full(shape, 0.6369074622370692, dtype=xp.float64, device=device),
                xp.full(shape, 0.6451379613735847, dtype=xp.float64, device=device),
                xp.full(shape, 0.6533012720127457, dtype=xp.float64, device=device),
                xp.full(shape, 0.661398482245365, dtype=xp.float64, device=device),
                xp.full(shape, 0.6694306539426292, dtype=xp.float64, device=device),
                xp.full(shape, 0.6773988235918061, dtype=xp.float64, device=device),
                xp.full(shape, 0.6853040030989194, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745907, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, 1.414213562373095, dtype=xp.float64, device=device),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(shape, 1.5255981507445382, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(shape, 1.5931421513422668, dtype=xp.float64, device=device),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(shape, 1.6636765803267366, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003986, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(shape, 1.9152065613971472, dtype=xp.float64, device=device),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754004, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def isint[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    v: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    v = _utils._copy_array(xp, v)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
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
            lambda shape, v: _utils._cast_bool(
                xp,
                (xp.astype(v, xp.float32))
                == (xp.full(shape, 0.0, dtype=xp.float32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            v=v,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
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
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                _utils._cast_bool(
                    xp,
                    (
                        (
                            (xp.astype(_utils._view_float16_as_uint16(xp, v), xp.int32))
                            & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                        )
                        >> (xp.full(shape, 10, dtype=xp.int32, device=device))
                    )
                    >= (
                        (xp.full(shape, 25, dtype=xp.int32, device=device))
                        - (
                            xp.astype(
                                _utils.count_trailing_zeros_uint32(
                                    xp,
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape,
                                                1024,
                                                dtype=xp.int32,
                                                device=device,
                                            )
                                        )
                                        | (
                                            xp.astype(
                                                _utils._view_float16_as_uint16(xp, v),
                                                xp.int32,
                                            )
                                        ),
                                        xp.uint32,
                                    ),
                                ),
                                xp.int32,
                            )
                        )
                    ),
                ),
                xp.int32,
            ),
            out,
            ...,
            shape=shape,
            v=v,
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


def isodd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    v: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    v = _utils._copy_array(xp, v)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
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
            lambda shape, v: _utils._cast_bool(
                xp,
                (xp.astype(v, xp.float32))
                == (xp.full(shape, 0.0, dtype=xp.float32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            v=v,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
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
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                _utils._cast_bool(
                    xp,
                    (
                        (
                            (xp.astype(_utils._view_float16_as_uint16(xp, v), xp.int32))
                            & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                        )
                        >> (xp.full(shape, 10, dtype=xp.int32, device=device))
                    )
                    == (
                        (xp.full(shape, 25, dtype=xp.int32, device=device))
                        - (
                            xp.astype(
                                _utils.count_trailing_zeros_uint32(
                                    xp,
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape,
                                                1024,
                                                dtype=xp.int32,
                                                device=device,
                                            )
                                        )
                                        | (
                                            xp.astype(
                                                _utils._view_float16_as_uint16(xp, v),
                                                xp.int32,
                                            )
                                        ),
                                        xp.uint32,
                                    ),
                                ),
                                xp.int32,
                            )
                        )
                    ),
                ),
                xp.int32,
            ),
            out,
            ...,
            shape=shape,
            v=v,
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


def is_exact[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
    y: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.uint64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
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
            lambda shape, x: _utils._cast_bool(
                xp,
                (
                    (xp.astype(_utils._view_float16_as_uint16(xp, x), xp.int32))
                    & (xp.full(shape, 1023, dtype=xp.int32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.int32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            x=x,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            E: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            E = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, x), xp.int32))
                        >> (xp.full(shape, 10, dtype=xp.int32, device=device))
                    )
                    - (xp.full(shape, 15, dtype=xp.int32, device=device))
                ),
                E,
                ...,
                shape=shape,
                x=x,
            )
            yE: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            yE = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, E, y: xp.astype(
                    (xp.astype(E, xp.float32)) * (xp.astype(y, xp.float32)), xp.int32
                ),
                yE,
                ...,
                shape=shape,
                E=E,
                y=y,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, y, E, yE: (
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (
                                    (
                                        (
                                            (
                                                (
                                                    xp.astype(
                                                        _utils._view_float16_as_uint16(
                                                            xp, y
                                                        ),
                                                        xp.int32,
                                                    )
                                                )
                                                >> (
                                                    xp.full(
                                                        shape,
                                                        10,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            & (
                                                xp.full(
                                                    shape,
                                                    31,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        + (
                                            xp.astype(
                                                _utils.count_trailing_zeros_uint32(
                                                    xp,
                                                    xp.astype(
                                                        (
                                                            xp.astype(
                                                                _utils._view_float16_as_uint16(
                                                                    xp, y
                                                                ),
                                                                xp.int32,
                                                            )
                                                        )
                                                        | (
                                                            xp.full(
                                                                shape,
                                                                1024,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            )
                                                        ),
                                                        xp.uint32,
                                                    ),
                                                ),
                                                xp.int32,
                                            )
                                        )
                                    )
                                    + (
                                        xp.astype(
                                            _utils.count_trailing_zeros_uint32(
                                                xp, xp.astype(E, xp.uint32)
                                            ),
                                            xp.int32,
                                        )
                                    )
                                )
                                >= (xp.full(shape, 25, dtype=xp.int32, device=device)),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (xp.full(shape, -25, dtype=xp.int32, device=device))
                                <= (yE),
                            )
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (yE) <= (xp.full(shape, 15, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1,
                ...,
                shape=shape,
                y=y,
                E=E,
                yE=yE,
            )
            if xp.any(cond_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, yE: (
                        (
                            (xp.full(shape, 1023, dtype=xp.uint64, device=device))
                            + (xp.astype(yE, xp.uint64))
                        )
                        << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                    ),
                    out,
                    ...,
                    shape=shape,
                    yE=yE,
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

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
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
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x: _utils._cast_bool(
                    xp,
                    (
                        (
                            xp.astype(
                                _utils.count_trailing_zeros_uint32(
                                    xp,
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, x), xp.uint32
                                    ),
                                ),
                                xp.int32,
                            )
                        )
                        + (
                            xp.astype(
                                _utils.count_leading_zeros_uint32(
                                    xp,
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, x), xp.uint32
                                    ),
                                ),
                                xp.int32,
                            )
                        )
                    )
                    == (xp.full(shape, 31, dtype=xp.int32, device=device)),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_1_0):
                E_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                E_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (
                        (xp.full(shape, -24, dtype=xp.int32, device=device))
                        + (
                            xp.astype(
                                _utils.count_trailing_zeros_uint32(
                                    xp,
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, x), xp.uint32
                                    ),
                                ),
                                xp.int32,
                            )
                        )
                    ),
                    E_0,
                    ...,
                    shape=shape,
                    x=x,
                )
                yE_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                yE_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, E_0, y: xp.astype(
                        (xp.astype(E_0, xp.float32)) * (xp.astype(y, xp.float32)),
                        xp.int32,
                    ),
                    yE_0,
                    ...,
                    shape=shape,
                    E_0=E_0,
                    y=y,
                )
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, y, E_0, yE_0: (
                        (
                            (
                                _utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            (
                                                (
                                                    (
                                                        xp.astype(
                                                            _utils._view_float16_as_uint16(
                                                                xp, y
                                                            ),
                                                            xp.int32,
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            shape,
                                                            10,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                & (
                                                    xp.full(
                                                        shape,
                                                        31,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            + (
                                                xp.astype(
                                                    _utils.count_trailing_zeros_uint32(
                                                        xp,
                                                        xp.astype(
                                                            (
                                                                xp.astype(
                                                                    _utils._view_float16_as_uint16(
                                                                        xp, y
                                                                    ),
                                                                    xp.int32,
                                                                )
                                                            )
                                                            | (
                                                                xp.full(
                                                                    shape,
                                                                    1024,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint32,
                                                        ),
                                                    ),
                                                    xp.int32,
                                                )
                                            )
                                        )
                                        + (
                                            xp.astype(
                                                _utils.count_trailing_zeros_uint32(
                                                    xp, xp.astype(E_0, xp.uint32)
                                                ),
                                                xp.int32,
                                            )
                                        )
                                    )
                                    >= (
                                        xp.full(
                                            shape, 25, dtype=xp.int32, device=device
                                        )
                                    ),
                                )
                            )
                            & (
                                _utils._cast_bool(
                                    xp,
                                    (xp.full(shape, -25, dtype=xp.int32, device=device))
                                    <= (yE_0),
                                )
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (yE_0)
                                <= (xp.full(shape, 15, dtype=xp.int32, device=device)),
                            )
                        )
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    y=y,
                    E_0=E_0,
                    yE_0=yE_0,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, yE_0: (
                            (
                                (xp.full(shape, 1023, dtype=xp.uint64, device=device))
                                + (xp.astype(yE_0, xp.uint64))
                            )
                            << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                        ),
                        out,
                        ...,
                        shape=shape,
                        yE_0=yE_0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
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
            lambda shape, y: _utils._cast_bool(
                xp,
                (
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    & (xp.full(shape, 255, dtype=xp.int32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.int32, device=device)),
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            y=y,
        )
        if xp.any(cond_0_1_2_3):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 13312, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, 20, dtype=xp.uint64, device=device),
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
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 14336, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, 18, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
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
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 14848, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, 52, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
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
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 15360, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, 17, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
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
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 15616, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, 84, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5,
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
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 15872, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, 50, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6,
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
            cond_0_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 16128, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, 116, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7,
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
            cond_0_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 16384, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, 33, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8,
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
            cond_0_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 16640, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9,
                    lambda shape: xp.full(shape, 82, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 16896, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape: xp.full(shape, 49, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 17152, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, 114, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 17408, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(shape, 65, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 17664, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, 81, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 17920, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, 97, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        ...,
                        shape=shape,
                    )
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, y: _utils._cast_bool(
                    xp,
                    (xp.astype(_utils._view_float16_as_uint16(xp, y), xp.int32))
                    == (xp.full(shape, 18176, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape: xp.full(shape, 113, dtype=xp.uint64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        ...,
                        shape=shape,
                    )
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
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.uint64, device=device),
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


def get_flag[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
) -> _utils.ShapedArray[Shape, Device, _utils.floating_exception]:
    out: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    out = flag
    return out
    return out


def set_flag[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    flag: _utils.floating_exception,
) -> None:
    return None


def fast_pow[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.uint64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ret: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ret = xp.full(shape, 1.0, dtype=xp.float64, device=device)
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp,
        ((y) & (xp.full(shape, 4, dtype=xp.uint64, device=device)))
        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond):
        ret = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, x: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) * (x)
            ),
            ret,
            ...,
            shape=shape,
            x=x,
        )

    ret = (ret) * (ret)
    cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = _utils._cast_bool(
        xp,
        ((y) & (xp.full(shape, 2, dtype=xp.uint64, device=device)))
        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond_0):
        ret = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ret, x: (ret) * (x),
            ret,
            ...,
            shape=shape,
            ret=ret,
            x=x,
        )

    ret = (ret) * (ret)
    cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1 = _utils._cast_bool(
        xp,
        ((y) & (xp.full(shape, 1, dtype=xp.uint64, device=device)))
        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond_0_1):
        ret = _utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda shape, ret, x: (ret) * (x),
            ret,
            ...,
            shape=shape,
            ret=ret,
            x=x,
        )

    out = ret
    return out
    return out


def log_in_pow[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xd = x
    expo: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    expo = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, xd))
            >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, xd))
            & (xp.full(shape, 4433230883192832, dtype=xp.uint64, device=device))
        )
        >> (xp.full(shape, 46, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    xd = (
        xp.astype(
            (_utils._view_float64_as_uint64(xp, xd))
            & (xp.full(shape, 70368744177663, dtype=xp.uint64, device=device)),
            xp.float64,
        )
    ) * (
        _utils._index_array(
            xp, _utils.Constant.eval(xp, device, clut), xp.astype(i, xp.uint64)
        )
    )
    xd = (xd) * (
        _utils.mul_add_float64(
            xp,
            _utils.mul_add_float64(
                xp,
                _utils.mul_add_float64(
                    xp,
                    _utils.mul_add_float64(
                        xp,
                        xp.full(shape, 0.2, dtype=xp.float64, device=device),
                        xd,
                        xp.full(shape, -0.25, dtype=xp.float64, device=device),
                    ),
                    xd,
                    xp.full(shape, 0.3333333333333333, dtype=xp.float64, device=device),
                ),
                xd,
                xp.full(shape, -0.5, dtype=xp.float64, device=device),
            ),
            xd,
            xp.full(shape, 1.0, dtype=xp.float64, device=device),
        )
    )
    out = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
        xp.astype(expo, xp.float64),
        (
            _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 64, dtype=xp.uint64, device=device))
                + (xp.astype(i, xp.uint64)),
            )
        )
        + (xd),
    )
    return out
    return out


def exp_in_pow[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xd = x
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
            lambda shape, xd: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, xd))
                    & (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    )
                )
                == (
                    xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            xd=xd,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, xd: _utils._cast_bool(
                    xp,
                    (_utils._view_float64_as_uint64(xp, xd))
                    == (xp.full(shape, 8556380160, dtype=xp.uint64, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                xd=xd,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                    out,
                    ...,
                    shape=shape,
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

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, xd: (xd) + (xd),
                    out,
                    ...,
                    shape=shape,
                    xd=xd,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0_1,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0_1):
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, xd: _utils._cast_bool(
                    xp,
                    (_utils._view_float64_as_uint64(xp, xd))
                    > (
                        xp.full(
                            shape, 13848942844199533892, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                xd=xd,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(
                        shape, 2.9802322387695313e-8, dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, xd: _utils._cast_bool(
                        xp,
                        (xd)
                        > (
                            xp.full(
                                shape,
                                11.090354888959125,
                                dtype=xp.float64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    xd=xd,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, 65536.0, dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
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
        j: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        j = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd: xp.round(
                (xp.full(shape, 92.33248261689366, dtype=xp.float64, device=device))
                * (xd)
            ),
            j,
            ...,
            shape=shape,
            xd=xd,
        )
        jint: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        jint = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j: xp.astype(j, xp.int64),
            jint,
            ...,
            shape=shape,
            j=j,
        )
        i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jint: xp.astype(
                (jint) & (xp.full(shape, 63, dtype=xp.int64, device=device)), xp.int32
            ),
            i,
            ...,
            shape=shape,
            jint=jint,
        )
        r_xp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r_xp = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j, xd: _utils.mul_add_float64(
                xp,
                xp.full(shape, -0.010830424696249145, dtype=xp.float64, device=device),
                j,
                xd,
            ),
            r_xp,
            ...,
            shape=shape,
            j=j,
            xd=xd,
        )
        r_xp = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_xp: _utils.mul_add_float64(
                xp,
                _utils.mul_add_float64(
                    xp,
                    _utils.mul_add_float64(
                        xp,
                        xp.full(
                            shape, 0.1666666666666643, dtype=xp.float64, device=device
                        ),
                        r_xp,
                        xp.full(shape, 0.5, dtype=xp.float64, device=device),
                    ),
                    r_xp,
                    xp.full(shape, 1.0, dtype=xp.float64, device=device),
                ),
                r_xp,
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
            ),
            r_xp,
            ...,
            shape=shape,
            r_xp=r_xp,
        )
        ret: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ret = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_xp, i: (
                (r_xp)
                * (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 128, dtype=xp.uint64, device=device))
                        + (xp.astype(i, xp.uint64)),
                    )
                )
            ),
            ret,
            ...,
            shape=shape,
            r_xp=r_xp,
            i=i,
        )
        ret = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ret, jint: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, ret))
                + (
                    (
                        xp.astype(
                            (jint)
                            >> (xp.full(shape, 6, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    * (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device))
                ),
            ),
            ret,
            ...,
            shape=shape,
            ret=ret,
            jint=jint,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, ret: ret, out, ..., shape=shape, ret=ret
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


def pow[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
    y: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded power function for binary16 value."""
    xp = _utils.array_namespace(x, y)
    (
        x,
        y,
    ) = xp.broadcast_arrays(x, y)
    shape = x.shape
    device = x.device
    out = pow_impl(xp, shape, device, x, y)
    return out


def pow_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
    y: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    impure = get_flag(xp, shape, device)
    flag = impure
    vx: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    vx = x
    vy: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    vy = y
    sign: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    sign = xp.full(shape, 0, dtype=xp.uint64, device=device)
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
            lambda shape, vx: _utils._cast_bool(
                xp,
                (
                    (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                    & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                )
                == (xp.full(shape, 15360, dtype=xp.int32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            vx=vx,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, vx: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        >> (xp.full(shape, 15, dtype=xp.int32, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                vx=vx,
            )
            if xp.any(cond_0):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, vy: _utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vy), xp.int32
                                )
                            )
                            & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                        )
                        > (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                if xp.any(cond_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, y: (y) + (y),
                        out,
                        ...,
                        shape=shape,
                        y=y,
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
                impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, vy: isint(xp, shape, device, vy),
                    impure_0,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, impure_0: _utils._cast_bool(
                        xp,
                        (impure_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                if xp.any(cond_0_1_0):
                    impure_0_0: _utils.ShapedArray[Shape, Device, _utils.float16] = (
                        xp.zeros(shape, dtype=_utils._float16(xp), device=device)
                    )
                    impure_0_0_0: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                        xp.zeros(shape, dtype=xp.int32, device=device)
                    )
                    impure_0_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, vy: isodd(xp, shape, device, vy),
                        impure_0_0_0,
                        ...,
                        shape=shape,
                        vy=vy,
                    )
                    cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, impure_0_0_0: _utils._cast_bool(
                            xp,
                            (impure_0_0_0)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                        impure_0_0_0=impure_0_0_0,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, cond_0_1_2: cond_0_1_2,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2=cond_0_1_2,
                    )
                    if xp.any(cond_0_1_2_3):
                        impure_0_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, vx: vx,
                            impure_0_0,
                            ...,
                            shape=shape,
                            vx=vx,
                        )

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, cond_0_1_2: ~(cond_0_1_2),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2=cond_0_1_2,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        impure_0_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, vx: -(vx),
                            impure_0_0,
                            ...,
                            shape=shape,
                            vx=vx,
                        )

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, impure_0_0: impure_0_0,
                        out,
                        ...,
                        shape=shape,
                        impure_0_0=impure_0_0,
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
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
                lambda shape, vy, y, x: xp.where(
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                            )
                            > (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                & (xp.full(shape, 512, dtype=xp.int32, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    ),
                    (y) + (y),
                    x,
                ),
                out,
                ...,
                shape=shape,
                vy=vy,
                y=y,
                x=x,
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
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vy: _utils._cast_bool(
                xp,
                (
                    (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                    & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.int32, device=device)),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, vx, x: xp.where(
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                            )
                            > (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                & (xp.full(shape, 512, dtype=xp.int32, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    ),
                    (x) + (x),
                    xp.full(shape, 1.0, dtype=_utils._float16(xp), device=device),
                ),
                out,
                ...,
                shape=shape,
                vx=vx,
                x=x,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vy: _utils._cast_bool(
                xp,
                (
                    (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                    & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                )
                >= (xp.full(shape, 31744, dtype=xp.int32, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, vx: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                    )
                    > (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                vx=vx,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, vy: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                    )
                    == (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                vy=vy,
            )
            if xp.any(cond_0_0_1):
                cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, vx, vy: _utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    _utils._cast_bool(
                                        xp,
                                        (
                                            (
                                                xp.astype(
                                                    _utils._view_float16_as_uint16(
                                                        xp, vx
                                                    ),
                                                    xp.int32,
                                                )
                                            )
                                            & (
                                                xp.full(
                                                    shape,
                                                    32767,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        < (
                                            xp.full(
                                                shape,
                                                15360,
                                                dtype=xp.int32,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    xp.int32,
                                )
                            )
                            ^ (
                                (
                                    xp.astype(
                                        _utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                >> (xp.full(shape, 15, dtype=xp.int32, device=device))
                            )
                        )
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    vx=vx,
                    vy=vy,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1_0_1: cond_0_1_0_1,
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=_utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1_0_1: ~(cond_0_1_0_1),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape,
                            float("inf"),
                            dtype=_utils._float16(xp),
                            device=device,
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, y: (y) + (y),
                out,
                ...,
                shape=shape,
                y=y,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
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
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx: _utils._cast_bool(
                xp,
                (
                    (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                    & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.int32, device=device)),
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            vx=vx,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, vy: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        >> (xp.full(shape, 15, dtype=xp.int32, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                vy=vy,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, cond_0_0_1_2: cond_0_0_1_2,
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0_1_2):
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, vy: isodd(xp, shape, device, vy),
                    impure_0_1,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                impure_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                impure_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, vx: _utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vx), xp.int32
                                )
                            )
                            >> (xp.full(shape, 1, dtype=xp.int32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    impure_0_0_1,
                    ...,
                    shape=shape,
                    vx=vx,
                )
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure_0_1, impure_0_0_1: (
                        (
                            _utils._cast_bool(
                                xp,
                                (impure_0_1)
                                != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                            )
                        )
                        & (impure_0_0_1)
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                    impure_0_0_1=impure_0_0_1,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape,
                            float("-inf"),
                            dtype=_utils._float16(xp),
                            device=device,
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape,
                            float("inf"),
                            dtype=_utils._float16(xp),
                            device=device,
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, cond_0_0_1_2: ~(cond_0_0_1_2),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0_1_2_3):
                impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                    xp.zeros(shape, dtype=xp.int32, device=device)
                )
                impure_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, vy: isodd(xp, shape, device, vy),
                    impure_0_1_2,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                impure_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                impure_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, vx: _utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vx), xp.int32
                                )
                            )
                            >> (xp.full(shape, 1, dtype=xp.int32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    impure_0_0_1_2,
                    ...,
                    shape=shape,
                    vx=vx,
                )
                cond_0_1_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1_2, impure_0_0_1_2: (
                        (
                            _utils._cast_bool(
                                xp,
                                (impure_0_1_2)
                                != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                            )
                        )
                        & (impure_0_0_1_2)
                    ),
                    cond_0_1_0_0_1,
                    ...,
                    shape=shape,
                    impure_0_1_2=impure_0_1_2,
                    impure_0_0_1_2=impure_0_0_1_2,
                )
                cond_0_1_2_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, cond_0_1_0_0_1: cond_0_1_0_0_1,
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, -0.0, dtype=_utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3_4_5: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, cond_0_1_0_0_1: ~(cond_0_1_0_0_1),
                    cond_0_1_2_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=_utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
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
        cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx: _utils._cast_bool(
                xp,
                (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                >= (xp.full(shape, 31744, dtype=xp.int32, device=device)),
            ),
            cond_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            vx=vx,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, vx: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                    )
                    == (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                vx=vx,
            )
            if xp.any(cond_0_0_1_2_3):
                impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                    xp.zeros(shape, dtype=xp.int32, device=device)
                )
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, vy: isodd(xp, shape, device, vy),
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, impure_0_1_2_3: _utils._cast_bool(
                        xp,
                        (impure_0_1_2_3)
                        == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                    impure_0_1_2_3=impure_0_1_2_3,
                )
                if xp.any(cond_0_1_0_1_2_3_4):
                    vx = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, vx: _utils._view_uint16_as_float16(
                            xp,
                            (_utils._view_float16_as_uint16(xp, vx))
                            & (xp.full(shape, 32767, dtype=xp.uint16, device=device)),
                        ),
                        vx,
                        ...,
                        shape=shape,
                        vx=vx,
                    )

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, vy: _utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vy), xp.int32
                                )
                            )
                            >> (xp.full(shape, 15, dtype=xp.int32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5):
                    vx = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, vx: _utils._view_uint16_as_float16(
                            xp,
                            (_utils._view_float16_as_uint16(xp, vx))
                            & (xp.full(shape, 32768, dtype=xp.uint16, device=device)),
                        ),
                        vx,
                        ...,
                        shape=shape,
                        vx=vx,
                    )

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, vx: vx,
                    out,
                    ...,
                    shape=shape,
                    vx=vx,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, vx: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        & (xp.full(shape, 32767, dtype=xp.int32, device=device))
                    )
                    > (xp.full(shape, 31744, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                vx=vx,
            )
            if xp.any(cond_0_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, x: (x) + (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                xp.zeros(shape, dtype=xp.int32, device=device)
            )
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, vy: isint(xp, shape, device, vy),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                vy=vy,
            )
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, impure_0_1_2_3_4: _utils._cast_bool(
                    xp,
                    (impure_0_1_2_3_4)
                    == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
            )
            cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, cond_0_0_1_2_3_4_5: cond_0_0_1_2_3_4_5,
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, cond_0_0_1_2_3_4_5: ~(cond_0_0_1_2_3_4_5),
                cond_0_1_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                impure_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                    xp.zeros(shape, dtype=xp.int32, device=device)
                )
                impure_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, vy: isodd(xp, shape, device, vy),
                    impure_0_0_1_2_3,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                cond_0_1_2_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, impure_0_0_1_2_3: _utils._cast_bool(
                        xp,
                        (impure_0_0_1_2_3)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_2_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    impure_0_0_1_2_3=impure_0_0_1_2_3,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                    sign = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, 9223372036854775808, dtype=xp.uint64, device=device
                        ),
                        sign,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            vx = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, vx: _utils._view_uint16_as_float16(
                    xp,
                    (_utils._view_float16_as_uint16(xp, vx))
                    & (xp.full(shape, 32767, dtype=xp.uint16, device=device)),
                ),
                vx,
                ...,
                shape=shape,
                vx=vx,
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
        cond_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 7316, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 12732, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape: xp.full(
                    shape, 0.3794, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8,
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
        cond_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 21371, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 9663, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape: xp.full(
                    shape, 1.097, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9,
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
        cond_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 30059, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 4398, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape: xp.full(
                    shape, 1.007, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 3382, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 8982, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape: xp.full(
                    shape, 0.8945, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 10043, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 14515, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape: xp.full(
                    shape, 0.12305, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 12987, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 16962, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                lambda shape: xp.full(
                    shape, 0.00761, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 19783, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 40287, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                lambda shape: xp.full(
                    shape, 0.9844, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 11815, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 49415, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                lambda shape: xp.full(
                    shape, 360.5, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 5323, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 48710, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                lambda shape: xp.full(
                    shape, 39650.0, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    ...,
                    shape=shape,
                )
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: (
                (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vx), xp.int32))
                        == (xp.full(shape, 31423, dtype=xp.int32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float16_as_uint16(xp, vy), xp.int32))
                        == (xp.full(shape, 36037, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                lambda shape: xp.full(
                    shape, 0.997, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                    ...,
                    shape=shape,
                )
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18 = (
            _utils._apply_where_with_out(
                xp,
                cond_noreturn,
                lambda shape, vx, vy: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vx), xp.int32
                                )
                            )
                            == (xp.full(shape, 25868, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vy), xp.int32
                                )
                            )
                            == (xp.full(shape, 39917, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                ...,
                shape=shape,
                vx=vx,
                vy=vy,
            )
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                lambda shape: xp.full(
                    shape, 0.9727, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                    ...,
                    shape=shape,
                )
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19 = (
            _utils._apply_where_with_out(
                xp,
                cond_noreturn,
                lambda shape, vx, vy: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vx), xp.int32
                                )
                            )
                            == (xp.full(shape, 10656, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vy), xp.int32
                                )
                            )
                            == (xp.full(shape, 46543, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                ...,
                shape=shape,
                vx=vx,
                vy=vy,
            )
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                lambda shape: xp.full(
                    shape, 3.11, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                    ...,
                    shape=shape,
                )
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20 = (
            _utils._apply_where_with_out(
                xp,
                cond_noreturn,
                lambda shape, vx, vy: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vx), xp.int32
                                )
                            )
                            == (xp.full(shape, 6121, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vy), xp.int32
                                )
                            )
                            == (xp.full(shape, 45519, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
                ...,
                shape=shape,
                vx=vx,
                vy=vy,
            )
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
                lambda shape: xp.full(
                    shape, 3.11, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
                    ...,
                    shape=shape,
                )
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
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21 = (
            _utils._apply_where_with_out(
                xp,
                cond_noreturn,
                lambda shape, vx, vy: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vx), xp.int32
                                )
                            )
                            == (xp.full(shape, 22920, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float16_as_uint16(xp, vy), xp.int32
                                )
                            )
                            == (xp.full(shape, 37955, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21,
                ...,
                shape=shape,
                vx=vx,
                vy=vy,
            )
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21,
                lambda shape: xp.full(
                    shape, 0.9946, dtype=_utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21,
                    ...,
                    shape=shape,
                )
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
        isex: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vx, vy: is_exact(xp, shape, device, vx, vy),
            impure_0_1_2_3_4_5,
            ...,
            shape=shape,
            vx=vx,
            vy=vy,
        )
        isex = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
            isex,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
        )
        ret: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22 = (
            _utils._apply_where_with_out(
                xp,
                cond_noreturn,
                lambda shape, isex: _utils._cast_bool(
                    xp, (isex) > (xp.full(shape, 255, dtype=xp.uint64, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22,
                ...,
                shape=shape,
                isex=isex,
            )
        )
        cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22: (
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22
            ),
            cond_0_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22=cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6):
            ret = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6,
                lambda shape, isex: _utils._view_uint64_as_float64(xp, isex),
                ret,
                ...,
                shape=shape,
                isex=isex,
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
        cond_0_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22: (
                ~(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22)
            ),
            cond_0_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22=cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20_21_22,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7):
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, isex: _utils._cast_bool(
                    xp, (isex) != (xp.full(shape, 0, dtype=xp.uint64, device=device))
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                isex=isex,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                impure_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, vx: log_in_pow(
                        xp, shape, device, xp.astype(vx, xp.float64)
                    ),
                    impure_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    vx=vx,
                )
                impure_0_0_1_2_3_4: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, vy: xp.astype(vy, xp.float64),
                    impure_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                impure_0_1_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, impure_0_1_2_3_4_5_6, impure_0_0_1_2_3_4: exp_in_pow(
                        xp, shape, device, (impure_0_1_2_3_4_5_6) * (impure_0_0_1_2_3_4)
                    ),
                    impure_0_1_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
                    impure_0_0_1_2_3_4=impure_0_0_1_2_3_4,
                )
                ret = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, impure_0_1_0: impure_0_1_0,
                    ret,
                    ...,
                    shape=shape,
                    impure_0_1_0=impure_0_1_0,
                )
                test_exact1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, vx, isex: fast_pow(
                        xp,
                        shape,
                        device,
                        xp.astype(vx, xp.float64),
                        (isex) >> (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                    ),
                    impure_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    vx=vx,
                    isex=isex,
                )
                test_exact1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
                    test_exact1,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
                )
                test_exact2: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                test_exact2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, ret: _utils._view_uint64_as_float64(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, ret))
                            + (
                                xp.full(
                                    shape, 1099511627776, dtype=xp.uint64, device=device
                                )
                            )
                        )
                        & (
                            xp.full(
                                shape,
                                18446741874686296064,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    test_exact2,
                    ...,
                    shape=shape,
                    ret=ret,
                )
                impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, test_exact2, isex: fast_pow(
                        xp,
                        shape,
                        device,
                        test_exact2,
                        (isex) & (xp.full(shape, 15, dtype=xp.uint64, device=device)),
                    ),
                    impure_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    test_exact2=test_exact2,
                    isex=isex,
                )
                test_exact2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
                    test_exact2,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
                )
                cond_0_1_2_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, test_exact1, test_exact2: _utils._cast_bool(
                        xp,
                        (_utils._view_float64_as_uint64(xp, test_exact1))
                        == (_utils._view_float64_as_uint64(xp, test_exact2)),
                    ),
                    cond_0_1_2_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    test_exact1=test_exact1,
                    test_exact2=test_exact2,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7):
                    ret = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6_7,
                        lambda shape, ret: _utils._view_uint64_as_float64(
                            xp,
                            (
                                (_utils._view_float64_as_uint64(xp, ret))
                                + (
                                    xp.full(
                                        shape,
                                        1099511627776,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                )
                            )
                            & (
                                xp.full(
                                    shape,
                                    18446741874686296064,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        ret,
                        ...,
                        shape=shape,
                        ret=ret,
                    )
                    _utils._apply_where_unit_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6_7,
                        lambda shape, flag: set_flag(xp, shape, device, flag),
                        ...,
                        shape=shape,
                        flag=flag,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9):
                impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, vx: log_in_pow(
                        xp, shape, device, xp.astype(vx, xp.float64)
                    ),
                    impure_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    shape=shape,
                    vx=vx,
                )
                impure_0_0_1_2_3_4_5: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, vy: xp.astype(vy, xp.float64),
                    impure_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    vy=vy,
                )
                impure_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9, impure_0_0_1_2_3_4_5: (
                        exp_in_pow(
                            xp,
                            shape,
                            device,
                            (impure_0_1_2_3_4_5_6_7_8_9) * (impure_0_0_1_2_3_4_5),
                        )
                    ),
                    impure_0_1_0_1,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
                    impure_0_0_1_2_3_4_5=impure_0_0_1_2_3_4_5,
                )
                ret = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_0_1: impure_0_1_0_1,
                    ret,
                    ...,
                    shape=shape,
                    impure_0_1_0_1=impure_0_1_0_1,
                )

            cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5_6_7,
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
        ret = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ret, sign: _utils._view_uint64_as_float64(
                xp, (_utils._view_float64_as_uint64(xp, ret)) + (sign)
            ),
            ret,
            ...,
            shape=shape,
            ret=ret,
            sign=sign,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ret: xp.astype(ret, _utils._float16(xp)),
            out,
            ...,
            shape=shape,
            ret=ret,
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
