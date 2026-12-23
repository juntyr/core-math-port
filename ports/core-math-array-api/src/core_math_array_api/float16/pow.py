# Correctly-rounded power function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/33b3f73d7eeec90c59b1698ecbc96ad364cb0f7a/src/binary16/pow/powf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full(
                (), 0.0000000000000002220446049250313, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000021862853408003084, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000002153159805333637, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000021210230918211945, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000020898315757650005, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000020595441616234788, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000020301221021717148, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000020015288331270428, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000019737298215558337, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000019466924267400004, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000019203857723245952, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000018947806286936006, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000018698493046318425, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000018455655474288318, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000018219044506669235, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000017988423690129118, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000017763568394002506, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000175442650804963, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000017330310628295127, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000017121511705062656, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001691768418476429, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000016718652606120004, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001652424966883954, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000016334315764600004, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000016148698540002277, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000015967252488991015, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000015789838572446671, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000015616323862859346, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001544658121217609, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000015280488941077425, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000015117930548087238, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001495879443705474, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000014802973661668753, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000014650365685775261, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001450087215836939, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000014354398702224247, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000014210854715202004, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001407015318336832, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000013932210505100003, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000013796946325438837, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000013664283380001927, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000013534147347811433, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001340646671245472, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001328117263102991, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000013158198810372225, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000013037481390093582, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001291895883200182, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000128025718154973, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000012688263138573217, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001257597762407257, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001246566203087895, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000012357264969740873, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000012250736823450003, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000012146029671112825, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000012043097216272884, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011941894718657145, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011842378929335003, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011744508029092565, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011648241569837709, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000001155354041886342, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011460366705808067, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011368683772161603, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011278456123176193, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011189649382048822, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
)
lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), 0.015504186535965254, dtype=xp.float64, device=device),
            xp.full((), 0.030771658666753687, dtype=xp.float64, device=device),
            xp.full((), 0.0458095360312942, dtype=xp.float64, device=device),
            xp.full((), 0.06062462181643484, dtype=xp.float64, device=device),
            xp.full((), 0.07522342123758753, dtype=xp.float64, device=device),
            xp.full((), 0.08961215868968714, dtype=xp.float64, device=device),
            xp.full((), 0.10379679368164356, dtype=xp.float64, device=device),
            xp.full((), 0.11778303565638346, dtype=xp.float64, device=device),
            xp.full((), 0.13157635778871926, dtype=xp.float64, device=device),
            xp.full((), 0.1451820098444979, dtype=xp.float64, device=device),
            xp.full((), 0.15860503017663857, dtype=xp.float64, device=device),
            xp.full((), 0.17185025692665923, dtype=xp.float64, device=device),
            xp.full((), 0.184922338494012, dtype=xp.float64, device=device),
            xp.full((), 0.19782574332991987, dtype=xp.float64, device=device),
            xp.full((), 0.21056476910734964, dtype=xp.float64, device=device),
            xp.full((), 0.22314355131420976, dtype=xp.float64, device=device),
            xp.full((), 0.2355660713127669, dtype=xp.float64, device=device),
            xp.full((), 0.24783616390458127, dtype=xp.float64, device=device),
            xp.full((), 0.25995752443692605, dtype=xp.float64, device=device),
            xp.full((), 0.27193371548364176, dtype=xp.float64, device=device),
            xp.full((), 0.2837681731306446, dtype=xp.float64, device=device),
            xp.full((), 0.2954642128938359, dtype=xp.float64, device=device),
            xp.full((), 0.3070250352949119, dtype=xp.float64, device=device),
            xp.full((), 0.3184537311185346, dtype=xp.float64, device=device),
            xp.full((), 0.329753286372468, dtype=xp.float64, device=device),
            xp.full((), 0.3409265869705932, dtype=xp.float64, device=device),
            xp.full((), 0.3519764231571782, dtype=xp.float64, device=device),
            xp.full((), 0.3629054936893685, dtype=xp.float64, device=device),
            xp.full((), 0.37371640979358406, dtype=xp.float64, device=device),
            xp.full((), 0.38441169891033206, dtype=xp.float64, device=device),
            xp.full((), 0.394993808240869, dtype=xp.float64, device=device),
            xp.full((), 0.4054651081081644, dtype=xp.float64, device=device),
            xp.full((), 0.415827895143711, dtype=xp.float64, device=device),
            xp.full((), 0.4260843953109001, dtype=xp.float64, device=device),
            xp.full((), 0.43623676677491807, dtype=xp.float64, device=device),
            xp.full((), 0.44628710262841953, dtype=xp.float64, device=device),
            xp.full((), 0.4562374334815876, dtype=xp.float64, device=device),
            xp.full((), 0.46608972992459924, dtype=xp.float64, device=device),
            xp.full((), 0.4758459048699639, dtype=xp.float64, device=device),
            xp.full((), 0.4855078157817008, dtype=xp.float64, device=device),
            xp.full((), 0.4950772667978515, dtype=xp.float64, device=device),
            xp.full((), 0.5045560107523953, dtype=xp.float64, device=device),
            xp.full((), 0.5139457511022343, dtype=xp.float64, device=device),
            xp.full((), 0.5232481437645479, dtype=xp.float64, device=device),
            xp.full((), 0.5324647988694718, dtype=xp.float64, device=device),
            xp.full((), 0.5415972824327444, dtype=xp.float64, device=device),
            xp.full((), 0.5506471179526623, dtype=xp.float64, device=device),
            xp.full((), 0.5596157879354227, dtype=xp.float64, device=device),
            xp.full((), 0.5685047353526688, dtype=xp.float64, device=device),
            xp.full((), 0.5773153650348236, dtype=xp.float64, device=device),
            xp.full((), 0.5860490450035782, dtype=xp.float64, device=device),
            xp.full((), 0.5947071077466928, dtype=xp.float64, device=device),
            xp.full((), 0.6032908514380843, dtype=xp.float64, device=device),
            xp.full((), 0.6118015411059929, dtype=xp.float64, device=device),
            xp.full((), 0.6202404097518576, dtype=xp.float64, device=device),
            xp.full((), 0.6286086594223741, dtype=xp.float64, device=device),
            xp.full((), 0.6369074622370692, dtype=xp.float64, device=device),
            xp.full((), 0.6451379613735847, dtype=xp.float64, device=device),
            xp.full((), 0.6533012720127457, dtype=xp.float64, device=device),
            xp.full((), 0.661398482245365, dtype=xp.float64, device=device),
            xp.full((), 0.6694306539426292, dtype=xp.float64, device=device),
            xp.full((), 0.6773988235918061, dtype=xp.float64, device=device),
            xp.full((), 0.6853040030989194, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
            xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
            xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
            xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
            xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
            xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
            xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
            xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
            xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
            xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
            xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
            xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
            xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
            xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
            xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 1.3690024229745907, dtype=xp.float64, device=device),
            xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
            xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
            xp.full((), 1.414213562373095, dtype=xp.float64, device=device),
            xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
            xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
            xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
            xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
            xp.full((), 1.5255981507445382, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
            xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
            xp.full((), 1.5931421513422668, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
            xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
            xp.full((), 1.6636765803267366, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
            xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
            xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
            xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
            xp.full((), 1.8142521755003986, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
            xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
            xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971472, dtype=xp.float64, device=device),
            xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
            xp.full((), 1.9571441241754004, dtype=xp.float64, device=device),
            xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def isint[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    v: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    v = xp.asarray(v, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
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
                lambda v: utils._cast_bool(
                    xp,
                    (xp.astype(v, xp.float32))
                    == (xp.full((), 0, dtype=xp.float32, device=device)),
                ),
                cond_0,
                ...,
                v=v,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full((), 1, dtype=xp.int32, device=device),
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
                            return xp.full((), 1, dtype=xp.int32, device=device)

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
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda v: xp.astype(
                    utils._cast_bool(
                        xp,
                        (
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, v), xp.int32
                                    )
                                )
                                & (xp.full((), 32767, dtype=xp.int32, device=device))
                            )
                            >> (xp.full((), 10, dtype=xp.int32, device=device))
                        )
                        >= (
                            (xp.full((), 25, dtype=xp.int32, device=device))
                            - (
                                xp.astype(
                                    utils.count_trailing_zeros_uint32(
                                        xp,
                                        xp.astype(
                                            (
                                                xp.full(
                                                    (),
                                                    1024,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                            | (
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, v
                                                    ),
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
                    xp.uint32,
                ),
                out,
                ...,
                v=v,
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


def isodd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    v: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    v = xp.asarray(v, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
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
                lambda v: utils._cast_bool(
                    xp,
                    (xp.astype(v, xp.float32))
                    == (xp.full((), 0, dtype=xp.float32, device=device)),
                ),
                cond_0,
                ...,
                v=v,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full((), 0, dtype=xp.int32, device=device),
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
                            return xp.full((), 0, dtype=xp.int32, device=device)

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
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda v: xp.astype(
                    utils._cast_bool(
                        xp,
                        (
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, v), xp.int32
                                    )
                                )
                                & (xp.full((), 32767, dtype=xp.int32, device=device))
                            )
                            >> (xp.full((), 10, dtype=xp.int32, device=device))
                        )
                        == (
                            (xp.full((), 25, dtype=xp.int32, device=device))
                            - (
                                xp.astype(
                                    utils.count_trailing_zeros_uint32(
                                        xp,
                                        xp.astype(
                                            (
                                                xp.full(
                                                    (),
                                                    1024,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                            | (
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, v
                                                    ),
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
                    xp.uint32,
                ),
                out,
                ...,
                v=v,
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


def is_exact[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
    y: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.uint64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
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
                lambda x: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(utils._view_float16_as_uint16(xp, x), xp.int32))
                        & (xp.full((), 1023, dtype=xp.int32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0,
                ...,
                x=x,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: cond_0, cond_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1):
                    E: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    E = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x: (
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, x), xp.int32
                                    )
                                )
                                >> (xp.full((), 10, dtype=xp.int32, device=device))
                            )
                            - (xp.full((), 15, dtype=xp.int32, device=device))
                        ),
                        E,
                        ...,
                        x=x,
                    )
                    yE: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    yE = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda E, y: xp.astype(
                            (xp.astype(E, xp.float32)) * (xp.astype(y, xp.float32)),
                            xp.int32,
                        ),
                        yE,
                        ...,
                        E=E,
                        y=y,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda y, E, yE: (
                                (
                                    (
                                        utils._cast_bool(
                                            xp,
                                            (
                                                (
                                                    (
                                                        (
                                                            (
                                                                xp.astype(
                                                                    utils._view_float16_as_uint16(
                                                                        xp, y
                                                                    ),
                                                                    xp.int32,
                                                                )
                                                            )
                                                            >> (
                                                                xp.full(
                                                                    (),
                                                                    10,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                        & (
                                                            xp.full(
                                                                (),
                                                                31,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    + (
                                                        xp.astype(
                                                            utils.count_trailing_zeros_uint32(
                                                                xp,
                                                                xp.astype(
                                                                    (
                                                                        xp.astype(
                                                                            utils._view_float16_as_uint16(
                                                                                xp, y
                                                                            ),
                                                                            xp.int32,
                                                                        )
                                                                    )
                                                                    | (
                                                                        xp.full(
                                                                            (),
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
                                                        utils.count_trailing_zeros_uint32(
                                                            xp, xp.astype(E, xp.uint32)
                                                        ),
                                                        xp.int32,
                                                    )
                                                )
                                            )
                                            >= (
                                                xp.full(
                                                    (),
                                                    25,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    & (
                                        utils._cast_bool(
                                            xp,
                                            (
                                                xp.full(
                                                    (),
                                                    -25,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                            <= (yE),
                                        )
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (yE)
                                        <= (
                                            xp.full(
                                                (), 15, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_1_2,
                            ...,
                            y=y,
                            E=E,
                            yE=yE,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda yE: (
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    1023,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                            + (xp.astype(yE, xp.uint64))
                                        )
                                        << (
                                            xp.full(
                                                (), 52, dtype=xp.uint64, device=device
                                            )
                                        )
                                    ),
                                    out,
                                    ...,
                                    yE=yE,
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
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda x: utils._cast_bool(
                                xp,
                                (
                                    (
                                        xp.astype(
                                            utils.count_trailing_zeros_uint32(
                                                xp,
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, x
                                                    ),
                                                    xp.uint32,
                                                ),
                                            ),
                                            xp.int32,
                                        )
                                    )
                                    + (
                                        xp.astype(
                                            utils.count_leading_zeros_uint32(
                                                xp,
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, x
                                                    ),
                                                    xp.uint32,
                                                ),
                                            ),
                                            xp.int32,
                                        )
                                    )
                                )
                                == (xp.full((), 31, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_2_0,
                            ...,
                            x=x,
                        )
                        if xp.any(cond_0_1_2_0):
                            E_0: utils.ShapedArray[Shape, Device, utils.int32] = (
                                xp.zeros((), dtype=xp.int32, device=device)
                            )
                            E_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda x: (
                                    (xp.full((), -24, dtype=xp.int32, device=device))
                                    + (
                                        xp.astype(
                                            utils.count_trailing_zeros_uint32(
                                                xp,
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, x
                                                    ),
                                                    xp.uint32,
                                                ),
                                            ),
                                            xp.int32,
                                        )
                                    )
                                ),
                                E_0,
                                ...,
                                x=x,
                            )
                            yE_0: utils.ShapedArray[Shape, Device, utils.int32] = (
                                xp.zeros((), dtype=xp.int32, device=device)
                            )
                            yE_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda E_0, y: xp.astype(
                                    (xp.astype(E_0, xp.float32))
                                    * (xp.astype(y, xp.float32)),
                                    xp.int32,
                                ),
                                yE_0,
                                ...,
                                E_0=E_0,
                                y=y,
                            )
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda y, E_0, yE_0: (
                                        (
                                            (
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        (
                                                            (
                                                                (
                                                                    (
                                                                        xp.astype(
                                                                            utils._view_float16_as_uint16(
                                                                                xp, y
                                                                            ),
                                                                            xp.int32,
                                                                        )
                                                                    )
                                                                    >> (
                                                                        xp.full(
                                                                            (),
                                                                            10,
                                                                            dtype=xp.int32,
                                                                            device=device,
                                                                        )
                                                                    )
                                                                )
                                                                & (
                                                                    xp.full(
                                                                        (),
                                                                        31,
                                                                        dtype=xp.int32,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            + (
                                                                xp.astype(
                                                                    utils.count_trailing_zeros_uint32(
                                                                        xp,
                                                                        xp.astype(
                                                                            (
                                                                                xp.astype(
                                                                                    utils._view_float16_as_uint16(
                                                                                        xp,
                                                                                        y,
                                                                                    ),
                                                                                    xp.int32,
                                                                                )
                                                                            )
                                                                            | (
                                                                                xp.full(
                                                                                    (),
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
                                                                utils.count_trailing_zeros_uint32(
                                                                    xp,
                                                                    xp.astype(
                                                                        E_0, xp.uint32
                                                                    ),
                                                                ),
                                                                xp.int32,
                                                            )
                                                        )
                                                    )
                                                    >= (
                                                        xp.full(
                                                            (),
                                                            25,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                )
                                            )
                                            & (
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        xp.full(
                                                            (),
                                                            -25,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    )
                                                    <= (yE_0),
                                                )
                                            )
                                        )
                                        & (
                                            utils._cast_bool(
                                                xp,
                                                (yE_0)
                                                <= (
                                                    xp.full(
                                                        (),
                                                        15,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    y=y,
                                    E_0=E_0,
                                    yE_0=yE_0,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda yE_0: (
                                                (
                                                    (
                                                        xp.full(
                                                            (),
                                                            1023,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (xp.astype(yE_0, xp.uint64))
                                                )
                                                << (
                                                    xp.full(
                                                        (),
                                                        52,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            ),
                                            out,
                                            ...,
                                            yE_0=yE_0,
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
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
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
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda y: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                        & (xp.full((), 255, dtype=xp.int32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0,
                ...,
                y=y,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 13312, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full((), 20, dtype=xp.uint64, device=device),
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
                                    return xp.full(
                                        (), 20, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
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
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 14336, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full((), 18, dtype=xp.uint64, device=device),
                                out,
                                ...,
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
                                    return xp.full(
                                        (), 18, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2,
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
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 14848, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda: xp.full((), 52, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 52, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3,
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
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 15360, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda: xp.full((), 17, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 17, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4,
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
                    cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 15616, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda: xp.full((), 84, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 84, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5,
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
                    cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 15872, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6,
                                lambda: xp.full((), 50, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 50, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5_6,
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
                    cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 16128, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7,
                                lambda: xp.full(
                                    (), 116, dtype=xp.uint64, device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 116, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5_6_7,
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
                    cond_0_1_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 16384, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full((), 33, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 33, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 16640, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full((), 82, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 82, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 16896, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda: xp.full((), 49, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 49, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 17152, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                lambda: xp.full(
                                    (), 114, dtype=xp.uint64, device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 114, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda y: utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, y), xp.int32))
                            == (xp.full((), 17408, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        ...,
                        y=y,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                lambda: xp.full((), 65, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 65, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                        utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda y: utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, y), xp.int32
                                    )
                                )
                                == (xp.full((), 17664, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                            ...,
                            y=y,
                        )
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                lambda: xp.full((), 81, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 81, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                        utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda y: utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, y), xp.int32
                                    )
                                )
                                == (xp.full((), 17920, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                            ...,
                            y=y,
                        )
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                lambda: xp.full((), 97, dtype=xp.uint64, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 97, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                        ...,
                                    )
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
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                        utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda y: utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, y), xp.int32
                                    )
                                )
                                == (xp.full((), 18176, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                            ...,
                            y=y,
                        )
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                lambda: xp.full(
                                    (), 113, dtype=xp.uint64, device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 113, dtype=xp.uint64, device=device
                                    )

                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                        ...,
                                    )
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
                lambda: xp.full((), 0, dtype=xp.uint64, device=device),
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
                    return xp.full((), 0, dtype=xp.uint64, device=device)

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
                return xp.full((), 0, dtype=xp.uint64, device=device)

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )


def get_flag[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device], device: Device
) -> utils.floating_exception:
    out: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    if True:  # scope
        out = flag
        return out

    return out


def set_flag[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    flag: utils.floating_exception,
) -> None:
    pass


def fast_pow[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.uint64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ret: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ret = xp.full((), 1, dtype=xp.float64, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            ((y) & (xp.full((), 4, dtype=xp.uint64, device=device)))
            != (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond):
            ret = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: (xp.full((), 1, dtype=xp.float64, device=device)) * (x),
                ret,
                ...,
                x=x,
            )

    ret = (ret) * (ret)
    if True:  # scope
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._cast_bool(
            xp,
            ((y) & (xp.full((), 2, dtype=xp.uint64, device=device)))
            != (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0):
            ret = utils._apply_where_with_out(
                xp, cond_0, lambda ret, x: (ret) * (x), ret, ..., ret=ret, x=x
            )

    ret = (ret) * (ret)
    if True:  # scope
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp,
            ((y) & (xp.full((), 1, dtype=xp.uint64, device=device)))
            != (xp.full((), 0, dtype=xp.uint64, device=device)),
        )
        if xp.any(cond_0_1):
            ret = utils._apply_where_with_out(
                xp, cond_0_1, lambda ret, x: (ret) * (x), ret, ..., ret=ret, x=x
            )

    if True:  # scope
        out = ret
        return out

    return out


def log_in_pow[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xd = x
    expo: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    expo = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, xd))
            >> (xp.full((), 52, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, xd))
            & (xp.full((), 4433230883192832, dtype=xp.uint64, device=device))
        )
        >> (xp.full((), 46, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    xd = (
        xp.astype(
            (utils._view_float64_as_uint64(xp, xd))
            & (xp.full((), 70368744177663, dtype=xp.uint64, device=device)),
            xp.float64,
        )
    ) * ((utils.Constant.eval(xp, device, lut_0))[xp.astype(i, xp.uint64)])
    xd = (xd) * (
        utils.mul_add_float64(
            xp,
            utils.mul_add_float64(
                xp,
                utils.mul_add_float64(
                    xp,
                    utils.mul_add_float64(
                        xp,
                        xp.full((), 0.2, dtype=xp.float64, device=device),
                        xd,
                        xp.full((), -0.25, dtype=xp.float64, device=device),
                    ),
                    xd,
                    xp.full((), 0.3333333333333333, dtype=xp.float64, device=device),
                ),
                xd,
                xp.full((), -0.5, dtype=xp.float64, device=device),
            ),
            xd,
            xp.full((), 1, dtype=xp.float64, device=device),
        )
    )
    if True:  # scope
        out = utils.mul_add_float64(
            xp,
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
            xp.astype(expo, xp.float64),
            ((utils.Constant.eval(xp, device, lut))[xp.astype(i, xp.uint64)]) + (xd),
        )
        return out

    return out


def exp_in_pow[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xd = x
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
                lambda xd: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, xd))
                        & (
                            xp.full(
                                (), 9218868437227405312, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    == (
                        xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                xd=xd,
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
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda xd: utils._cast_bool(
                                xp,
                                (utils._view_float64_as_uint64(xp, xd))
                                == (
                                    xp.full(
                                        (), 8556380160, dtype=xp.uint64, device=device
                                    )
                                ),
                            ),
                            cond_0_0,
                            ...,
                            xd=xd,
                        )
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0: cond_0_0,
                                cond_0_1_2,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda: xp.full(
                                            (), 0, dtype=xp.float64, device=device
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
                                            return xp.full(
                                                (), 0, dtype=xp.float64, device=device
                                            )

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
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0: ~(cond_0_0),
                                cond_0_1_2_0,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda xd: (xd) + (xd),
                                        out,
                                        ...,
                                        xd=xd,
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

                            cond_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                                cond_0_1,
                                ...,
                                cond_0_1=cond_0_1,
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
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda xd: utils._cast_bool(
                                xp,
                                (utils._view_float64_as_uint64(xp, xd))
                                > (
                                    xp.full(
                                        (),
                                        13848942844199533892,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_0_0,
                            ...,
                            xd=xd,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0_0: cond_0_0_0,
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (),
                                            0.000000029802322387695313,
                                            dtype=xp.float64,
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
                                            return xp.full(
                                                (),
                                                0.000000029802322387695313,
                                                dtype=xp.float64,
                                                device=device,
                                            )

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1,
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
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0_0: ~(cond_0_0_0),
                                cond_0_1_2_0_1_2,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                if True:  # scope
                                    cond_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda xd: utils._cast_bool(
                                            xp,
                                            (xd)
                                            > (
                                                xp.full(
                                                    (),
                                                    11.090354888959125,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3,
                                        ...,
                                        xd=xd,
                                    )
                                    if xp.any(cond_0_1_2_3):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda: xp.full(
                                                    (),
                                                    65536,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                out,
                                                ...,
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
                                                    return xp.full(
                                                        (),
                                                        65536,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )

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

                                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda cond_0_1_2_0_1_2, r_return: (
                                            (cond_0_1_2_0_1_2) & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2,
                                        ...,
                                        cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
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

        j: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond,
            lambda xd: xp.round(
                (xp.full((), 92.33248261689366, dtype=xp.float64, device=device)) * (xd)
            ),
            j,
            ...,
            xd=xd,
        )
        jint: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jint = utils._apply_where_with_out(
            xp, cond, lambda j: xp.astype(j, xp.int64), jint, ..., j=j
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
            lambda jint: xp.astype(
                (jint) & (xp.full((), 63, dtype=xp.int64, device=device)), xp.int32
            ),
            i,
            ...,
            jint=jint,
        )
        r_xp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r_xp = utils._apply_where_with_out(
            xp,
            cond,
            lambda j, xd: utils.mul_add_float64(
                xp,
                xp.full((), -0.010830424696249145, dtype=xp.float64, device=device),
                j,
                xd,
            ),
            r_xp,
            ...,
            j=j,
            xd=xd,
        )
        r_xp = utils._apply_where_with_out(
            xp,
            cond,
            lambda r_xp: utils.mul_add_float64(
                xp,
                utils.mul_add_float64(
                    xp,
                    utils.mul_add_float64(
                        xp,
                        xp.full(
                            (), 0.1666666666666643, dtype=xp.float64, device=device
                        ),
                        r_xp,
                        xp.full((), 0.5, dtype=xp.float64, device=device),
                    ),
                    r_xp,
                    xp.full((), 1, dtype=xp.float64, device=device),
                ),
                r_xp,
                xp.full((), 1, dtype=xp.float64, device=device),
            ),
            r_xp,
            ...,
            r_xp=r_xp,
        )
        ret: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ret = utils._apply_where_with_out(
            xp,
            cond,
            lambda r_xp, i: (
                (r_xp)
                * ((utils.Constant.eval(xp, device, lut_0_1))[xp.astype(i, xp.uint64)])
            ),
            ret,
            ...,
            r_xp=r_xp,
            i=i,
        )
        ret = utils._apply_where_with_out(
            xp,
            cond,
            lambda ret, jint: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, ret))
                + (
                    (
                        xp.astype(
                            (jint) >> (xp.full((), 6, dtype=xp.int64, device=device)),
                            xp.uint64,
                        )
                    )
                    * (xp.full((), 4503599627370496, dtype=xp.uint64, device=device))
                ),
            ),
            ret,
            ...,
            ret=ret,
            jint=jint,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda ret: ret, out, ..., ret=ret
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


def pow[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
    y: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded power function for binary16 value."""
    xp = utils.array_namespace(x, y)
    device = x.device
    out = pow_impl(xp, device, x, y)
    return out


def pow_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
    y: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
            (), dtype=xp.uint8, device=device
        )
        tmp = get_flag(xp, device)
        flag = tmp

    vx: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    vx = x
    vy: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    vy = y
    sign: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    sign = xp.full((), 0, dtype=xp.uint64, device=device)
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
                lambda vx: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                        & (xp.full((), 32767, dtype=xp.int32, device=device))
                    )
                    == (xp.full((), 15360, dtype=xp.int32, device=device)),
                ),
                cond_0,
                ...,
                vx=vx,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda vx: utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                >> (xp.full((), 15, dtype=xp.int32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        vx=vx,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda vy: utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, vy),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (), 32767, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    > (
                                        xp.full(
                                            (), 31744, dtype=xp.int32, device=device
                                        )
                                    ),
                                ),
                                cond_0_1_2,
                                ...,
                                vy=vy,
                            )
                            if xp.any(cond_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda y: (y) + (y),
                                        out,
                                        ...,
                                        y=y,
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
                            tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = (
                                xp.zeros((), dtype=xp.int32, device=device)
                            )
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda vy: isint(xp, device, vy),
                                tmp_0,
                                ...,
                                vy=vy,
                            )
                            if True:  # scope
                                cond_0_1_2_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda tmp_0: utils._cast_bool(
                                        xp,
                                        (tmp_0)
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_0,
                                    ...,
                                    tmp_0=tmp_0,
                                )
                                if xp.any(cond_0_1_2_0):
                                    if True:  # scope
                                        tmp_0_1: utils.ShapedArray[
                                            Shape, Device, utils.float16
                                        ] = xp.zeros(
                                            (), dtype=utils._float16(xp), device=device
                                        )
                                        tmp_0_1_2: utils.ShapedArray[
                                            Shape, Device, utils.int32
                                        ] = xp.zeros((), dtype=xp.int32, device=device)
                                        tmp_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda vy: isodd(xp, device, vy),
                                            tmp_0_1_2,
                                            ...,
                                            vy=vy,
                                        )
                                        if True:  # scope
                                            cond_0_1_2_3: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0,
                                                lambda tmp_0_1_2: utils._cast_bool(
                                                    xp,
                                                    (tmp_0_1_2)
                                                    != (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3,
                                                ...,
                                                tmp_0_1_2=tmp_0_1_2,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0,
                                                        lambda cond_0_1_2_3: (
                                                            cond_0_1_2_3
                                                        ),
                                                        cond_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_2_3=cond_0_1_2_3,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4):
                                                    tmp_0_1 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda vx: vx,
                                                            tmp_0_1,
                                                            ...,
                                                            vx=vx,
                                                        )
                                                    )

                                                cond_0_1_2_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0,
                                                        lambda cond_0_1_2_0, r_return: (
                                                            (cond_0_1_2_0)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_0,
                                                        ...,
                                                        cond_0_1_2_0=cond_0_1_2_0,
                                                        r_return=r_return,
                                                    )
                                                )

                                            if True:  # scope
                                                cond_0_1_2_3_4_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0,
                                                        lambda cond_0_1_2_3: (
                                                            ~(cond_0_1_2_3)
                                                        ),
                                                        cond_0_1_2_3_4_0,
                                                        ...,
                                                        cond_0_1_2_3=cond_0_1_2_3,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0):
                                                    tmp_0_1 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda vx: -(vx),
                                                            tmp_0_1,
                                                            ...,
                                                            vx=vx,
                                                        )
                                                    )

                                                cond_0_1_2_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0,
                                                        lambda cond_0_1_2_0, r_return: (
                                                            (cond_0_1_2_0)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_0,
                                                        ...,
                                                        cond_0_1_2_0=cond_0_1_2_0,
                                                        r_return=r_return,
                                                    )
                                                )

                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0,
                                                lambda tmp_0_1: tmp_0_1,
                                                out,
                                                ...,
                                                tmp_0_1=tmp_0_1,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_0,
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

                                                cond_0_1_2_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_0,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_0,
                                                        ...,
                                                    )
                                                )

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda cond_0_1, r_return: (
                                        (cond_0_1) & (~(r_return))
                                    ),
                                    cond_0_1,
                                    ...,
                                    cond_0_1=cond_0_1,
                                    r_return=r_return,
                                )

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full(
                                    (),
                                    float("nan"),
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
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
                                    return xp.full(
                                        (),
                                        float("nan"),
                                        dtype=utils._float16(xp),
                                        device=device,
                                    )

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
                        lambda vy, y, x: xp.where(
                            (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, vy),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (), 32767, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    > (
                                        xp.full(
                                            (), 31744, dtype=xp.int32, device=device
                                        )
                                    ),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, vy),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (), 512, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            ),
                            (y) + (y),
                            x,
                        ),
                        out,
                        ...,
                        vy=vy,
                        y=y,
                        x=x,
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
                lambda vy: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                        & (xp.full((), 32767, dtype=xp.int32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0,
                ...,
                vy=vy,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda vx, x: xp.where(
                            (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, vx),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (), 32767, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    > (
                                        xp.full(
                                            (), 31744, dtype=xp.int32, device=device
                                        )
                                    ),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, vx),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (), 512, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            ),
                            (x) + (x),
                            xp.full((), 1, dtype=utils._float16(xp), device=device),
                        ),
                        out,
                        ...,
                        vx=vx,
                        x=x,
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
                lambda vy: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                        & (xp.full((), 32767, dtype=xp.int32, device=device))
                    )
                    >= (xp.full((), 31744, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1,
                ...,
                vy=vy,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda vx: utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                & (xp.full((), 32767, dtype=xp.int32, device=device))
                            )
                            > (xp.full((), 31744, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        vx=vx,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda x: (x) + (x), out, ..., x=x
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
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda vy: utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                & (xp.full((), 32767, dtype=xp.int32, device=device))
                            )
                            == (xp.full((), 31744, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        vy=vy,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda vx, vy: utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        (
                                                            xp.astype(
                                                                utils._view_float16_as_uint16(
                                                                    xp, vx
                                                                ),
                                                                xp.int32,
                                                            )
                                                        )
                                                        & (
                                                            xp.full(
                                                                (),
                                                                32767,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    < (
                                                        xp.full(
                                                            (),
                                                            15360,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                xp.uint32,
                                            )
                                        )
                                        ^ (
                                            (
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, vy
                                                    ),
                                                    xp.int32,
                                                )
                                            )
                                            >> (
                                                xp.full(
                                                    (),
                                                    15,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                vx=vx,
                                vy=vy,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_1_2_0_1: cond_0_1_2_0_1,
                                    cond_0_1_2_3_0,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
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
                                            if xp.all(r_return):
                                                return xp.full(
                                                    (),
                                                    0,
                                                    dtype=utils._float16(xp),
                                                    device=device,
                                                )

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

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_1_0_1, r_return: (
                                        (cond_0_1_0_1) & (~(r_return))
                                    ),
                                    cond_0_1_0_1,
                                    ...,
                                    cond_0_1_0_1=cond_0_1_0_1,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                cond_0_1_2_3_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_1_2_0_1: ~(cond_0_1_2_0_1),
                                    cond_0_1_2_3_0_1,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                )
                                if xp.any(cond_0_1_2_3_0_1):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda: xp.full(
                                                (),
                                                float("inf"),
                                                dtype=utils._float16(xp),
                                                device=device,
                                            ),
                                            out,
                                            ...,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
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
                                                return xp.full(
                                                    (),
                                                    float("inf"),
                                                    dtype=utils._float16(xp),
                                                    device=device,
                                                )

                                            cond_0_1_2_3_0_1 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                )
                                            )

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda cond_0_1_0_1, r_return: (
                                        (cond_0_1_0_1) & (~(r_return))
                                    ),
                                    cond_0_1_0_1,
                                    ...,
                                    cond_0_1_0_1=cond_0_1_0_1,
                                    r_return=r_return,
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
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda y: (y) + (y), out, ..., y=y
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
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                        & (xp.full((), 32767, dtype=xp.int32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                vx=vx,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda vy: utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                >> (xp.full((), 15, dtype=xp.int32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        vy=vy,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_1_0_1_2: cond_0_1_0_1_2,
                            cond_0_1_2_0_1_2,
                            ...,
                            cond_0_1_0_1_2=cond_0_1_0_1_2,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            if True:  # scope
                                tmp_0_0: utils.ShapedArray[
                                    Shape, Device, utils.int32
                                ] = xp.zeros((), dtype=xp.int32, device=device)
                                tmp_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda vy: isodd(xp, device, vy),
                                    tmp_0_0,
                                    ...,
                                    vy=vy,
                                )
                                tmp_0_1_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                tmp_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda vx: utils._cast_bool(
                                        xp,
                                        (
                                            (
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, vx
                                                    ),
                                                    xp.int32,
                                                )
                                            )
                                            >> (
                                                xp.full(
                                                    (), 1, dtype=xp.int32, device=device
                                                )
                                            )
                                        )
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    tmp_0_1_0,
                                    ...,
                                    vx=vx,
                                )
                                if True:  # scope
                                    cond_0_0_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda tmp_0_0, tmp_0_1_0: (
                                            (
                                                utils._cast_bool(
                                                    xp,
                                                    (tmp_0_0)
                                                    != (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                )
                                            )
                                            & (tmp_0_1_0)
                                        ),
                                        cond_0_0_0,
                                        ...,
                                        tmp_0_0=tmp_0_0,
                                        tmp_0_1_0=tmp_0_1_0,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2,
                                                lambda cond_0_0_0: cond_0_0_0,
                                                cond_0_1_2_3_0_1_2,
                                                ...,
                                                cond_0_0_0=cond_0_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2,
                                                    lambda: xp.full(
                                                        (),
                                                        float("-inf"),
                                                        dtype=utils._float16(xp),
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2,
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
                                                        return xp.full(
                                                            (),
                                                            float("-inf"),
                                                            dtype=utils._float16(xp),
                                                            device=device,
                                                        )

                                                    cond_0_1_2_3_0_1_2 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_0_1_2,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda cond_0_1_2_0_1_2, r_return: (
                                                (cond_0_1_2_0_1_2) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2,
                                            ...,
                                            cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2,
                                                lambda cond_0_0_0: ~(cond_0_0_0),
                                                cond_0_1_2_3_0_1_2_3,
                                                ...,
                                                cond_0_0_0=cond_0_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda: xp.full(
                                                        (),
                                                        float("inf"),
                                                        dtype=utils._float16(xp),
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3,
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
                                                        return xp.full(
                                                            (),
                                                            float("inf"),
                                                            dtype=utils._float16(xp),
                                                            device=device,
                                                        )

                                                    cond_0_1_2_3_0_1_2_3 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_0_1_2_3,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda cond_0_1_2_0_1_2, r_return: (
                                                (cond_0_1_2_0_1_2) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2,
                                            ...,
                                            cond_0_1_2_0_1_2=cond_0_1_2_0_1_2,
                                            r_return=r_return,
                                        )

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_0_1_2, r_return: (
                                (cond_0_0_1_2) & (~(r_return))
                            ),
                            cond_0_0_1_2,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_1_0_1_2: ~(cond_0_1_0_1_2),
                            cond_0_1_2_0_1_2_3,
                            ...,
                            cond_0_1_0_1_2=cond_0_1_0_1_2,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3):
                            if True:  # scope
                                tmp_0_0_1: utils.ShapedArray[
                                    Shape, Device, utils.int32
                                ] = xp.zeros((), dtype=xp.int32, device=device)
                                tmp_0_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda vy: isodd(xp, device, vy),
                                    tmp_0_0_1,
                                    ...,
                                    vy=vy,
                                )
                                tmp_0_1_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                tmp_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda vx: utils._cast_bool(
                                        xp,
                                        (
                                            (
                                                xp.astype(
                                                    utils._view_float16_as_uint16(
                                                        xp, vx
                                                    ),
                                                    xp.int32,
                                                )
                                            )
                                            >> (
                                                xp.full(
                                                    (), 1, dtype=xp.int32, device=device
                                                )
                                            )
                                        )
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    tmp_0_1_0_1,
                                    ...,
                                    vx=vx,
                                )
                                if True:  # scope
                                    cond_0_0_0_1: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_0_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda tmp_0_0_1, tmp_0_1_0_1: (
                                            (
                                                utils._cast_bool(
                                                    xp,
                                                    (tmp_0_0_1)
                                                    != (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                )
                                            )
                                            & (tmp_0_1_0_1)
                                        ),
                                        cond_0_0_0_1,
                                        ...,
                                        tmp_0_0_1=tmp_0_0_1,
                                        tmp_0_1_0_1=tmp_0_1_0_1,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda cond_0_0_0_1: cond_0_0_0_1,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                ...,
                                                cond_0_0_0_1=cond_0_0_0_1,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    lambda: xp.full(
                                                        (),
                                                        -0,
                                                        dtype=utils._float16(xp),
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3_4,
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
                                                        return xp.full(
                                                            (),
                                                            -0,
                                                            dtype=utils._float16(xp),
                                                            device=device,
                                                        )

                                                    cond_0_1_2_3_0_1_2_3_4 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_0_1_2_3_4,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2_3 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda cond_0_1_2_0_1_2_3, r_return: (
                                                    (cond_0_1_2_0_1_2_3) & (~(r_return))
                                                ),
                                                cond_0_1_2_0_1_2_3,
                                                ...,
                                                cond_0_1_2_0_1_2_3=cond_0_1_2_0_1_2_3,
                                                r_return=r_return,
                                            )
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3_4_5: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4_5 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda cond_0_0_0_1: ~(cond_0_0_0_1),
                                                cond_0_1_2_3_0_1_2_3_4_5,
                                                ...,
                                                cond_0_0_0_1=cond_0_0_0_1,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4_5,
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
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3_4_5,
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
                                                        return xp.full(
                                                            (),
                                                            0,
                                                            dtype=utils._float16(xp),
                                                            device=device,
                                                        )

                                                    cond_0_1_2_3_0_1_2_3_4_5 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3_4_5,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_0_1_2_3_4_5,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2_3 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda cond_0_1_2_0_1_2_3, r_return: (
                                                    (cond_0_1_2_0_1_2_3) & (~(r_return))
                                                ),
                                                cond_0_1_2_0_1_2_3,
                                                ...,
                                                cond_0_1_2_0_1_2_3=cond_0_1_2_0_1_2_3,
                                                r_return=r_return,
                                            )
                                        )

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_0_1_2, r_return: (
                                (cond_0_0_1_2) & (~(r_return))
                            ),
                            cond_0_0_1_2,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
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
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx: utils._cast_bool(
                    xp,
                    (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                    >= (xp.full((), 31744, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                vx=vx,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda vx: utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                & (xp.full((), 32767, dtype=xp.int32, device=device))
                            )
                            == (xp.full((), 31744, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        vx=vx,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            tmp_0_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.int32
                            ] = xp.zeros((), dtype=xp.int32, device=device)
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda vy: isodd(xp, device, vy),
                                tmp_0_0_1_2,
                                ...,
                                vy=vy,
                            )
                            if True:  # scope
                                cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda tmp_0_0_1_2: utils._cast_bool(
                                        xp,
                                        (tmp_0_0_1_2)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_0_1_2_3_4,
                                    ...,
                                    tmp_0_0_1_2=tmp_0_0_1_2,
                                )
                                if xp.any(cond_0_1_2_0_1_2_3_4):
                                    vx = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4,
                                        lambda vx: utils._view_uint16_as_float16(
                                            xp,
                                            (utils._view_float16_as_uint16(xp, vx))
                                            & (
                                                xp.full(
                                                    (),
                                                    32767,
                                                    dtype=xp.uint16,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        vx,
                                        ...,
                                        vx=vx,
                                    )

                                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda cond_0_1_0_1_2_3, r_return: (
                                        (cond_0_1_0_1_2_3) & (~(r_return))
                                    ),
                                    cond_0_1_0_1_2_3,
                                    ...,
                                    cond_0_1_0_1_2_3=cond_0_1_0_1_2_3,
                                    r_return=r_return,
                                )

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda vy: utils._cast_bool(
                                    xp,
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, vy),
                                                xp.int32,
                                            )
                                        )
                                        >> (
                                            xp.full(
                                                (), 15, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3_4_5,
                                ...,
                                vy=vy,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5):
                                vx = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda vx: utils._view_uint16_as_float16(
                                        xp,
                                        (utils._view_float16_as_uint16(xp, vx))
                                        & (
                                            xp.full(
                                                (),
                                                32768,
                                                dtype=xp.uint16,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    vx,
                                    ...,
                                    vx=vx,
                                )

                            cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda cond_0_1_0_1_2_3, r_return: (
                                    (cond_0_1_0_1_2_3) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3,
                                ...,
                                cond_0_1_0_1_2_3=cond_0_1_0_1_2_3,
                                r_return=r_return,
                            )

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1_2_3, lambda vx: vx, out, ..., vx=vx
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3,
                                    ...,
                                )

                    cond_0_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda cond_0_0_1_2_3, r_return: (
                            (cond_0_0_1_2_3) & (~(r_return))
                        ),
                        cond_0_0_1_2_3,
                        ...,
                        cond_0_0_1_2_3=cond_0_0_1_2_3,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda vx: utils._cast_bool(
                            xp,
                            (
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                & (xp.full((), 32767, dtype=xp.int32, device=device))
                            )
                            > (xp.full((), 31744, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        vx=vx,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda x: (x) + (x),
                                out,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4,
                                    ...,
                                )

                    cond_0_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda cond_0_0_1_2_3, r_return: (
                            (cond_0_0_1_2_3) & (~(r_return))
                        ),
                        cond_0_0_1_2_3,
                        ...,
                        cond_0_0_1_2_3=cond_0_0_1_2_3,
                        r_return=r_return,
                    )

                if True:  # scope
                    tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.int32] = (
                        xp.zeros((), dtype=xp.int32, device=device)
                    )
                    tmp_0_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda vy: isint(xp, device, vy),
                        tmp_0_0_1_2_3,
                        ...,
                        vy=vy,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda tmp_0_0_1_2_3: utils._cast_bool(
                                xp,
                                (tmp_0_0_1_2_3)
                                == (xp.full((), 0, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_0_1_2_3_4_5,
                            ...,
                            tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3,
                                lambda cond_0_1_0_1_2_3_4_5: cond_0_1_0_1_2_3_4_5,
                                cond_0_1_2_0_1_2_3_4_5_6,
                                ...,
                                cond_0_1_0_1_2_3_4_5=cond_0_1_0_1_2_3_4_5,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6,
                                        lambda: xp.full(
                                            (),
                                            float("nan"),
                                            dtype=utils._float16(xp),
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return xp.full(
                                                (),
                                                float("nan"),
                                                dtype=utils._float16(xp),
                                                device=device,
                                            )

                                        cond_0_1_2_0_1_2_3_4_5_6 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2_0_1_2_3_4_5_6,
                                                ...,
                                            )
                                        )

                            cond_0_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3,
                                lambda cond_0_0_1_2_3, r_return: (
                                    (cond_0_0_1_2_3) & (~(r_return))
                                ),
                                cond_0_0_1_2_3,
                                ...,
                                cond_0_0_1_2_3=cond_0_0_1_2_3,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3,
                                lambda cond_0_1_0_1_2_3_4_5: ~(cond_0_1_0_1_2_3_4_5),
                                cond_0_1_2_0_1_2_3_4_5_6_7,
                                ...,
                                cond_0_1_0_1_2_3_4_5=cond_0_1_0_1_2_3_4_5,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7):
                                if True:  # scope
                                    tmp_0_1_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.int32
                                    ] = xp.zeros((), dtype=xp.int32, device=device)
                                    tmp_0_1_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7,
                                        lambda vy: isodd(xp, device, vy),
                                        tmp_0_1_0_1_2,
                                        ...,
                                        vy=vy,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3_4_5_6: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4_5_6 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5_6_7,
                                                lambda tmp_0_1_0_1_2: utils._cast_bool(
                                                    xp,
                                                    (tmp_0_1_0_1_2)
                                                    != (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3_0_1_2_3_4_5_6,
                                                ...,
                                                tmp_0_1_0_1_2=tmp_0_1_0_1_2,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4_5_6):
                                            sign = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4_5_6,
                                                lambda: xp.full(
                                                    (),
                                                    9223372036854775808,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                ),
                                                sign,
                                                ...,
                                            )

                                        cond_0_1_2_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
                                            lambda cond_0_1_2_0_1_2_3_4_5_6_7, r_return: (
                                                (cond_0_1_2_0_1_2_3_4_5_6_7)
                                                & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4_5_6_7=cond_0_1_2_0_1_2_3_4_5_6_7,
                                            r_return=r_return,
                                        )

                            cond_0_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3,
                                lambda cond_0_0_1_2_3, r_return: (
                                    (cond_0_0_1_2_3) & (~(r_return))
                                ),
                                cond_0_0_1_2_3,
                                ...,
                                cond_0_0_1_2_3=cond_0_0_1_2_3,
                                r_return=r_return,
                            )

                vx = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda vx: utils._view_uint16_as_float16(
                        xp,
                        (utils._view_float16_as_uint16(xp, vx))
                        & (xp.full((), 32767, dtype=xp.uint16, device=device)),
                    ),
                    vx,
                    ...,
                    vx=vx,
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
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 7316, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 12732, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda: xp.full(
                            (), 0.3794, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.3794, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4,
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
            cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 21371, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 9663, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda: xp.full(
                            (), 1.097, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 1.097, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5,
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
            cond_0_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 30059, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 4398, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6,
                        lambda: xp.full(
                            (), 1.007, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 1.007, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5_6,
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
            cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 3382, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 8982, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7,
                        lambda: xp.full(
                            (), 0.8945, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.8945, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5_6_7,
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
            cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 10043, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 14515, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8,
                        lambda: xp.full(
                            (), 0.12305, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.12305, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5_6_7_8,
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
            cond_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 12987, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 16962, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9,
                        lambda: xp.full(
                            (), 0.00761, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.00761, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5_6_7_8_9,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 19783, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 40287, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10,
                        lambda: xp.full(
                            (), 0.9844, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.9844, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5_6_7_8_9_10,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 11815, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 49415, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full(
                            (), 360.5, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 360.5, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 5323, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 48710, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        lambda: xp.full(
                            (), 39650, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 39650, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                ...,
                            )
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 31423, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 36037, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                        lambda: xp.full(
                            (), 0.997, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.997, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                ...,
                            )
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 25868, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 39917, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        lambda: xp.full(
                            (), 0.9727, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.9727, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                ...,
                            )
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: (
                    (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vx), xp.int32))
                            == (xp.full((), 10656, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.astype(utils._view_float16_as_uint16(xp, vy), xp.int32))
                            == (xp.full((), 46543, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                ...,
                vx=vx,
                vy=vy,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        lambda: xp.full(
                            (), 3.11, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 3.11, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                ...,
                            )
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda vx, vy: (
                        (
                            utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                == (xp.full((), 6121, dtype=xp.int32, device=device)),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                == (xp.full((), 45519, dtype=xp.int32, device=device)),
                            )
                        )
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    ...,
                    vx=vx,
                    vy=vy,
                )
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                        lambda: xp.full(
                            (), 3.11, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 3.11, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                                ...,
                            )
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
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda vx, vy: (
                        (
                            utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vx), xp.int32
                                    )
                                )
                                == (xp.full((), 22920, dtype=xp.int32, device=device)),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (
                                    xp.astype(
                                        utils._view_float16_as_uint16(xp, vy), xp.int32
                                    )
                                )
                                == (xp.full((), 37955, dtype=xp.int32, device=device)),
                            )
                        )
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                    ...,
                    vx=vx,
                    vy=vy,
                )
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                        lambda: xp.full(
                            (), 0.9946, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (), 0.9946, dtype=utils._float16(xp), device=device
                            )

                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                            utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                                ...,
                            )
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

        isex: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        if True:  # scope
            tmp_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                (), dtype=xp.uint64, device=device
            )
            tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda vx, vy: is_exact(xp, device, vx, vy),
                tmp_0_0_1_2_3_4,
                ...,
                vx=vx,
                vy=vy,
            )
            isex = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_0_1_2_3_4: tmp_0_0_1_2_3_4,
                isex,
                ...,
                tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
            )

        ret: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18 = (
                utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda isex: utils._cast_bool(
                        xp, (isex) > (xp.full((), 255, dtype=xp.uint64, device=device))
                    ),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                    ...,
                    isex=isex,
                )
            )
            if True:  # scope
                cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: (
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18
                    ),
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6):
                    ret = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda isex: utils._view_uint64_as_float64(xp, isex),
                        ret,
                        ...,
                        isex=isex,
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
                cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: (
                        ~(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18)
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                    if True:  # scope
                        cond_0_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5_6_7,
                            lambda isex: utils._cast_bool(
                                xp,
                                (isex)
                                != (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_0_0_1_2,
                            ...,
                            isex=isex,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7,
                                lambda cond_0_0_0_1_2: cond_0_0_0_1_2,
                                cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                ...,
                                cond_0_0_0_1_2=cond_0_0_0_1_2,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7_8):
                                if True:  # scope
                                    tmp_0_1_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda vy: xp.astype(vy, xp.float64),
                                        tmp_0_1_0_1_2_3,
                                        ...,
                                        vy=vy,
                                    )
                                    tmp_0_0_1_2_3_4_5: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda tmp_0_0_1_2_3_4_5, tmp_0_1_0_1_2_3: (
                                            exp_in_pow(
                                                xp,
                                                device,
                                                (tmp_0_0_1_2_3_4_5) * (tmp_0_1_0_1_2_3),
                                            )
                                        ),
                                        tmp_0_0_1_2_3_4_5,
                                        ...,
                                        tmp_0_0_1_2_3_4_5=tmp_0_0_1_2_3_4_5,
                                        tmp_0_1_0_1_2_3=tmp_0_1_0_1_2_3,
                                    )
                                    ret = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda tmp_0_0_1_2_3_4_5: tmp_0_0_1_2_3_4_5,
                                        ret,
                                        ...,
                                        tmp_0_0_1_2_3_4_5=tmp_0_0_1_2_3_4_5,
                                    )

                                test_exact1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    tmp_0_1_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda vx, isex: fast_pow(
                                            xp,
                                            device,
                                            xp.astype(vx, xp.float64),
                                            (isex)
                                            >> (
                                                xp.full(
                                                    (),
                                                    4,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        tmp_0_1_0_1_2_3_4,
                                        ...,
                                        vx=vx,
                                        isex=isex,
                                    )
                                    test_exact1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda tmp_0_1_0_1_2_3_4: tmp_0_1_0_1_2_3_4,
                                        test_exact1,
                                        ...,
                                        tmp_0_1_0_1_2_3_4=tmp_0_1_0_1_2_3_4,
                                    )

                                test_exact2: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                test_exact2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                    lambda ret: utils._view_uint64_as_float64(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, ret))
                                            + (
                                                xp.full(
                                                    (),
                                                    1099511627776,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (),
                                                18446741874686296064,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    test_exact2,
                                    ...,
                                    ret=ret,
                                )
                                if True:  # scope
                                    tmp_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda test_exact2, isex: fast_pow(
                                            xp,
                                            device,
                                            test_exact2,
                                            (isex)
                                            & (
                                                xp.full(
                                                    (),
                                                    15,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        tmp_0_1_2_3_4,
                                        ...,
                                        test_exact2=test_exact2,
                                        isex=isex,
                                    )
                                    test_exact2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                                        test_exact2,
                                        ...,
                                        tmp_0_1_2_3_4=tmp_0_1_2_3_4,
                                    )

                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3_4_5_6_7 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            lambda test_exact1, test_exact2: (
                                                utils._cast_bool(
                                                    xp,
                                                    (
                                                        utils._view_float64_as_uint64(
                                                            xp, test_exact1
                                                        )
                                                    )
                                                    == (
                                                        utils._view_float64_as_uint64(
                                                            xp, test_exact2
                                                        )
                                                    ),
                                                )
                                            ),
                                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                                            ...,
                                            test_exact1=test_exact1,
                                            test_exact2=test_exact2,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5_6_7):
                                        ret = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                                            lambda ret: utils._view_uint64_as_float64(
                                                xp,
                                                (
                                                    (
                                                        utils._view_float64_as_uint64(
                                                            xp, ret
                                                        )
                                                    )
                                                    + (
                                                        xp.full(
                                                            (),
                                                            1099511627776,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                & (
                                                    xp.full(
                                                        (),
                                                        18446741874686296064,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            ret,
                                            ...,
                                            ret=ret,
                                        )
                                        utils._apply_where_else_fill_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                                            lambda flag: set_flag(xp, device, flag),
                                            0,
                                            ...,
                                            flag=flag,
                                        )

                                    cond_0_1_2_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda cond_0_1_2_0_1_2_3_4_5_6_7_8, r_return: (
                                            (cond_0_1_2_0_1_2_3_4_5_6_7_8)
                                            & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        ...,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8=cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        r_return=r_return,
                                    )

                            cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7,
                                lambda cond_0_1_0_1_2_3_4_5_6_7, r_return: (
                                    (cond_0_1_0_1_2_3_4_5_6_7) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7=cond_0_1_0_1_2_3_4_5_6_7,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6_7_8_9 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7,
                                    lambda cond_0_0_0_1_2: ~(cond_0_0_0_1_2),
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                    ...,
                                    cond_0_0_0_1_2=cond_0_0_0_1_2,
                                )
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7_8_9):
                                if True:  # scope
                                    tmp_0_1_0_1_2_3_4_5: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda vy: xp.astype(vy, xp.float64),
                                        tmp_0_1_0_1_2_3_4_5,
                                        ...,
                                        vy=vy,
                                    )
                                    tmp_0_0_1_2_3_4_5_6: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_0_1_2_3_4_5_6, tmp_0_1_0_1_2_3_4_5: (
                                            exp_in_pow(
                                                xp,
                                                device,
                                                (tmp_0_0_1_2_3_4_5_6)
                                                * (tmp_0_1_0_1_2_3_4_5),
                                            )
                                        ),
                                        tmp_0_0_1_2_3_4_5_6,
                                        ...,
                                        tmp_0_0_1_2_3_4_5_6=tmp_0_0_1_2_3_4_5_6,
                                        tmp_0_1_0_1_2_3_4_5=tmp_0_1_0_1_2_3_4_5,
                                    )
                                    ret = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8_9,
                                        lambda tmp_0_0_1_2_3_4_5_6: tmp_0_0_1_2_3_4_5_6,
                                        ret,
                                        ...,
                                        tmp_0_0_1_2_3_4_5_6=tmp_0_0_1_2_3_4_5_6,
                                    )

                            cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7,
                                lambda cond_0_1_0_1_2_3_4_5_6_7, r_return: (
                                    (cond_0_1_0_1_2_3_4_5_6_7) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3_4_5_6_7,
                                ...,
                                cond_0_1_0_1_2_3_4_5_6_7=cond_0_1_0_1_2_3_4_5_6_7,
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

        ret = utils._apply_where_with_out(
            xp,
            cond,
            lambda ret, sign: utils._view_uint64_as_float64(
                xp, (utils._view_float64_as_uint64(xp, ret)) + (sign)
            ),
            ret,
            ...,
            ret=ret,
            sign=sign,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda ret: xp.astype(ret, utils._float16(xp)),
                out,
                ...,
                ret=ret,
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
