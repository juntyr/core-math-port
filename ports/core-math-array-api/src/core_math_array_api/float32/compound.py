# Correctly-rounded compound function for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/b9ba9cb981822af418b95611d8e2d02d09edbb9c/src/binary32/compound/compoundf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

inv: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[46]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.40625, dtype=xp.float64, device=device),
            xp.full((), 1.375, dtype=xp.float64, device=device),
            xp.full((), 1.34375, dtype=xp.float64, device=device),
            xp.full((), 1.3125, dtype=xp.float64, device=device),
            xp.full((), 1.296875, dtype=xp.float64, device=device),
            xp.full((), 1.265625, dtype=xp.float64, device=device),
            xp.full((), 1.25, dtype=xp.float64, device=device),
            xp.full((), 1.21875, dtype=xp.float64, device=device),
            xp.full((), 1.203125, dtype=xp.float64, device=device),
            xp.full((), 1.171875, dtype=xp.float64, device=device),
            xp.full((), 1.15625, dtype=xp.float64, device=device),
            xp.full((), 1.125, dtype=xp.float64, device=device),
            xp.full((), 1.109375, dtype=xp.float64, device=device),
            xp.full((), 1.09375, dtype=xp.float64, device=device),
            xp.full((), 1.078125, dtype=xp.float64, device=device),
            xp.full((), 1.0625, dtype=xp.float64, device=device),
            xp.full((), 1.046875, dtype=xp.float64, device=device),
            xp.full((), 1.03125, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.9765625, dtype=xp.float64, device=device),
            xp.full((), 0.9609375, dtype=xp.float64, device=device),
            xp.full((), 0.9453125, dtype=xp.float64, device=device),
            xp.full((), 0.9375, dtype=xp.float64, device=device),
            xp.full((), 0.921875, dtype=xp.float64, device=device),
            xp.full((), 0.90625, dtype=xp.float64, device=device),
            xp.full((), 0.89453125, dtype=xp.float64, device=device),
            xp.full((), 0.8828125, dtype=xp.float64, device=device),
            xp.full((), 0.87109375, dtype=xp.float64, device=device),
            xp.full((), 0.859375, dtype=xp.float64, device=device),
            xp.full((), 0.84765625, dtype=xp.float64, device=device),
            xp.full((), 0.8359375, dtype=xp.float64, device=device),
            xp.full((), 0.828125, dtype=xp.float64, device=device),
            xp.full((), 0.81640625, dtype=xp.float64, device=device),
            xp.full((), 0.8046875, dtype=xp.float64, device=device),
            xp.full((), 0.796875, dtype=xp.float64, device=device),
            xp.full((), 0.78515625, dtype=xp.float64, device=device),
            xp.full((), 0.7734375, dtype=xp.float64, device=device),
            xp.full((), 0.765625, dtype=xp.float64, device=device),
            xp.full((), 0.7578125, dtype=xp.float64, device=device),
            xp.full((), 0.75, dtype=xp.float64, device=device),
            xp.full((), 0.7421875, dtype=xp.float64, device=device),
            xp.full((), 0.73046875, dtype=xp.float64, device=device),
            xp.full((), 0.72265625, dtype=xp.float64, device=device),
            xp.full((), 0.71484375, dtype=xp.float64, device=device),
            xp.full((), 0.70703125, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
log2inv: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[46], typing.Literal[2]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), -0.4918530963296747, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010820682119194486,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.45943161863729726, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000038053583859449705,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.42626475470209796, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000019932012137193316,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.3923174227787603, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000016328502208352762,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.37503943134692475, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001099000777384843,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.33985000288462475, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000020897960245560436,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.32192809488736235, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000003717019964142682,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.28540221886224837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002726283638197372,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.2667865406949014, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001148454798555715,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.22881869049588088, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005967894054218645,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.20945336562894978, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001747801539116594,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.16992500144231237, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010448980122780218,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.14974711950468206, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000033957331682262494,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.12928301694496647, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001147571414337692,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.10852445677816905, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000054046572138033075,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.0874628412503394, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006765321226991275,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.06608919045777244, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004130247852756734,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.044394119358453436, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000013338680039226223,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.034215715337912955, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000011151059892428047,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.057485494660760125, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000011745696149950948,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08113676272540549, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000007610716771889941,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09310940439148147, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005596192057804377,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11735695063815874, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000545905252946375,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14201900487242788, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004898294009682521,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16079621190305607, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007518564749957147,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1798210375848123, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007144809625324702,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19910010007969528, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013263604826229526,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2186402864753404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000007522378350087652,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2384487675555207, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000716757233710703,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.25853301359885306, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000043007535189465375,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2720795454368008, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002476475356878588,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.29264086791911725, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000003485682515565736,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.31349947281678164, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000024630201066282264,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3275746580285044, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026214744450027748,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.34894830882107136, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000232325257219613,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.37064337992039037, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010829515961374715,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.38529015588479176, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000022208024293925304,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4000871578128723, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000024103897311490816,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4150374992788438, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005224490061390109,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.43014439166905216, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000003494516357745965,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4531055401123633, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000021370790227232135,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.46861853948368787, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000002119503535530862,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4843001617159575, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000019794762178834054,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5001541129167947, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004028869598543938,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)
exp2_T: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[33]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -0.5, dtype=xp.float64, device=device),
            xp.full((), -0.46875, dtype=xp.float64, device=device),
            xp.full((), -0.4375, dtype=xp.float64, device=device),
            xp.full((), -0.40625, dtype=xp.float64, device=device),
            xp.full((), -0.375, dtype=xp.float64, device=device),
            xp.full((), -0.34375, dtype=xp.float64, device=device),
            xp.full((), -0.3125, dtype=xp.float64, device=device),
            xp.full((), -0.28125, dtype=xp.float64, device=device),
            xp.full((), -0.25, dtype=xp.float64, device=device),
            xp.full((), -0.21875, dtype=xp.float64, device=device),
            xp.full((), -0.1875, dtype=xp.float64, device=device),
            xp.full((), -0.15625, dtype=xp.float64, device=device),
            xp.full((), -0.125, dtype=xp.float64, device=device),
            xp.full((), -0.09375, dtype=xp.float64, device=device),
            xp.full((), -0.0625, dtype=xp.float64, device=device),
            xp.full((), -0.03125, dtype=xp.float64, device=device),
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), 0.03125, dtype=xp.float64, device=device),
            xp.full((), 0.0625, dtype=xp.float64, device=device),
            xp.full((), 0.09375, dtype=xp.float64, device=device),
            xp.full((), 0.125, dtype=xp.float64, device=device),
            xp.full((), 0.15625, dtype=xp.float64, device=device),
            xp.full((), 0.1875, dtype=xp.float64, device=device),
            xp.full((), 0.21875, dtype=xp.float64, device=device),
            xp.full((), 0.25, dtype=xp.float64, device=device),
            xp.full((), 0.28125, dtype=xp.float64, device=device),
            xp.full((), 0.3125, dtype=xp.float64, device=device),
            xp.full((), 0.34375, dtype=xp.float64, device=device),
            xp.full((), 0.375, dtype=xp.float64, device=device),
            xp.full((), 0.40625, dtype=xp.float64, device=device),
            xp.full((), 0.4375, dtype=xp.float64, device=device),
            xp.full((), 0.46875, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
exp2_U: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[33], typing.Literal[2]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.7071067811865476, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004833646656726457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7225904034885233, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000015118790674969937,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7384130729697497, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001741997278446398,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7545822137967114, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005082276638771475,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7711054127039704, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000039749174048488104,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7879904225539432, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005068458235639152,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8052451659746271, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012353596284898944,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8228777390769825, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005062839956837386,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8408964152537145, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004099505010290748,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.859309649061239, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009256902091315555,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8781260801866497, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014800703477244367,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8973545375015536, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009113729213956043,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9170040432046712, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000016415536121228136,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.93708381705515, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003061381706502071,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9576032806985737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000053099730280979813,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9785720620877001, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004480383895518334,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005109225028973444,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008551889705537965,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007899853966841582,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003046782079812471,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000010410278456845571,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008912812676025408,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000038292048369240935,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003982015231465646,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007712630692681488,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004658027591836937,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000002667932131342186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000025382502794888315,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000028587312100388614,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000770094837980299,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000006770511658794786,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000009667293313452913,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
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


def is_signalingf[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    u: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    u = x
    u = utils._view_uint32_as_float32(
        xp,
        (utils._view_float32_as_uint32(xp, u))
        ^ (xp.full((), 4194304, dtype=xp.uint32, device=device)),
    )
    if True:  # scope
        out = xp.astype(
            utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, u))
                    & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
                )
                > (xp.full((), 2143289344, dtype=xp.uint32, device=device)),
            ),
            xp.uint32,
        )
        return out

    return out


def isint[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    wy: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    wy = y
    ey: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, wy))
                >> (xp.full((), 23, dtype=xp.uint32, device=device))
            )
            & (xp.full((), 255, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 127, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full((), 9, dtype=xp.int32, device=device))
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
                lambda ey: utils._cast_bool(
                    xp, (ey) >= (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                ey=ey,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda s: utils._cast_bool(
                            xp, (s) >= (xp.full((), 32, dtype=xp.int32, device=device))
                        ),
                        cond_0_1,
                        ...,
                        s=s,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full((), 1, dtype=xp.int32, device=device),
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
                        lambda wy, s: xp.astype(
                            utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float32_as_uint32(xp, wy))
                                    << (xp.astype(s, xp.uint32))
                                )
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            ),
                            xp.uint32,
                        ),
                        out,
                        ...,
                        wy=wy,
                        s=s,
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
                lambda wy: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, wy))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                wy=wy,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full((), 1, dtype=xp.int32, device=device),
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
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), 0, dtype=xp.int32, device=device),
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


def fast_two_sum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    s: list[utils.ShapedArray[Shape, Device, utils.float64]],
    t: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    s[0] = (a) + (b)
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e = (s[0]) - (a)
    t[0] = (b) - (e)


def a_mul[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    hi[0] = (a) * (b)
    lo[0] = utils.mul_add_float64(xp, a, b, -(hi[0]))


def s_mul[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    bh: utils.ShapedArray[Shape, Device, utils.float64],
    bl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = xp.asarray(a, copy=True)
    bh = xp.asarray(bh, copy=True)
    bl = xp.asarray(bl, copy=True)
    a_mul(xp, device, hi, lo, a, bh)
    lo[0] = utils.mul_add_float64(xp, a, bl, lo[0])


def d_mul[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    ah: utils.ShapedArray[Shape, Device, utils.float64],
    al: utils.ShapedArray[Shape, Device, utils.float64],
    bh: utils.ShapedArray[Shape, Device, utils.float64],
    bl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    ah = xp.asarray(ah, copy=True)
    al = xp.asarray(al, copy=True)
    bh = xp.asarray(bh, copy=True)
    bl = xp.asarray(bl, copy=True)
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        lo_s: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_s = [s]
        a_mul(xp, device, hi, lo_s, ah, bh)
        s = lo_s[0]

    t = utils.mul_add_float64(xp, al, bh, s)
    lo[0] = utils.mul_add_float64(xp, ah, bl, t)


def p1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    z = xp.asarray(z, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    P: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    P = xp.stack(
        [
            xp.full((), 0, dtype=xp.float64, device=device),
            xp.full((), 1.4426950408889634, dtype=xp.float64, device=device),
            xp.full((), -0.721347520444768, dtype=xp.float64, device=device),
            xp.full((), 0.4808983469640691, dtype=xp.float64, device=device),
            xp.full((), -0.36067375082452474, dtype=xp.float64, device=device),
            xp.full((), 0.28853899226737745, dtype=xp.float64, device=device),
            xp.full((), -0.24052620964966426, dtype=xp.float64, device=device),
            xp.full((), 0.2061866781489112, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    c5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c5 = utils.mul_add_float64(
        xp, utils._index_flat(xp, P, 6), z, utils._index_flat(xp, P, 5)
    )
    c3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c3 = utils.mul_add_float64(
        xp, utils._index_flat(xp, P, 4), z, utils._index_flat(xp, P, 3)
    )
    c1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c1 = utils.mul_add_float64(
        xp, utils._index_flat(xp, P, 2), z, utils._index_flat(xp, P, 1)
    )
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    c5 = utils.mul_add_float64(xp, utils._index_flat(xp, P, 7), z2, c5)
    c1 = utils.mul_add_float64(xp, c3, z2, c1)
    c1 = utils.mul_add_float64(xp, c5, z4, c1)
    if True:  # scope
        out = (z) * (c1)
        return out

    return out


def p2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    zh: utils.ShapedArray[Shape, Device, utils.float64],
    zl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    zh = xp.asarray(zh, copy=True)
    zl = xp.asarray(zl, copy=True)
    P2: utils.ShapedArray[tuple[typing.Literal[18]], Device, utils.float64]
    P2 = xp.stack(
        [
            xp.full((), 1.4426950408889634, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000020355273740931317, dtype=xp.float64, device=device
            ),
            xp.full((), -0.7213475204444817, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000010177636800051583,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.4808983469629878, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000025288808125554186, dtype=xp.float64, device=device
            ),
            xp.full((), -0.36067376022224085, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000005096856780843964,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.28853900817779266, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000026289836446187457, dtype=xp.float64, device=device
            ),
            xp.full((), -0.24044917348149364, dtype=xp.float64, device=device),
            xp.full((), 0.20609929155556583, dtype=xp.float64, device=device),
            xp.full((), -0.180336880114796, dtype=xp.float64, device=device),
            xp.full((), 0.16029944899207862, dtype=xp.float64, device=device),
            xp.full((), -0.14426947904986057, dtype=xp.float64, device=device),
            xp.full((), 0.13115406763151405, dtype=xp.float64, device=device),
            xp.full((), -0.12030649210107214, dtype=xp.float64, device=device),
            xp.full((), 0.11105797113583867, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h[0] = utils._index_flat(xp, P2, 17)
    if True:  # scope
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = xp.full((), 12, dtype=xp.int32, device=device)
        if True:  # scope
            r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                (), dtype=xp.bool, device=device
            )
            r_break = xp.full((), False, dtype=xp.bool, device=device)
            while True:
                if True:  # scope
                    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond = utils._cast_bool(
                        xp, (i) < (xp.full((), 7, dtype=xp.int32, device=device))
                    )
                    if xp.any(cond):
                        if True:  # scope
                            r_break = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_break,
                                ...,
                            )
                            if xp.all(r_break):
                                break

                            cond = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond,
                                ...,
                            )

                h[0] = utils.mul_add_float64(
                    xp,
                    h[0],
                    zh,
                    utils._index_flat(
                        xp,
                        P2,
                        xp.astype(
                            (xp.full((), 4, dtype=xp.int32, device=device)) + (i),
                            xp.uint64,
                        ),
                    ),
                )
                i = (i) - (xp.full((), 1, dtype=xp.int32, device=device))
                if xp.all(r_break):
                    break

    s_mul(xp, device, h, l, h[0], zh, zl)
    if True:  # scope
        t_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t = [t]
        fast_two_sum(xp, device, h, t_t, utils._index_flat(xp, P2, 10), h[0])
        t = t_t[0]

    l[0] = (l[0]) + (t)
    d_mul(xp, device, h, l, h[0], l[0], zh, zl)
    if True:  # scope
        t_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0 = [t]
        fast_two_sum(xp, device, h, t_t_0, utils._index_flat(xp, P2, 8), h[0])
        t = t_t_0[0]

    l[0] = (l[0]) + ((t) + (utils._index_flat(xp, P2, 9)))
    d_mul(xp, device, h, l, h[0], l[0], zh, zl)
    if True:  # scope
        t_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0_1 = [t]
        fast_two_sum(xp, device, h, t_t_0_1, utils._index_flat(xp, P2, 6), h[0])
        t = t_t_0_1[0]

    l[0] = (l[0]) + ((t) + (utils._index_flat(xp, P2, 7)))
    d_mul(xp, device, h, l, h[0], l[0], zh, zl)
    if True:  # scope
        t_t_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0_0 = [t]
        fast_two_sum(xp, device, h, t_t_0_0, utils._index_flat(xp, P2, 4), h[0])
        t = t_t_0_0[0]

    l[0] = (l[0]) + ((t) + (utils._index_flat(xp, P2, 5)))
    d_mul(xp, device, h, l, h[0], l[0], zh, zl)
    if True:  # scope
        t_t_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0_1_2 = [t]
        fast_two_sum(xp, device, h, t_t_0_1_2, utils._index_flat(xp, P2, 2), h[0])
        t = t_t_0_1_2[0]

    l[0] = (l[0]) + ((t) + (utils._index_flat(xp, P2, 3)))
    d_mul(xp, device, h, l, h[0], l[0], zh, zl)
    if True:  # scope
        t_t_0_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0_0_1 = [t]
        fast_two_sum(xp, device, h, t_t_0_0_1, utils._index_flat(xp, P2, 0), h[0])
        t = t_t_0_0_1[0]

    l[0] = (l[0]) + ((t) + (utils._index_flat(xp, P2, 1)))
    d_mul(xp, device, h, l, h[0], l[0], zh, zl)


def q1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    z = xp.asarray(z, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Q: utils.ShapedArray[tuple[typing.Literal[5]], Device, utils.float64]
    Q = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.6931471805351095, dtype=xp.float64, device=device),
            xp.full((), 0.24022650695393627, dtype=xp.float64, device=device),
            xp.full((), 0.055504515574106836, dtype=xp.float64, device=device),
            xp.full((), 0.009618187397453178, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    c3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c3 = utils.mul_add_float64(
        xp, utils._index_flat(xp, Q, 4), z, utils._index_flat(xp, Q, 3)
    )
    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c0 = utils.mul_add_float64(
        xp, utils._index_flat(xp, Q, 1), z, utils._index_flat(xp, Q, 0)
    )
    c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2 = utils.mul_add_float64(xp, c3, z, utils._index_flat(xp, Q, 2))
    if True:  # scope
        out = utils.mul_add_float64(xp, c2, z2, c0)
        return out

    return out


def q2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    qh: list[utils.ShapedArray[Shape, Device, utils.float64]],
    ql: list[utils.ShapedArray[Shape, Device, utils.float64]],
    h: utils.ShapedArray[Shape, Device, utils.float64],
    l: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    h = xp.asarray(h, copy=True)
    l = xp.asarray(l, copy=True)
    Q2: utils.ShapedArray[tuple[typing.Literal[12]], Device, utils.float64]
    Q2 = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000023190455425771328, dtype=xp.float64, device=device
            ),
            xp.full((), 0.24022650695910072, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000009493917425934395,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.05550410866482158, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.0000000000000000024715450854778426,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.009618129107628477, dtype=xp.float64, device=device),
            xp.full((), 0.0013333558146326069, dtype=xp.float64, device=device),
            xp.full((), 0.00015403530393530196, dtype=xp.float64, device=device),
            xp.full((), 0.000015252789714172188, dtype=xp.float64, device=device),
            xp.full((), 0.000001321548082021043, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h2 = (h) * (h)
    c7: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c7 = utils.mul_add_float64(
        xp, utils._index_flat(xp, Q2, 11), h, utils._index_flat(xp, Q2, 10)
    )
    c5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c5 = utils.mul_add_float64(
        xp, utils._index_flat(xp, Q2, 9), h, utils._index_flat(xp, Q2, 8)
    )
    c5 = utils.mul_add_float64(xp, c7, h2, c5)
    qh[0] = (c5) * (h)
    fast_two_sum(xp, device, qh, ql, utils._index_flat(xp, Q2, 7), qh[0])
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d_mul(xp, device, qh, ql, qh[0], ql[0], h, l)
    if True:  # scope
        t_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t = [t]
        fast_two_sum(xp, device, qh, t_t, utils._index_flat(xp, Q2, 5), qh[0])
        t = t_t[0]

    ql[0] = (ql[0]) + ((t) + (utils._index_flat(xp, Q2, 6)))
    d_mul(xp, device, qh, ql, qh[0], ql[0], h, l)
    if True:  # scope
        t_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0 = [t]
        fast_two_sum(xp, device, qh, t_t_0, utils._index_flat(xp, Q2, 3), qh[0])
        t = t_t_0[0]

    ql[0] = (ql[0]) + ((t) + (utils._index_flat(xp, Q2, 4)))
    d_mul(xp, device, qh, ql, qh[0], ql[0], h, l)
    if True:  # scope
        t_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0_1 = [t]
        fast_two_sum(xp, device, qh, t_t_0_1, utils._index_flat(xp, Q2, 1), qh[0])
        t = t_t_0_1[0]

    ql[0] = (ql[0]) + ((t) + (utils._index_flat(xp, Q2, 2)))
    d_mul(xp, device, qh, ql, qh[0], ql[0], h, l)
    if True:  # scope
        t_t_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t_0_0 = [t]
        fast_two_sum(xp, device, qh, t_t_0_0, utils._index_flat(xp, Q2, 0), qh[0])
        t = t_t_0_0[0]

    ql[0] = (ql[0]) + (t)


def _log2p1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    u = (xp.full((), 1, dtype=xp.float64, device=device)) + (x)
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = u
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m = (utils._view_float64_as_uint64(xp, v)) & (
        xp.full((), 4503599627370495, dtype=xp.uint64, device=device)
    )
    e: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    e = xp.astype(
        (
            (
                (utils._view_float64_as_uint64(xp, v))
                >> (xp.full((), 52, dtype=xp.uint64, device=device))
            )
            - (xp.full((), 1023, dtype=xp.uint64, device=device))
        )
        + (
            xp.astype(
                utils._cast_bool(
                    xp,
                    (m)
                    >= (xp.full((), 1865452045155277, dtype=xp.uint64, device=device)),
                ),
                xp.uint64,
            )
        ),
        xp.int64,
    )
    v = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, v))
        - (
            xp.astype(
                (e) * (xp.full((), 4503599627370496, dtype=xp.int64, device=device)),
                xp.uint64,
            )
        ),
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = v
    v = (v) + (xp.full((), 2, dtype=xp.float64, device=device))
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, v))
            >> (xp.full((), 45, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 131117, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = utils._index_flat(
        xp, utils.Constant.eval(xp, device, inv), xp.astype(i, xp.uint64)
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = utils.mul_add_float64(
        xp, r, t, xp.full((), -1, dtype=xp.float64, device=device)
    )
    p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = p1(xp, device, z)
        p = tmp

    if True:  # scope
        out = (xp.astype(e, xp.float64)) + (
            (
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, log2inv),
                        xp.astype(i, xp.uint64),
                    ),
                    0,
                )
            )
            + (p)
        )
        return out

    return out


def exp2_1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    t: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    t = xp.asarray(t, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    k = xp.round(t)
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = (t) - (k)
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = (xp.full((), 3.015625, dtype=xp.float64, device=device)) + (r)
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, v))
            >> (xp.full((), 46, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 65552, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    r = (r) - (
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, exp2_T), xp.astype(i, xp.uint64)
        )
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = utils._index_flat(
            xp,
            utils._index_flat(
                xp, utils.Constant.eval(xp, device, exp2_U), xp.astype(i, xp.uint64)
            ),
            0,
        )
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp_0 = q1(xp, device, r)
        v = (tmp) * (tmp_0)

    err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    err = xp.full((), 0.0000000000005062616992290714, dtype=xp.float64, device=device)
    v = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, v))
        + (
            xp.astype(
                (xp.astype(k, xp.int64))
                * (xp.full((), 4503599627370496, dtype=xp.int64, device=device)),
                xp.uint64,
            )
        ),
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
                    (v)
                    < (
                        xp.full(
                            (),
                            0.00000000000000000000000000000000000001175494350822881,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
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
                        lambda: xp.full((), -1, dtype=xp.float32, device=device),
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

        err = utils._apply_where_with_out(
            xp,
            cond,
            lambda err, k: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, err))
                + (
                    xp.astype(
                        (xp.astype(k, xp.int64))
                        * (
                            xp.full((), 4503599627370496, dtype=xp.int64, device=device)
                        ),
                        xp.uint64,
                    )
                ),
            ),
            err,
            ...,
            err=err,
            k=k,
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond,
            lambda v, err: xp.astype((v) - (err), xp.float32),
            lb,
            ...,
            v=v,
            err=err,
        )
        rb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        rb = utils._apply_where_with_out(
            xp,
            cond,
            lambda v, err: xp.astype((v) + (err), xp.float32),
            rb,
            ...,
            v=v,
            err=err,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb, rb: utils._cast_bool(xp, (lb) != (rb)),
                cond_0_0,
                ...,
                lb=lb,
                rb=rb,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full((), -1, dtype=xp.float32, device=device),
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
            out = utils._apply_where_with_out(xp, cond, lambda lb: lb, out, ..., lb=lb)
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


def is_exact_or_midpoint[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
    midpoint: list[utils.ShapedArray[Shape, Device, utils.int32]],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = x
    w: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    w = y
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
                lambda v, w: (
                    (
                        utils._cast_bool(
                            xp,
                            (
                                (utils._view_float32_as_uint32(xp, v))
                                << (xp.full((), 1, dtype=xp.uint32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (
                                (utils._view_float32_as_uint32(xp, w))
                                << (xp.full((), 16, dtype=xp.uint32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                v=v,
                w=w,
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
                lambda v: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float32_as_uint32(xp, v))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                v=v,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full((), 1, dtype=xp.int32, device=device),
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

        e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        e = utils._apply_where_with_out(
            xp,
            cond,
            lambda v: xp.astype(
                (
                    (
                        (utils._view_float32_as_uint32(xp, v))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full((), 24, dtype=xp.uint32, device=device))
                )
                - (xp.full((), 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            e,
            ...,
            v=v,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda e: (
                    (
                        utils._cast_bool(
                            xp, (e) < (xp.full((), -76, dtype=xp.int32, device=device))
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp, (xp.full((), 30, dtype=xp.int32, device=device)) < (e)
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                e=e,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda: xp.full((), 0, dtype=xp.int32, device=device),
                        out,
                        ...,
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

        vd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        vd = utils._apply_where_with_out(
            xp,
            cond,
            lambda x: (
                (xp.full((), 1, dtype=xp.float64, device=device))
                + (xp.astype(x, xp.float64))
            ),
            vd,
            ...,
            x=x,
        )
        e = utils._apply_where_with_out(
            xp,
            cond,
            lambda vd: xp.astype(
                (
                    (
                        (utils._view_float64_as_uint64(xp, vd))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    >> (xp.full((), 53, dtype=xp.uint64, device=device))
                )
                - (xp.full((), 1075, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            e,
            ...,
            vd=vd,
        )
        xmax: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.uint64]
        xmax = xp.stack(
            [
                xp.full((), 0, dtype=xp.uint64, device=device),
                xp.full((), 16777215, dtype=xp.uint64, device=device),
                xp.full((), 5791, dtype=xp.uint64, device=device),
                xp.full((), 321, dtype=xp.uint64, device=device),
                xp.full((), 75, dtype=xp.uint64, device=device),
                xp.full((), 31, dtype=xp.uint64, device=device),
                xp.full((), 17, dtype=xp.uint64, device=device),
                xp.full((), 11, dtype=xp.uint64, device=device),
                xp.full((), 7, dtype=xp.uint64, device=device),
                xp.full((), 5, dtype=xp.uint64, device=device),
                xp.full((), 5, dtype=xp.uint64, device=device),
                xp.full((), 3, dtype=xp.uint64, device=device),
                xp.full((), 3, dtype=xp.uint64, device=device),
                xp.full((), 3, dtype=xp.uint64, device=device),
                xp.full((), 3, dtype=xp.uint64, device=device),
                xp.full((), 3, dtype=xp.uint64, device=device),
            ],
            axis=0,
        )
        if True:  # scope
            tmp: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            tmp = utils._apply_where_with_out(
                xp,
                cond,
                lambda y: utils._cast_bool(
                    xp, (y) >= (xp.full((), 0, dtype=xp.float32, device=device))
                ),
                tmp,
                ...,
                y=y,
            )
            tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            tmp_0 = utils._apply_where_with_out(
                xp, cond, lambda y: isint(xp, device, y), tmp_0, ..., y=y
            )
            if True:  # scope
                cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda tmp, tmp_0: (
                        (tmp)
                        & (
                            utils._cast_bool(
                                xp,
                                (tmp_0)
                                != (xp.full((), 0, dtype=xp.int32, device=device)),
                            )
                        )
                    ),
                    cond_0_0_1_2,
                    ...,
                    tmp=tmp,
                    tmp_0=tmp_0,
                )
                if xp.any(cond_0_0_1_2):
                    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    m = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda vd: (
                            (utils._view_float64_as_uint64(xp, vd))
                            & (
                                xp.full(
                                    (), 4503599627370495, dtype=xp.uint64, device=device
                                )
                            )
                        ),
                        m,
                        ...,
                        vd=vd,
                    )
                    if True:  # scope
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda e: utils._cast_bool(
                                xp,
                                (e)
                                >= (xp.full((), -1074, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1,
                            ...,
                            e=e,
                        )
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda cond_0_1: cond_0_1,
                                cond_0_1_2,
                                ...,
                                cond_0_1=cond_0_1,
                            )
                            if xp.any(cond_0_1_2):
                                m = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda m: (
                                        (m)
                                        | (
                                            xp.full(
                                                (),
                                                4503599627370496,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                    ),
                                    m,
                                    ...,
                                    m=m,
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
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda cond_0_1: ~(cond_0_1),
                                cond_0_1_2_0,
                                ...,
                                cond_0_1=cond_0_1,
                            )
                            if xp.any(cond_0_1_2_0):
                                e = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda e: (
                                        (e)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int32, device=device
                                            )
                                        )
                                    ),
                                    e,
                                    ...,
                                    e=e,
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

                    t: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda m: xp.astype(
                            utils.count_trailing_zeros_uint64(xp, m), xp.int32
                        ),
                        t,
                        ...,
                        m=m,
                    )
                    m = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda m, t: (m) >> (xp.astype(t, xp.uint64)),
                        m,
                        ...,
                        m=m,
                        t=t,
                    )
                    e = utils._apply_where_with_out(
                        xp, cond_0_0_1_2, lambda e, t: (e) + (t), e, ..., e=e, t=t
                    )
                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda y: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (y)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.float32, device=device
                                            )
                                        ),
                                    )
                                )
                                | (
                                    utils._cast_bool(
                                        xp,
                                        (y)
                                        == (
                                            xp.full(
                                                (), 1, dtype=xp.float32, device=device
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_1_0,
                            ...,
                            y=y,
                        )
                        if xp.any(cond_0_1_0):
                            midpoint[0] = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda m: xp.astype(
                                    utils._cast_bool(
                                        xp,
                                        (m)
                                        > (
                                            xp.full(
                                                (),
                                                16777216,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    xp.uint32,
                                ),
                                midpoint[0],
                                ...,
                                m=m,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), 1, dtype=xp.int32, device=device
                                    ),
                                    out,
                                    ...,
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
                        cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda m: utils._cast_bool(
                                xp,
                                (m) == (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_0_1,
                            ...,
                            m=m,
                        )
                        if xp.any(cond_0_1_0_1):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda y, e: xp.astype(
                                        (
                                            utils._cast_bool(
                                                xp,
                                                (
                                                    xp.full(
                                                        (),
                                                        -149,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    )
                                                )
                                                <= ((y) * (xp.astype(e, xp.float32))),
                                            )
                                        )
                                        & (
                                            utils._cast_bool(
                                                xp,
                                                ((y) * (xp.astype(e, xp.float32)))
                                                < (
                                                    xp.full(
                                                        (),
                                                        128,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        ),
                                        xp.uint32,
                                    ),
                                    out,
                                    ...,
                                    y=y,
                                    e=e,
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
                        cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda y: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (y)
                                        < (
                                            xp.full(
                                                (), 0, dtype=xp.float32, device=device
                                            )
                                        ),
                                    )
                                )
                                | (
                                    utils._cast_bool(
                                        xp,
                                        (
                                            xp.full(
                                                (), 15, dtype=xp.float32, device=device
                                            )
                                        )
                                        < (y),
                                    )
                                )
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
                                    lambda: xp.full(
                                        (), 0, dtype=xp.int32, device=device
                                    ),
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

                    y_int: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    y_int = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda y: xp.astype(y, xp.int32),
                        y_int,
                        ...,
                        y=y,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda m, xmax, y_int: utils._cast_bool(
                                xp,
                                (m)
                                > (
                                    utils._index_flat(
                                        xp, xmax, xp.astype(y_int, xp.uint64)
                                    )
                                ),
                            ),
                            cond_0_1_0_1_2_3,
                            ...,
                            m=m,
                            xmax=xmax,
                            y_int=y_int,
                        )
                        if xp.any(cond_0_1_0_1_2_3):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.int32, device=device
                                    ),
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

                    my: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    my = utils._apply_where_with_out(
                        xp, cond_0_0_1_2, lambda m: (m) * (m), my, ..., m=m
                    )
                    if True:  # scope
                        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        i = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), 2, dtype=xp.int32, device=device),
                            i,
                            ...,
                        )
                        if True:  # scope
                            r_break: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.ones((), dtype=xp.bool, device=device)
                            )
                            r_break = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                r_break,
                                ...,
                            )
                            while True:
                                if True:  # scope
                                    cond_0_1_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_0_1_2,
                                        lambda i, y_int: utils._cast_bool(
                                            xp, (i) >= (y_int)
                                        ),
                                        cond_0_1_0_1_2_3_4,
                                        ...,
                                        i=i,
                                        y_int=y_int,
                                    )
                                    if xp.any(cond_0_1_0_1_2_3_4):
                                        if True:  # scope
                                            r_break = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_0_1_2_3_4,
                                                lambda: xp.full(
                                                    (),
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_break,
                                                ...,
                                            )
                                            if xp.all(r_break):
                                                break

                                            cond_0_1_0_1_2_3_4 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_0_1_2_3_4,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_0_1_2_3_4,
                                                    ...,
                                                )
                                            )

                                    cond_0_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_0_1_2,
                                        lambda cond_0_0_1_2, r_break: (
                                            (cond_0_0_1_2) & (~(r_break))
                                        ),
                                        cond_0_0_1_2,
                                        ...,
                                        cond_0_0_1_2=cond_0_0_1_2,
                                        r_break=r_break,
                                    )

                                my = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda my, m: (my) * (m),
                                    my,
                                    ...,
                                    my=my,
                                    m=m,
                                )
                                i = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda i: (
                                        (i)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int32, device=device
                                            )
                                        )
                                    ),
                                    i,
                                    ...,
                                    i=i,
                                )
                                if xp.all(r_break):
                                    break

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

                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda my: (
                            (xp.full((), 64, dtype=xp.int32, device=device))
                            - (
                                xp.astype(
                                    utils.count_leading_zeros_uint64(xp, my), xp.int32
                                )
                            )
                        ),
                        t,
                        ...,
                        my=my,
                    )
                    ez: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    ez = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda e, y_int, t: ((e) * (y_int)) + (t),
                        ez,
                        ...,
                        e=e,
                        y_int=y_int,
                        t=t,
                    )
                    if True:  # scope
                        cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda ez: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (ez)
                                        <= (
                                            xp.full(
                                                (), -149, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                                | (
                                    utils._cast_bool(
                                        xp,
                                        (
                                            xp.full(
                                                (), 128, dtype=xp.int32, device=device
                                            )
                                        )
                                        < (ez),
                                    )
                                )
                            ),
                            cond_0_1_0_1_2_3_4_5,
                            ...,
                            ez=ez,
                        )
                        if xp.any(cond_0_1_0_1_2_3_4_5):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.int32, device=device
                                    ),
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
                                        return out

                                    cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5,
                                        ...,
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

                    midpoint[0] = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda my: xp.astype(
                            utils._cast_bool(
                                xp,
                                (my)
                                > (
                                    xp.full(
                                        (), 16777216, dtype=xp.uint64, device=device
                                    )
                                ),
                            ),
                            xp.uint32,
                        ),
                        midpoint[0],
                        ...,
                        my=my,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda e, y_int: xp.astype(
                                utils._cast_bool(
                                    xp,
                                    ((e) * (y_int))
                                    >= (
                                        xp.full((), -149, dtype=xp.int32, device=device)
                                    ),
                                ),
                                xp.uint32,
                            ),
                            out,
                            ...,
                            e=e,
                            y_int=y_int,
                        )
                        if True:  # scope
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_0_1_2,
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

        n: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        n = utils._apply_where_with_out(
            xp,
            cond,
            lambda w: (
                (utils._view_float32_as_uint32(xp, w))
                & (xp.full((), 8388607, dtype=xp.uint32, device=device))
            ),
            n,
            ...,
            w=w,
        )
        f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        f = utils._apply_where_with_out(
            xp,
            cond,
            lambda w: xp.astype(
                (
                    (
                        (utils._view_float32_as_uint32(xp, w))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full((), 24, dtype=xp.uint32, device=device))
                )
                - (xp.full((), 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            f,
            ...,
            w=w,
        )
        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda f: utils._cast_bool(
                    xp, (f) >= (xp.full((), -149, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                f=f,
            )
            if True:  # scope
                cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3: cond_0_0_1_2_3,
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    cond_0_0_1_2_3=cond_0_0_1_2_3,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6):
                    n = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda n: (
                            (n) | (xp.full((), 8388608, dtype=xp.uint32, device=device))
                        ),
                        n,
                        ...,
                        n=n,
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
                    lambda cond_0_0_1_2_3: ~(cond_0_0_1_2_3),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_0_1_2_3=cond_0_0_1_2_3,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                    f = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7,
                        lambda f: (f) + (xp.full((), 1, dtype=xp.int32, device=device)),
                        f,
                        ...,
                        f=f,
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

        t_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        t_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda n: xp.astype(utils.count_trailing_zeros_uint32(xp, n), xp.int32),
            t_0,
            ...,
            n=n,
        )
        n = utils._apply_where_with_out(
            xp,
            cond,
            lambda n, t_0: (n) >> (xp.astype(t_0, xp.uint32)),
            n,
            ...,
            n=n,
            t_0=t_0,
        )
        f = utils._apply_where_with_out(
            xp, cond, lambda f, t_0: (f) + (t_0), f, ..., f=f, t_0=t_0
        )
        m_0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        m_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda vd: (
                (utils._view_float64_as_uint64(xp, vd))
                & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
            ),
            m_0,
            ...,
            vd=vd,
        )
        if True:  # scope
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda e: utils._cast_bool(
                    xp, (e) >= (xp.full((), -1074, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3_4,
                ...,
                e=e,
            )
            if True:  # scope
                cond_0_1_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3_4: cond_0_0_1_2_3_4,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    ...,
                    cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                    m_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8,
                        lambda m_0: (
                            (m_0)
                            | (
                                xp.full(
                                    (), 4503599627370496, dtype=xp.uint64, device=device
                                )
                            )
                        ),
                        m_0,
                        ...,
                        m_0=m_0,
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
                cond_0_1_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3_4: ~(cond_0_0_1_2_3_4),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9):
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        lambda e: (e) + (xp.full((), 1, dtype=xp.int32, device=device)),
                        e,
                        ...,
                        e=e,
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

        t_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda m_0: xp.astype(utils.count_trailing_zeros_uint64(xp, m_0), xp.int32),
            t_0,
            ...,
            m_0=m_0,
        )
        m_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda m_0, t_0: (m_0) >> (xp.astype(t_0, xp.uint64)),
            m_0,
            ...,
            m_0=m_0,
            t_0=t_0,
        )
        e = utils._apply_where_with_out(
            xp, cond, lambda e, t_0: (e) + (t_0), e, ..., e=e, t_0=t_0
        )
        if True:  # scope
            cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda y: utils._cast_bool(
                    xp, (y) < (xp.full((), 0, dtype=xp.float32, device=device))
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda m_0: utils._cast_bool(
                            xp,
                            (m_0) != (xp.full((), 1, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                        m_0=m_0,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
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
                                    return out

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

                    cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda cond_0_0_1_2_3_4_5, r_return: (
                            (cond_0_0_1_2_3_4_5) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4_5,
                        ...,
                        cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                        r_return=r_return,
                    )

                t_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda e: xp.astype(
                        utils.count_trailing_zeros_uint32(xp, xp.astype(e, xp.uint32)),
                        xp.int32,
                    ),
                    t_0,
                    ...,
                    e=e,
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda f, t_0: utils._cast_bool(xp, (-(f)) > (t_0)),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                        f=f,
                        t_0=t_0,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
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
                                    return out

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

                    cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda cond_0_0_1_2_3_4_5, r_return: (
                            (cond_0_0_1_2_3_4_5) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4_5,
                        ...,
                        cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                        r_return=r_return,
                    )

                ez_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda e: utils._cast_bool(
                            xp, (e) >= (xp.full((), 0, dtype=xp.int32, device=device))
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        ...,
                        e=e,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            ez_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda f, e, n: xp.astype(
                                    (
                                        xp.astype(
                                            xp.where(
                                                utils._cast_bool(
                                                    xp,
                                                    (f)
                                                    >= (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                -((e) << (f)),
                                                -((e) >> (-(f))),
                                            ),
                                            xp.uint32,
                                        )
                                    )
                                    * (n),
                                    xp.int32,
                                ),
                                ez_0,
                                ...,
                                f=f,
                                e=e,
                                n=n,
                            )

                        cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_0_1_2_3_4_5, r_return: (
                                (cond_0_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5,
                            ...,
                            cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                            r_return=r_return,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                                ~(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12)
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            ez_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda f, e, n: xp.astype(
                                    (
                                        xp.astype(
                                            xp.where(
                                                utils._cast_bool(
                                                    xp,
                                                    (f)
                                                    >= (
                                                        xp.full(
                                                            (),
                                                            0,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                (-(e)) << (f),
                                                (-(e)) >> (-(f)),
                                            ),
                                            xp.uint32,
                                        )
                                    )
                                    * (n),
                                    xp.int32,
                                ),
                                ez_0,
                                ...,
                                f=f,
                                e=e,
                                n=n,
                            )

                        cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda cond_0_0_1_2_3_4_5, r_return: (
                                (cond_0_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4_5,
                            ...,
                            cond_0_0_1_2_3_4_5=cond_0_0_1_2_3_4_5,
                            r_return=r_return,
                        )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5,
                        lambda ez_0: xp.astype(
                            (
                                utils._cast_bool(
                                    xp,
                                    (xp.full((), -149, dtype=xp.int32, device=device))
                                    <= (ez_0),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (ez_0)
                                    < (xp.full((), 128, dtype=xp.int32, device=device)),
                                )
                            ),
                            xp.uint32,
                        ),
                        out,
                        ...,
                        ez_0=ez_0,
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
                            return out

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
            break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                (), dtype=xp.bool, device=device
            )
            break_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                break_0,
                ...,
            )
            while True:
                if True:  # scope
                    tmp_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    tmp_0_1 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda f: utils._apply_where_else(
                            xp,
                            cond,
                            lambda f: f - 1,
                            lambda f: f,
                            ...,
                            f=(f := utils._assign_pre_increment(xp, f, cond)),
                        ),
                        tmp_0_1,
                        ...,
                        f=f,
                    )
                    if True:  # scope
                        cond_0_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda tmp_0_1: utils._cast_bool(
                                xp,
                                (tmp_0_1)
                                == (xp.full((), 0, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2_3_4_5_6,
                            ...,
                            tmp_0_1=tmp_0_1,
                        )
                        if xp.any(cond_0_0_1_2_3_4_5_6):
                            if True:  # scope
                                break_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0,
                                    ...,
                                )
                                if xp.all(break_0):
                                    break

                                cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6,
                                    ...,
                                )

                        cond = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond, break_0: (cond) & (~(break_0)),
                            cond,
                            ...,
                            cond=cond,
                            break_0=break_0,
                        )

                if True:  # scope
                    cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda e: utils._cast_bool(
                            xp,
                            ((e) & (xp.full((), 1, dtype=xp.int32, device=device)))
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_0_1_2_3_4_5_6_7,
                        ...,
                        e=e,
                    )
                    if xp.any(cond_0_0_1_2_3_4_5_6_7):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6_7,
                                    ...,
                                )
                                break_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0,
                                    ...,
                                )

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda cond, break_0: (cond) & (~(break_0)),
                        cond,
                        ...,
                        cond=cond,
                        break_0=break_0,
                    )

                e = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda e: (e) // (xp.full((), 2, dtype=xp.int32, device=device)),
                    e,
                    ...,
                    e=e,
                )
                dm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                dm = utils._apply_where_with_out(
                    xp, cond, lambda m_0: xp.astype(m_0, xp.float64), dm, ..., m_0=m_0
                )
                s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                s = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda dm: utils.round_ties_away_from_zero_float64(xp, xp.sqrt(dm)),
                    s,
                    ...,
                    dm=dm,
                )
                if True:  # scope
                    cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda s, dm: utils._cast_bool(xp, ((s) * (s)) != (dm)),
                        cond_0_0_1_2_3_4_5_6_7_8,
                        ...,
                        s=s,
                        dm=dm,
                    )
                    if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5_6_7_8,
                                    ...,
                                )
                                break_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0,
                                    ...,
                                )

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda cond, break_0: (cond) & (~(break_0)),
                        cond,
                        ...,
                        cond=cond,
                        break_0=break_0,
                    )

                m_0 = utils._apply_where_with_out(
                    xp, cond, lambda s: xp.astype(s, xp.uint64), m_0, ..., s=s
                )
                if xp.all(break_0):
                    break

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
                lambda m_0: utils._cast_bool(
                    xp, (m_0) > (xp.full((), 1, dtype=xp.uint64, device=device))
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                m_0=m_0,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = (
                        utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9,
                            lambda n: utils._cast_bool(
                                xp,
                                (xp.full((), 15, dtype=xp.uint32, device=device)) < (n),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                            ...,
                            n=n,
                        )
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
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
                                    return out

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

                    cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9,
                        lambda cond_0_0_1_2_3_4_5_6_7_8_9, r_return: (
                            (cond_0_0_1_2_3_4_5_6_7_8_9) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9,
                        ...,
                        cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                        utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5_6_7_8_9,
                            lambda m_0, xmax, n: utils._cast_bool(
                                xp,
                                (m_0)
                                > (
                                    utils._index_flat(xp, xmax, xp.astype(n, xp.uint64))
                                ),
                            ),
                            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                            ...,
                            m_0=m_0,
                            xmax=xmax,
                            n=n,
                        )
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                lambda: xp.full((), 0, dtype=xp.int32, device=device),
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
                                    return out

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

                    cond_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9,
                        lambda cond_0_0_1_2_3_4_5_6_7_8_9, r_return: (
                            (cond_0_0_1_2_3_4_5_6_7_8_9) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9,
                        ...,
                        cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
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

        my_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        my_0 = utils._apply_where_with_out(
            xp, cond, lambda m_0: xp.astype(m_0, xp.uint32), my_0, ..., m_0=m_0
        )
        n0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        n0 = utils._apply_where_with_out(xp, cond, lambda n: n, n0, ..., n=n)
        if True:  # scope
            break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                (), dtype=xp.bool, device=device
            )
            break_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                break_0_1,
                ...,
            )
            while True:
                if True:  # scope
                    tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.uint32] = (
                        xp.zeros((), dtype=xp.uint32, device=device)
                    )
                    tmp_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda n0: utils._apply_where_else(
                            xp,
                            cond,
                            lambda n0: n0 + 1,
                            lambda n0: n0,
                            ...,
                            n0=(n0 := utils._assign_pre_decrement(xp, n0, cond)),
                        ),
                        tmp_0_1_2,
                        ...,
                        n0=n0,
                    )
                    if True:  # scope
                        cond_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda tmp_0_1_2: utils._cast_bool(
                                xp,
                                (tmp_0_1_2)
                                <= (xp.full((), 1, dtype=xp.uint32, device=device)),
                            ),
                            cond_0_0_1_2_3_4_5_6_7_8_9_10,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
                        )
                        if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
                            if True:  # scope
                                break_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5_6_7_8_9_10,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0_1,
                                    ...,
                                )
                                if xp.all(break_0_1):
                                    break

                                cond_0_0_1_2_3_4_5_6_7_8_9_10 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_0_1_2_3_4_5_6_7_8_9_10,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_0_1_2_3_4_5_6_7_8_9_10,
                                        ...,
                                    )
                                )

                        cond = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond, break_0_1: (cond) & (~(break_0_1)),
                            cond,
                            ...,
                            cond=cond,
                            break_0_1=break_0_1,
                        )

                my_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda my_0, m_0: xp.astype(
                        (xp.astype(my_0, xp.uint64)) * (m_0), xp.uint32
                    ),
                    my_0,
                    ...,
                    my_0=my_0,
                    m_0=m_0,
                )
                if xp.all(break_0_1):
                    break

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        t_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda my_0: (
                (xp.full((), 32, dtype=xp.int32, device=device))
                - (xp.astype(utils.count_leading_zeros_uint32(xp, my_0), xp.int32))
            ),
            t_0,
            ...,
            my_0=my_0,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda e, n, t_0: xp.astype(
                    (
                        utils._cast_bool(
                            xp,
                            (xp.full((), -149, dtype=xp.int32, device=device))
                            <= ((e) * (xp.astype(n, xp.int32))),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (((e) * (xp.astype(n, xp.int32))) + (t_0))
                            <= (xp.full((), 128, dtype=xp.int32, device=device)),
                        )
                    ),
                    xp.uint32,
                ),
                out,
                ...,
                e=e,
                n=n,
                t_0=t_0,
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


def exp2_2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: utils.ShapedArray[Shape, Device, utils.float64],
    l: utils.ShapedArray[Shape, Device, utils.float64],
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
    exact: utils.ShapedArray[Shape, Device, utils.int32],
    flag: utils.floating_exception,
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    h = xp.asarray(h, copy=True)
    l = xp.asarray(l, copy=True)
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    exact = xp.asarray(exact, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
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
                lambda y: utils._cast_bool(
                    xp, (y) == (xp.full((), 1, dtype=xp.float32, device=device))
                ),
                cond_0,
                ...,
                y=y,
            )
            if xp.any(cond_0):
                utils._apply_where_else_fill_with_out(
                    xp,
                    cond_0,
                    lambda flag: set_flag(xp, device, flag),
                    0,
                    ...,
                    flag=flag,
                )
                res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                res = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x: (xp.full((), 1, dtype=xp.float32, device=device)) + (x),
                    res,
                    ...,
                    x=x,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda res: res, out, ..., res=res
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

        k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        k = utils._apply_where_with_out(xp, cond, lambda h: xp.round(h), k, ..., h=h)
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda k, h: (
                    (
                        utils._cast_bool(
                            xp, (k) == (xp.full((), 0, dtype=xp.float64, device=device))
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (xp.abs(h))
                            <= (
                                xp.full(
                                    (),
                                    0.00000004299566335638736,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        )
                    )
                ),
                cond_0_0,
                ...,
                k=k,
                h=h,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda h: xp.astype(
                            (xp.full((), 1, dtype=xp.float64, device=device))
                            + (
                                (h)
                                * (xp.full((), 0.5, dtype=xp.float64, device=device))
                            ),
                            xp.float32,
                        ),
                        out,
                        ...,
                        h=h,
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

        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp, cond, lambda h, k: (h) - (k), r, ..., h=h, k=k
        )
        if True:  # scope
            s_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            s_h = [h]
            t_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            t_l = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda s_h, t_l, r, l: fast_two_sum(xp, device, s_h, t_l, r, l),
                0,
                ...,
                s_h=s_h,
                t_l=t_l,
                r=r,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp, cond, lambda s_h: s_h[0], h, ..., s_h=s_h
            )
            l = utils._apply_where_with_out(
                xp, cond, lambda t_l: t_l[0], l, ..., t_l=t_l
            )

        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda h: (xp.full((), 3.015625, dtype=xp.float64, device=device)) + (h),
            v,
            ...,
            h=h,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
            lambda v: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, v))
                    >> (xp.full((), 46, dtype=xp.uint64, device=device))
                )
                - (xp.full((), 65552, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            i,
            ...,
            v=v,
        )
        h = utils._apply_where_with_out(
            xp,
            cond,
            lambda h, i: (
                (h)
                - (
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, exp2_T),
                        xp.astype(i, xp.uint64),
                    )
                )
            ),
            h,
            ...,
            h=h,
            i=i,
        )
        if True:  # scope
            s_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            s_h_0 = [h]
            t_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            t_l_0 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda s_h_0, t_l_0, h, l: fast_two_sum(xp, device, s_h_0, t_l_0, h, l),
                0,
                ...,
                s_h_0=s_h_0,
                t_l_0=t_l_0,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp, cond, lambda s_h_0: s_h_0[0], h, ..., s_h_0=s_h_0
            )
            l = utils._apply_where_with_out(
                xp, cond, lambda t_l_0: t_l_0[0], l, ..., t_l_0=t_l_0
            )

        qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            qh_qh: list[utils.ShapedArray[Shape, Device, utils.float64]]
            qh_qh = [qh]
            ql_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
            ql_ql = [ql]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda qh_qh, ql_ql, h, l: q2(xp, device, qh_qh, ql_ql, h, l),
                0,
                ...,
                qh_qh=qh_qh,
                ql_ql=ql_ql,
                h=h,
                l=l,
            )
            qh = utils._apply_where_with_out(
                xp, cond, lambda qh_qh: qh_qh[0], qh, ..., qh_qh=qh_qh
            )
            ql = utils._apply_where_with_out(
                xp, cond, lambda ql_ql: ql_ql[0], ql, ..., ql_ql=ql_ql
            )

        if True:  # scope
            hi_qh: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_qh = [qh]
            lo_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_ql = [ql]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_qh, lo_ql, i, qh, ql: d_mul(
                    xp,
                    device,
                    hi_qh,
                    lo_ql,
                    utils._index_flat(
                        xp,
                        utils._index_flat(
                            xp,
                            utils.Constant.eval(xp, device, exp2_U),
                            xp.astype(i, xp.uint64),
                        ),
                        0,
                    ),
                    utils._index_flat(
                        xp,
                        utils._index_flat(
                            xp,
                            utils.Constant.eval(xp, device, exp2_U),
                            xp.astype(i, xp.uint64),
                        ),
                        1,
                    ),
                    qh,
                    ql,
                ),
                0,
                ...,
                hi_qh=hi_qh,
                lo_ql=lo_ql,
                i=i,
                qh=qh,
                ql=ql,
            )
            qh = utils._apply_where_with_out(
                xp, cond, lambda hi_qh: hi_qh[0], qh, ..., hi_qh=hi_qh
            )
            ql = utils._apply_where_with_out(
                xp, cond, lambda lo_ql: lo_ql[0], ql, ..., lo_ql=lo_ql
            )

        if True:  # scope
            s_qh: list[utils.ShapedArray[Shape, Device, utils.float64]]
            s_qh = [qh]
            t_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
            t_ql = [ql]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda s_qh, t_ql, qh, ql: fast_two_sum(xp, device, s_qh, t_ql, qh, ql),
                0,
                ...,
                s_qh=s_qh,
                t_ql=t_ql,
                qh=qh,
                ql=ql,
            )
            qh = utils._apply_where_with_out(
                xp, cond, lambda s_qh: s_qh[0], qh, ..., s_qh=s_qh
            )
            ql = utils._apply_where_with_out(
                xp, cond, lambda t_ql: t_ql[0], ql, ..., t_ql=t_ql
            )

        w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        w = utils._apply_where_with_out(xp, cond, lambda qh: qh, w, ..., qh=qh)
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda w: utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, w))
                            + (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                    )
                    <= (xp.full((), 2, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                w=w,
            )
            if xp.any(cond_0_0_1):
                Err: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
                Err = xp.stack(
                    [
                        xp.full(
                            (),
                            0.00000000000000000000000008744365362193872,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000004861355328424485,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                )
                small: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                small = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda k, i, h: xp.astype(
                        (
                            (
                                utils._cast_bool(
                                    xp,
                                    (k)
                                    == (
                                        xp.full((), 0, dtype=xp.float64, device=device)
                                    ),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (i)
                                    == (xp.full((), 16, dtype=xp.int32, device=device)),
                                )
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                (xp.abs(h))
                                <= (
                                    xp.full(
                                        (),
                                        0.000003814697265625,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                ),
                            )
                        ),
                        xp.uint32,
                    ),
                    small,
                    ...,
                    k=k,
                    i=i,
                    h=h,
                )
                err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                err = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda Err, small: utils._index_flat(
                        xp, Err, xp.astype(small, xp.uint64)
                    ),
                    err,
                    ...,
                    Err=Err,
                    small=small,
                )
                v = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda qh, ql, err: (qh) + ((ql) - (err)),
                    v,
                    ...,
                    qh=qh,
                    ql=ql,
                    err=err,
                )
                v = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda v, k: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, v))
                        + (
                            xp.astype(
                                (xp.astype(k, xp.int64))
                                * (
                                    xp.full(
                                        (),
                                        4503599627370496,
                                        dtype=xp.int64,
                                        device=device,
                                    )
                                ),
                                xp.uint64,
                            )
                        ),
                    ),
                    v,
                    ...,
                    v=v,
                    k=k,
                )
                w = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda qh, ql, err: (qh) + ((ql) + (err)),
                    w,
                    ...,
                    qh=qh,
                    ql=ql,
                    err=err,
                )
                w = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda w, k: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, w))
                        + (
                            xp.astype(
                                (xp.astype(k, xp.int64))
                                * (
                                    xp.full(
                                        (),
                                        4503599627370496,
                                        dtype=xp.int64,
                                        device=device,
                                    )
                                ),
                                xp.uint64,
                            )
                        ),
                    ),
                    w,
                    ...,
                    w=w,
                    k=k,
                )
                left: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                right: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda exact: utils._cast_bool(
                            xp,
                            (exact) != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        exact=exact,
                    )
                    if xp.any(cond_0_1):
                        vtz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        vtz = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda v: xp.astype(
                                utils.count_trailing_zeros_uint64(
                                    xp, utils._view_float64_as_uint64(xp, v)
                                ),
                                xp.int32,
                            ),
                            vtz,
                            ...,
                            v=v,
                        )
                        wtz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        wtz = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda w: xp.astype(
                                utils.count_trailing_zeros_uint64(
                                    xp, utils._view_float64_as_uint64(xp, w)
                                ),
                                xp.int32,
                            ),
                            wtz,
                            ...,
                            w=w,
                        )
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1,
                            lambda flag: set_flag(xp, device, flag),
                            0,
                            ...,
                            flag=flag,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda vtz, wtz, v, w: xp.astype(
                                    xp.where(
                                        utils._cast_bool(xp, (vtz) >= (wtz)), v, w
                                    ),
                                    xp.float32,
                                ),
                                out,
                                ...,
                                vtz=vtz,
                                wtz=wtz,
                                v=v,
                                w=w,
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

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                left = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda v: xp.astype(v, xp.float32), left, ..., v=v
                )
                right = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda w: xp.astype(w, xp.float32), right, ..., w=w
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda left, right: utils._cast_bool(xp, (left) != (right)),
                        cond_0_1_0,
                        ...,
                        left=left,
                        right=right,
                    )
                    if xp.any(cond_0_1_0):
                        print(
                            "Rounding test of accurate path failed for compound(%a,%a)\n"
                            % (xp.astype(x, xp.float64), xp.astype(y, xp.float64)),
                            end="",
                        )
                        print("Please report the above to core-math@inria.fr\n", end="")
                        raise RuntimeError()

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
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

        v = utils._apply_where_with_out(
            xp, cond, lambda qh, ql: (qh) + (ql), v, ..., qh=qh, ql=ql
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda w, v, qh, ql: (
                    (
                        (
                            utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float64_as_uint64(xp, w))
                                    << (xp.full((), 36, dtype=xp.uint64, device=device))
                                )
                                == (xp.full((), 0, dtype=xp.uint64, device=device)),
                            )
                        )
                        & (utils._cast_bool(xp, (v) == (qh)))
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (ql) != (xp.full((), 0, dtype=xp.float64, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2,
                ...,
                w=w,
                v=v,
                qh=qh,
                ql=ql,
            )
            if xp.any(cond_0_0_1_2):
                v = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda v, ql: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, v))
                        + (
                            xp.astype(
                                xp.where(
                                    utils._cast_bool(
                                        xp,
                                        (ql)
                                        > (
                                            xp.full(
                                                (), 0, dtype=xp.float64, device=device
                                            )
                                        ),
                                    ),
                                    xp.full((), 1, dtype=xp.int32, device=device),
                                    xp.full((), -1, dtype=xp.int32, device=device),
                                ),
                                xp.uint64,
                            )
                        ),
                    ),
                    v,
                    ...,
                    v=v,
                    ql=ql,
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

        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda v, k: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, v))
                + (
                    xp.astype(
                        (xp.astype(k, xp.int64))
                        * (
                            xp.full((), 4503599627370496, dtype=xp.int64, device=device)
                        ),
                        xp.uint64,
                    )
                ),
            ),
            v,
            ...,
            v=v,
            k=k,
        )
        res_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        res_0 = utils._apply_where_with_out(
            xp, cond, lambda v: xp.astype(v, xp.float32), res_0, ..., v=v
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda res_0: res_0, out, ..., res_0=res_0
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


def log2p1_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    x = xp.asarray(x, copy=True)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (xp.full((), 1, dtype=xp.float64, device=device)) >= (x)
        )
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = cond
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (xp.abs(x))
                            >= (
                                xp.full(
                                    (),
                                    0.00000000000000011102230246251565,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_0,
                        ...,
                        x=x,
                    )
                    if True:  # scope
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda cond_0_0: cond_0_0,
                            cond_0_1,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1):
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond_0_1,
                                lambda h, l, x: fast_two_sum(
                                    xp,
                                    device,
                                    h,
                                    l,
                                    xp.full((), 1, dtype=xp.float64, device=device),
                                    x,
                                ),
                                0,
                                ...,
                                h=h,
                                l=l,
                                x=x,
                            )

                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda cond_0_0: ~(cond_0_0),
                            cond_0_1_0,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1_0):
                            h[0] = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full((), 1, dtype=xp.float64, device=device),
                                h[0],
                                ...,
                            )
                            l[0] = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda x: x, l[0], ..., x=x
                            )

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = ~(cond)
            if xp.any(cond_0_0_1):
                utils._apply_where_else_fill_with_out(
                    xp,
                    cond_0_0_1,
                    lambda h, l, x: fast_two_sum(
                        xp,
                        device,
                        h,
                        l,
                        x,
                        xp.full((), 1, dtype=xp.float64, device=device),
                    ),
                    0,
                    ...,
                    h=h,
                    l=l,
                    x=x,
                )

    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = h[0]
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m = (utils._view_float64_as_uint64(xp, v)) & (
        xp.full((), 4503599627370495, dtype=xp.uint64, device=device)
    )
    e: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    e = xp.astype(
        (
            (
                (utils._view_float64_as_uint64(xp, v))
                >> (xp.full((), 52, dtype=xp.uint64, device=device))
            )
            - (xp.full((), 1023, dtype=xp.uint64, device=device))
        )
        + (
            xp.astype(
                utils._cast_bool(
                    xp,
                    (m)
                    >= (xp.full((), 1865452045155277, dtype=xp.uint64, device=device)),
                ),
                xp.uint64,
            )
        ),
        xp.int64,
    )
    scale: utils.ShapedArray[tuple[typing.Literal[158]], Device, utils.float64]
    scale = xp.stack(
        [
            xp.full((), 536870912, dtype=xp.float64, device=device),
            xp.full((), 268435456, dtype=xp.float64, device=device),
            xp.full((), 134217728, dtype=xp.float64, device=device),
            xp.full((), 67108864, dtype=xp.float64, device=device),
            xp.full((), 33554432, dtype=xp.float64, device=device),
            xp.full((), 16777216, dtype=xp.float64, device=device),
            xp.full((), 8388608, dtype=xp.float64, device=device),
            xp.full((), 4194304, dtype=xp.float64, device=device),
            xp.full((), 2097152, dtype=xp.float64, device=device),
            xp.full((), 1048576, dtype=xp.float64, device=device),
            xp.full((), 524288, dtype=xp.float64, device=device),
            xp.full((), 262144, dtype=xp.float64, device=device),
            xp.full((), 131072, dtype=xp.float64, device=device),
            xp.full((), 65536, dtype=xp.float64, device=device),
            xp.full((), 32768, dtype=xp.float64, device=device),
            xp.full((), 16384, dtype=xp.float64, device=device),
            xp.full((), 8192, dtype=xp.float64, device=device),
            xp.full((), 4096, dtype=xp.float64, device=device),
            xp.full((), 2048, dtype=xp.float64, device=device),
            xp.full((), 1024, dtype=xp.float64, device=device),
            xp.full((), 512, dtype=xp.float64, device=device),
            xp.full((), 256, dtype=xp.float64, device=device),
            xp.full((), 128, dtype=xp.float64, device=device),
            xp.full((), 64, dtype=xp.float64, device=device),
            xp.full((), 32, dtype=xp.float64, device=device),
            xp.full((), 16, dtype=xp.float64, device=device),
            xp.full((), 8, dtype=xp.float64, device=device),
            xp.full((), 4, dtype=xp.float64, device=device),
            xp.full((), 2, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), 0.25, dtype=xp.float64, device=device),
            xp.full((), 0.125, dtype=xp.float64, device=device),
            xp.full((), 0.0625, dtype=xp.float64, device=device),
            xp.full((), 0.03125, dtype=xp.float64, device=device),
            xp.full((), 0.015625, dtype=xp.float64, device=device),
            xp.full((), 0.0078125, dtype=xp.float64, device=device),
            xp.full((), 0.00390625, dtype=xp.float64, device=device),
            xp.full((), 0.001953125, dtype=xp.float64, device=device),
            xp.full((), 0.0009765625, dtype=xp.float64, device=device),
            xp.full((), 0.00048828125, dtype=xp.float64, device=device),
            xp.full((), 0.000244140625, dtype=xp.float64, device=device),
            xp.full((), 0.0001220703125, dtype=xp.float64, device=device),
            xp.full((), 0.00006103515625, dtype=xp.float64, device=device),
            xp.full((), 0.000030517578125, dtype=xp.float64, device=device),
            xp.full((), 0.0000152587890625, dtype=xp.float64, device=device),
            xp.full((), 0.00000762939453125, dtype=xp.float64, device=device),
            xp.full((), 0.000003814697265625, dtype=xp.float64, device=device),
            xp.full((), 0.0000019073486328125, dtype=xp.float64, device=device),
            xp.full((), 0.00000095367431640625, dtype=xp.float64, device=device),
            xp.full((), 0.000000476837158203125, dtype=xp.float64, device=device),
            xp.full((), 0.0000002384185791015625, dtype=xp.float64, device=device),
            xp.full((), 0.00000011920928955078125, dtype=xp.float64, device=device),
            xp.full((), 0.00000005960464477539063, dtype=xp.float64, device=device),
            xp.full((), 0.000000029802322387695313, dtype=xp.float64, device=device),
            xp.full((), 0.000000014901161193847656, dtype=xp.float64, device=device),
            xp.full((), 0.000000007450580596923828, dtype=xp.float64, device=device),
            xp.full((), 0.000000003725290298461914, dtype=xp.float64, device=device),
            xp.full((), 0.000000001862645149230957, dtype=xp.float64, device=device),
            xp.full((), 0.0000000009313225746154785, dtype=xp.float64, device=device),
            xp.full((), 0.0000000004656612873077393, dtype=xp.float64, device=device),
            xp.full((), 0.00000000023283064365386963, dtype=xp.float64, device=device),
            xp.full((), 0.00000000011641532182693481, dtype=xp.float64, device=device),
            xp.full((), 0.00000000005820766091346741, dtype=xp.float64, device=device),
            xp.full((), 0.000000000029103830456733704, dtype=xp.float64, device=device),
            xp.full((), 0.000000000014551915228366852, dtype=xp.float64, device=device),
            xp.full((), 0.000000000007275957614183426, dtype=xp.float64, device=device),
            xp.full((), 0.000000000003637978807091713, dtype=xp.float64, device=device),
            xp.full(
                (), 0.0000000000018189894035458565, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000009094947017729282, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000004547473508864641, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000022737367544323206, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000011368683772161603, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000005684341886080802, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000002842170943040401, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000014210854715202004, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000007105427357601002, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000003552713678800501, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000017763568394002505, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000008881784197001252, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000004440892098500626, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000002220446049250313, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000011102230246251565, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000000005551115123125783, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000027755575615628914, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000013877787807814457, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000006938893903907228, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000003469446951953614, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.000000000000000001734723475976807, dtype=xp.float64, device=device
            ),
            xp.full(
                (),
                0.0000000000000000008673617379884035,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000004336808689942018,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000002168404344971009,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000010842021724855044,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000005421010862427522,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000002710505431213761,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000013552527156068805,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000006776263578034403,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000033881317890172014,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000016940658945086007,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000008470329472543003,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000004235164736271502,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000002117582368135751,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000010587911840678754,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000005293955920339377,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000026469779601696886,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000013234889800848443,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000006617444900424222,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000003308722450212111,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000016543612251060553,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000008271806125530277,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000041359030627651384,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000020679515313825692,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000010339757656912846,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000005169878828456423,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000025849394142282115,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000012924697071141057,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000006462348535570529,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000032311742677852644,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000016155871338926322,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000008077935669463161,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000040389678347315804,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000020194839173657902,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000010097419586828951,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000005048709793414476,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000002524354896707238,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000001262177448353619,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000006310887241768095,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000031554436208840472,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000015777218104420236,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000007888609052210118,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000003944304526105059,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000019721522630525295,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000009860761315262648,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000004930380657631324,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000002465190328815662,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000001232595164407831,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000006162975822039155,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000030814879110195774,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000015407439555097887,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000007703719777548943,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000003851859888774472,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000001925929944387236,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000000962964972193618,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000000481482486096809,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000000002407412430484045,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000012037062152420224,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000006018531076210112,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000003009265538105056,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000001504632769052528,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000752316384526264,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000376158192263132,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000188079096131566,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000094039548065783,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.0000000000000000000000000000000000000470197740328915,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.00000000000000000000000000000000000002350988701644575,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000011754943508222875,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000005877471754111438,
                dtype=xp.float64,
                device=device,
            ),
            xp.full(
                (),
                0.000000000000000000000000000000000000002938735877055719,
                dtype=xp.float64,
                device=device,
            ),
        ],
        axis=0,
    )
    h[0] = (h[0]) * (
        utils._index_flat(
            xp,
            scale,
            xp.astype(
                (e) + (xp.full((), 29, dtype=xp.int64, device=device)), xp.uint64
            ),
        )
    )
    l[0] = (l[0]) * (
        utils._index_flat(
            xp,
            scale,
            xp.astype(
                (e) + (xp.full((), 29, dtype=xp.int64, device=device)), xp.uint64
            ),
        )
    )
    v = (xp.full((), 2, dtype=xp.float64, device=device)) + (h[0])
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, v))
            >> (xp.full((), 45, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 131117, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = utils._index_flat(
        xp, utils.Constant.eval(xp, device, inv), xp.astype(i, xp.uint64)
    )
    zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zh = utils.mul_add_float64(
        xp, r, h[0], xp.full((), -1, dtype=xp.float64, device=device)
    )
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zl = (r) * (l[0])
    if True:  # scope
        s_zh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        s_zh = [zh]
        t_zl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_zl = [zl]
        fast_two_sum(xp, device, s_zh, t_zl, zh, zl)
        zh = s_zh[0]
        zl = t_zl[0]

    ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        h_ph: list[utils.ShapedArray[Shape, Device, utils.float64]]
        h_ph = [ph]
        l_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_pl = [pl]
        p2(xp, device, h_ph, l_pl, zh, zl)
        ph = h_ph[0]
        pl = l_pl[0]

    fast_two_sum(
        xp,
        device,
        h,
        l,
        xp.astype(e, xp.float64),
        utils._index_flat(
            xp,
            utils._index_flat(
                xp, utils.Constant.eval(xp, device, log2inv), xp.astype(i, xp.uint64)
            ),
            0,
        ),
    )
    l[0] = (l[0]) + (
        utils._index_flat(
            xp,
            utils._index_flat(
                xp, utils.Constant.eval(xp, device, log2inv), xp.astype(i, xp.uint64)
            ),
            1,
        )
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        t_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        t_t = [t]
        fast_two_sum(xp, device, h, t_t, h[0], ph)
        t = t_t[0]

    l[0] = (l[0]) + ((t) + (pl))


def accurate_path[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
    exact: utils.ShapedArray[Shape, Device, utils.int32],
    flag: utils.floating_exception,
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    exact = xp.asarray(exact, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        h_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        h_h = [h]
        l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_l = [l]
        log2p1_accurate(xp, device, h_h, l_l, xp.astype(x, xp.float64))
        h = h_h[0]
        l = l_l[0]

    if True:  # scope
        hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h = [h]
        lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l = [l]
        s_mul(xp, device, hi_h, lo_l, xp.astype(y, xp.float64), h, l)
        h = hi_h[0]
        l = lo_l[0]

    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tmp = exp2_2(xp, device, h, l, x, y, exact, flag)
        if True:  # scope
            out = xp.astype(tmp, xp.float64)
            return out

    return out


def as_compoundf_special[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    nx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    nx = x
    ny: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ny = y
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, nx)) << (
        xp.full((), 1, dtype=xp.uint32, device=device)
    )
    ay: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ay = (utils._view_float32_as_uint32(xp, ny)) << (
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
                lambda ax, ay: (
                    (
                        utils._cast_bool(
                            xp, (ax) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp, (ay) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        )
                    )
                ),
                cond_0,
                ...,
                ax=ax,
                ay=ay,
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
                            xp, (ax) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            tmp: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = (
                                xp.zeros((), dtype=xp.int32, device=device)
                            )
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda y: is_signalingf(xp, device, y),
                                tmp_0,
                                ...,
                                y=y,
                            )
                            if True:  # scope
                                cond_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2 = utils._apply_where_with_out(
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
                                    cond_0_1_2,
                                    ...,
                                    tmp_0=tmp_0,
                                )
                                if True:  # scope
                                    cond_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda cond_0_1_2: cond_0_1_2,
                                        cond_0_1_2_3,
                                        ...,
                                        cond_0_1_2=cond_0_1_2,
                                    )
                                    if xp.any(cond_0_1_2_3):
                                        tmp = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda x, y: (x) + (y),
                                            tmp,
                                            ...,
                                            x=x,
                                            y=y,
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
                                    cond_0_1_2_3_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda cond_0_1_2: ~(cond_0_1_2),
                                        cond_0_1_2_3_0,
                                        ...,
                                        cond_0_1_2=cond_0_1_2,
                                    )
                                    if xp.any(cond_0_1_2_3_0):
                                        tmp = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda: xp.full(
                                                (), 1, dtype=xp.float32, device=device
                                            ),
                                            tmp,
                                            ...,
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
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ay: utils._cast_bool(
                            xp, (ay) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1_0,
                        ...,
                        ay=ay,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            tmp_0_1: utils.ShapedArray[Shape, Device, utils.int32] = (
                                xp.zeros((), dtype=xp.int32, device=device)
                            )
                            tmp_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda x: is_signalingf(xp, device, x),
                                tmp_0_1,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                cond_0_1_2_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda tmp_0_1: utils._cast_bool(
                                        xp,
                                        (tmp_0_1)
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_0,
                                    ...,
                                    tmp_0_1=tmp_0_1,
                                )
                                if xp.any(cond_0_1_2_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda x, y: (x) + (y),
                                            out,
                                            ...,
                                            x=x,
                                            y=y,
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

                                            cond_0_1_2_0 = utils._apply_where_with_out(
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
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda x: utils._cast_bool(
                                    xp,
                                    (x)
                                    < (
                                        xp.full((), -1, dtype=xp.float32, device=device)
                                    ),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda cond_0_1_2_0_1: cond_0_1_2_0_1,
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
                                                float("nan"),
                                                dtype=xp.float32,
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
                                                return out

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
                                cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda cond_0_1_2_0_1: ~(cond_0_1_2_0_1),
                                    cond_0_1_2_3_0_1_2,
                                    ...,
                                    cond_0_1_2_0_1=cond_0_1_2_0_1,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2,
                                            lambda: xp.full(
                                                (), 1, dtype=xp.float32, device=device
                                            ),
                                            out,
                                            ...,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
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
                                            if xp.all(r_return):
                                                return out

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

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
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

        mone: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        mone = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), -1, dtype=xp.float32, device=device),
            mone,
            ...,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ay: utils._cast_bool(
                    xp,
                    (ay) >= (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                ay=ay,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            > (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda x, y: (x) + (y),
                                out,
                                ...,
                                x=x,
                                y=y,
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
                        lambda ay: utils._cast_bool(
                            xp,
                            (ay)
                            == (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        ay=ay,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda nx, mone: utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, nx))
                                    > (utils._view_float32_as_uint32(xp, mone)),
                                ),
                                cond_0_1_2_0_1_2,
                                ...,
                                nx=nx,
                                mone=mone,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda: xp.full(
                                            (),
                                            float("nan"),
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2,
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

                        sy: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        sy = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda ny: xp.astype(
                                (utils._view_float32_as_uint32(xp, ny))
                                >> (xp.full((), 31, dtype=xp.uint32, device=device)),
                                xp.int32,
                            ),
                            sy,
                            ...,
                            ny=ny,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda nx, mone: utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, nx))
                                    == (utils._view_float32_as_uint32(xp, mone)),
                                ),
                                cond_0_1_2_0_1_2_3,
                                ...,
                                nx=nx,
                                mone=mone,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3):
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda sy: utils._cast_bool(
                                            xp,
                                            (sy)
                                            == (
                                                xp.full(
                                                    (), 0, dtype=xp.int32, device=device
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1_2_3,
                                        ...,
                                        sy=sy,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda cond_0_1_2_3_0_1_2_3: (
                                                cond_0_1_2_3_0_1_2_3
                                            ),
                                            cond_0_1_2_3_4,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                        )
                                        if xp.any(cond_0_1_2_3_4):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4,
                                                    lambda: xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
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

                                                    cond_0_1_2_3_4 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4,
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
                                        cond_0_1_2_3_4_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda cond_0_1_2_3_0_1_2_3: (
                                                ~(cond_0_1_2_3_0_1_2_3)
                                            ),
                                            cond_0_1_2_3_4_0,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                        )
                                        if xp.any(cond_0_1_2_3_4_0):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0,
                                                    lambda y: -(y),
                                                    out,
                                                    ...,
                                                    y=y,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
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

                                                    cond_0_1_2_3_4_0 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_0,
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

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda x: utils._cast_bool(
                                    xp,
                                    (x)
                                    < (xp.full((), 0, dtype=xp.float32, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3_4,
                                ...,
                                x=x,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4):
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3_4 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4,
                                            lambda sy: utils._cast_bool(
                                                xp,
                                                (sy)
                                                == (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2_3_0_1_2_3_4,
                                            ...,
                                            sy=sy,
                                        )
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4,
                                            lambda cond_0_1_2_3_0_1_2_3_4: (
                                                cond_0_1_2_3_0_1_2_3_4
                                            ),
                                            cond_0_1_2_3_4_0_1,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3_4=cond_0_1_2_3_0_1_2_3_4,
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1,
                                                    lambda: xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1,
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

                                                    cond_0_1_2_3_4_0_1 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_0_1,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4,
                                            lambda cond_0_1_2_0_1_2_3_4, r_return: (
                                                (cond_0_1_2_0_1_2_3_4) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4=cond_0_1_2_0_1_2_3_4,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1_2: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4,
                                            lambda cond_0_1_2_3_0_1_2_3_4: (
                                                ~(cond_0_1_2_3_0_1_2_3_4)
                                            ),
                                            cond_0_1_2_3_4_0_1_2,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3_4=cond_0_1_2_3_0_1_2_3_4,
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1_2):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1_2,
                                                    lambda y: -(y),
                                                    out,
                                                    ...,
                                                    y=y,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2,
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

                                                    cond_0_1_2_3_4_0_1_2 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_0_1_2,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4,
                                            lambda cond_0_1_2_0_1_2_3_4, r_return: (
                                                (cond_0_1_2_0_1_2_3_4) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4=cond_0_1_2_0_1_2_3_4,
                                            r_return=r_return,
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

                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda x: utils._cast_bool(
                                    xp,
                                    (x)
                                    > (xp.full((), 0, dtype=xp.float32, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3_4_5,
                                ...,
                                x=x,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5):
                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3_4_5: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3_4_5 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda sy: utils._cast_bool(
                                                xp,
                                                (sy)
                                                != (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2_3_0_1_2_3_4_5,
                                            ...,
                                            sy=sy,
                                        )
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1_2_3: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda cond_0_1_2_3_0_1_2_3_4_5: (
                                                cond_0_1_2_3_0_1_2_3_4_5
                                            ),
                                            cond_0_1_2_3_4_0_1_2_3,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3_4_5=cond_0_1_2_3_0_1_2_3_4_5,
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1_2_3):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1_2_3,
                                                    lambda: xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3,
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

                                                    cond_0_1_2_3_4_0_1_2_3 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_0_1_2_3,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda cond_0_1_2_0_1_2_3_4_5, r_return: (
                                                (cond_0_1_2_0_1_2_3_4_5) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4_5=cond_0_1_2_0_1_2_3_4_5,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_4_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda cond_0_1_2_3_0_1_2_3_4_5: (
                                                ~(cond_0_1_2_3_0_1_2_3_4_5)
                                            ),
                                            cond_0_1_2_3_4_0_1_2_3_4,
                                            ...,
                                            cond_0_1_2_3_0_1_2_3_4_5=cond_0_1_2_3_0_1_2_3_4_5,
                                        )
                                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_0_1_2_3_4,
                                                    lambda y: y,
                                                    out,
                                                    ...,
                                                    y=y,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4,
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

                                                    cond_0_1_2_3_4_0_1_2_3_4 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_0_1_2_3_4,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda cond_0_1_2_0_1_2_3_4_5, r_return: (
                                                (cond_0_1_2_0_1_2_3_4_5) & (~(r_return))
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5,
                                            ...,
                                            cond_0_1_2_0_1_2_3_4_5=cond_0_1_2_0_1_2_3_4_5,
                                            r_return=r_return,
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

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full((), 1, dtype=xp.float32, device=device),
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
                        xp, cond_0_0, lambda x, y: (x) + (y), out, ..., x=x, y=y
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
                lambda nx: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, nx))
                    >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                nx=nx,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            == (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4_5_6: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda nx: utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float32_as_uint32(xp, nx))
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2_0_1_2_3_4_5_6,
                                ...,
                                nx=nx,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6,
                                        lambda: xp.full(
                                            (),
                                            float("nan"),
                                            dtype=xp.float32,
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
                                            return out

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
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda ny, x: xp.where(
                                    utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float32_as_uint32(xp, ny))
                                            >> (
                                                xp.full(
                                                    (),
                                                    31,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.uint32, device=device
                                            )
                                        ),
                                    ),
                                    (xp.full((), 1, dtype=xp.float32, device=device))
                                    / (x),
                                    x,
                                ),
                                out,
                                ...,
                                ny=ny,
                                x=x,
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
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            > (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda x, y: (x) + (y),
                                out,
                                ...,
                                x=x,
                                y=y,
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
                    cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda nx, mone: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, nx))
                            > (utils._view_float32_as_uint32(xp, mone)),
                        ),
                        cond_0_1_0_1_2_3_4_5,
                        ...,
                        nx=nx,
                        mone=mone,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda: xp.full(
                                    (), float("nan"), dtype=xp.float32, device=device
                                ),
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
                                    return out

                                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5,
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
                    cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda ny: utils._cast_bool(
                            xp,
                            (
                                (utils._view_float32_as_uint32(xp, ny))
                                >> (xp.full((), 31, dtype=xp.uint32, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6,
                        ...,
                        ny=ny,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4_5_6_7: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda cond_0_1_0_1_2_3_4_5_6: cond_0_1_0_1_2_3_4_5_6,
                            cond_0_1_2_0_1_2_3_4_5_6_7,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6=cond_0_1_0_1_2_3_4_5_6,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (),
                                        float("inf"),
                                        dtype=xp.float32,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3_4_5_6_7 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5_6_7,
                                            ...,
                                        )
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
                        cond_0_1_2_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda cond_0_1_0_1_2_3_4_5_6: ~(cond_0_1_0_1_2_3_4_5_6),
                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                            ...,
                            cond_0_1_0_1_2_3_4_5_6=cond_0_1_0_1_2_3_4_5_6,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7_8):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0_1_2_3_4_5_6_7_8 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2_3_4_5_6_7_8,
                                            ...,
                                        )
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
                lambda: xp.full((), 0, dtype=xp.float32, device=device),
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


def compound[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded compound function for binary32 values."""
    xp = utils.array_namespace(x, y)
    device = x.device
    out = compound_impl(xp, device, x, y)
    return out


def compound_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    mone: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    mone = xp.full((), -1, dtype=xp.float32, device=device)
    nx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    nx = x
    ny: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ny = y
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
                lambda nx, mone: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, nx))
                    >= (utils._view_float32_as_uint32(xp, mone)),
                ),
                cond_0,
                ...,
                nx=nx,
                mone=mone,
            )
            if xp.any(cond_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x, y: as_compoundf_special(xp, device, x, y),
                        tmp,
                        ...,
                        x=x,
                        y=y,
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
            lambda nx: (
                (utils._view_float32_as_uint32(xp, nx))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            nx=nx,
        )
        ay: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        ay = utils._apply_where_with_out(
            xp,
            cond,
            lambda ny: (
                (utils._view_float32_as_uint32(xp, ny))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            ay,
            ...,
            ny=ny,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax, ay: (
                    (
                        (
                            (
                                utils._cast_bool(
                                    xp,
                                    (ax)
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (ax)
                                    >= (
                                        xp.full(
                                            (),
                                            4278190080,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                )
                            )
                        )
                        | (
                            utils._cast_bool(
                                xp,
                                (ay)
                                == (xp.full((), 0, dtype=xp.uint32, device=device)),
                            )
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ay)
                            >= (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                ),
                cond_0_0,
                ...,
                ax=ax,
                ay=ay,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    tmp_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x, y: as_compoundf_special(xp, device, x, y),
                        tmp_0,
                        ...,
                        x=x,
                        y=y,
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

        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp, cond, lambda x: xp.astype(x, xp.float64), xd, ..., x=x
        )
        yd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        yd = utils._apply_where_with_out(
            xp, cond, lambda y: xp.astype(y, xp.float64), yd, ..., y=y
        )
        tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tx = utils._apply_where_with_out(xp, cond, lambda xd: xd, tx, ..., xd=xd)
        ty: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ty = utils._apply_where_with_out(xp, cond, lambda yd: yd, ty, ..., yd=yd)
        flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
            (), dtype=xp.uint8, device=device
        )
        if True:  # scope
            tmp_0_1: utils.ShapedArray[Shape, Device, utils.floating_exception] = (
                xp.zeros((), dtype=xp.uint8, device=device)
            )
            tmp_0_1 = utils._apply_where_with_out(
                xp, cond, lambda: get_flag(xp, device), tmp_0_1, ...
            )
            flag = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1: tmp_0_1, flag, ..., tmp_0_1=tmp_0_1
            )

        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp, (ax) < (xp.full((), 1644167168, dtype=xp.uint32, device=device))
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
                    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda xd: (
                            (xd)
                            - (
                                ((xd) * (xd))
                                * (xp.full((), 0.5, dtype=xp.float64, device=device))
                            )
                        ),
                        t,
                        ...,
                        xd=xd,
                    )
                    l = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda t: (
                            (
                                xp.full(
                                    (),
                                    1.4426950408889634,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (t)
                        ),
                        l,
                        ...,
                        t=t,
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
                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tx: _log2p1(xp, device, tx),
                            tmp_0_0,
                            ...,
                            tx=tx,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_0: tmp_0_0,
                            l,
                            ...,
                            tmp_0_0=tmp_0_0,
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

        t_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t_0 = utils._apply_where_with_out(
            xp, cond, lambda l, ty: (l) * (ty), t_0, ..., l=l, ty=ty
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t_0: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, t_0))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    >= (
                        xp.full((), 9277415232383221760, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1_2,
                ...,
                t_0=t_0,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda t_0: utils._cast_bool(
                            xp,
                            (utils._view_float64_as_uint64(xp, t_0))
                            >= (
                                xp.full(
                                    (),
                                    13862853709232340992,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0_1,
                        ...,
                        t_0=t_0,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_1_0_1: cond_0_1_0_1,
                            cond_0_1_2,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.float32, device=device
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
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_1_0_1: ~(cond_0_1_0_1),
                            cond_0_1_2_0,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda t_0: utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, t_0))
                                            >> (
                                                xp.full(
                                                    (),
                                                    63,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    t_0=t_0,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda: xp.full(
                                                (),
                                                float("inf"),
                                                dtype=xp.float32,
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
                lambda t_0: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, t_0))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    <= (
                        xp.full((), 8993172298867517874, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1_2_3,
                ...,
                t_0=t_0,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda: xp.full((), 1, dtype=xp.float32, device=device),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3,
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

        midpoint: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        midpoint = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), 0, dtype=xp.int32, device=device),
            midpoint,
            ...,
        )
        exact: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        if True:  # scope
            tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            if True:  # scope
                midpoint_midpoint: list[utils.ShapedArray[Shape, Device, utils.int32]]
                midpoint_midpoint = [midpoint]
                tmp_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda x, y, midpoint_midpoint: is_exact_or_midpoint(
                        xp, device, x, y, midpoint_midpoint
                    ),
                    tmp_0_0_1,
                    ...,
                    x=x,
                    y=y,
                    midpoint_midpoint=midpoint_midpoint,
                )
                midpoint = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda midpoint_midpoint: midpoint_midpoint[0],
                    midpoint,
                    ...,
                    midpoint_midpoint=midpoint_midpoint,
                )

            exact = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0_1: tmp_0_0_1, exact, ..., tmp_0_0_1=tmp_0_0_1
            )

        res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        if True:  # scope
            tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0_1_2 = utils._apply_where_with_out(
                xp, cond, lambda t_0: exp2_1(xp, device, t_0), tmp_0_1_2, ..., t_0=t_0
            )
            res = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1_2: tmp_0_1_2, res, ..., tmp_0_1_2=tmp_0_1_2
            )

        if True:  # scope
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda res: utils._cast_bool(
                    xp, (res) != (xp.full((), -1, dtype=xp.float32, device=device))
                ),
                cond_0_0_1_2_3_4,
                ...,
                res=res,
            )
            if xp.any(cond_0_0_1_2_3_4):
                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda exact, midpoint: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (exact)
                                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (midpoint)
                                    == (xp.full((), 0, dtype=xp.int32, device=device)),
                                )
                            )
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        exact=exact,
                        midpoint=midpoint,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda flag: set_flag(xp, device, flag),
                            0,
                            ...,
                            flag=flag,
                        )

                    cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda cond_0_0_1_2_3_4, r_return: (
                            (cond_0_0_1_2_3_4) & (~(r_return))
                        ),
                        cond_0_0_1_2_3_4,
                        ...,
                        cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1_2_3_4, lambda res: res, out, ..., res=res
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
                            return out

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

        utils._apply_where_else_fill_with_out(
            xp, cond, lambda flag: set_flag(xp, device, flag), 0, ..., flag=flag
        )
        if True:  # scope
            tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x, y, exact, flag: accurate_path(xp, device, x, y, exact, flag),
                tmp_0_0_1_2,
                ...,
                x=x,
                y=y,
                exact=exact,
                flag=flag,
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda tmp_0_0_1_2: xp.astype(tmp_0_0_1_2, xp.float32),
                    out,
                    ...,
                    tmp_0_0_1_2=tmp_0_0_1_2,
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
