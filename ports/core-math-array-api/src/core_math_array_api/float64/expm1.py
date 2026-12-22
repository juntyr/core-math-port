# Correctly rounded e^x-1 function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/expm1/expm1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

db: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[38]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.11941886519949067, dtype=xp.float64, device=device),
            xp.full((), 0.2754060095862775, dtype=xp.float64, device=device),
            xp.full((), 0.27755765846625235, dtype=xp.float64, device=device),
            xp.full((), 0.2890189893844592, dtype=xp.float64, device=device),
            xp.full((), 0.37641383522340355, dtype=xp.float64, device=device),
            xp.full((), 0.3864676908333609, dtype=xp.float64, device=device),
            xp.full((), 0.4342466565055342, dtype=xp.float64, device=device),
            xp.full((), 0.5006933289508785, dtype=xp.float64, device=device),
            xp.full((), 0.837522455340574, dtype=xp.float64, device=device),
            xp.full((), 0.9072748486163491, dtype=xp.float64, device=device),
            xp.full((), 4.613042960553475, dtype=xp.float64, device=device),
            xp.full((), 6.0598594832526835, dtype=xp.float64, device=device),
            xp.full((), 16.55983372179868, dtype=xp.float64, device=device),
            xp.full((), 17.83500450381271, dtype=xp.float64, device=device),
            xp.full((), 28.26876911181362, dtype=xp.float64, device=device),
            xp.full((), 37.862797029174125, dtype=xp.float64, device=device),
            xp.full((), 49.229206176268114, dtype=xp.float64, device=device),
            xp.full((), 94.5946582241399, dtype=xp.float64, device=device),
            xp.full((), 143.5266815223847, dtype=xp.float64, device=device),
            xp.full((), 170.40063412375622, dtype=xp.float64, device=device),
            xp.full((), 170.71172754077605, dtype=xp.float64, device=device),
            xp.full((), 301.663664262519, dtype=xp.float64, device=device),
            xp.full((), 414.48199762232366, dtype=xp.float64, device=device),
            xp.full((), 470.2797657541442, dtype=xp.float64, device=device),
            xp.full((), 535.5022871124662, dtype=xp.float64, device=device),
            xp.full((), -0.10437659580587229, dtype=xp.float64, device=device),
            xp.full((), -0.26719162429499793, dtype=xp.float64, device=device),
            xp.full((), -0.2727912012622591, dtype=xp.float64, device=device),
            xp.full((), -0.31963083006878507, dtype=xp.float64, device=device),
            xp.full((), -0.36778644247009107, dtype=xp.float64, device=device),
            xp.full((), -0.3776469183707618, dtype=xp.float64, device=device),
            xp.full((), -0.40383574410560363, dtype=xp.float64, device=device),
            xp.full((), -0.5382665940940305, dtype=xp.float64, device=device),
            xp.full((), -0.5681328666204585, dtype=xp.float64, device=device),
            xp.full((), -0.9300183637496172, dtype=xp.float64, device=device),
            xp.full((), -1.0403571407112755, dtype=xp.float64, device=device),
            xp.full((), -1.1664532184587633, dtype=xp.float64, device=device),
            xp.full((), -1.8912684161004483, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
t0: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[64], typing.Literal[2]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000001523477860336858,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000051092250289734445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000000760083887402709,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008551889705537964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000017593257387720916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007899853966841582,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006656660436056593,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003046782079812471,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000052660368715706944,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000010410278456845571,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005165856758795456,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008912812676025407,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003250710218863828,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003829204836924094,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005554203254218078,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003982015231465646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006644981499252301,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007712630692681488,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000018987816313025296,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000004658027591836937,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000067113898212968784,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000002667932131342186,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001713594918243561,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000025382502794888315,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007181536135519455,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002858731210038861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008927282594831731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007700948379802988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009593797919118849,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3690024229745905, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006770511658794785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009614213209051323,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009667293313452913,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012031642489053654,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003023758134993988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005600377186075217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000034839945568927964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000014192920154284036,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000001016455327754295,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000011024941712342561,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5255981507445384, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000794983480969762,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000037812070533575275,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000010136916471278304,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010094406542311962,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.593142151342267, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000024707192569797888,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006712955084707083,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010125679913674774,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005890992696713101,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.6636765803267364, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008199010020581498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000080237193703977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000018513804182631107,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003164389299292957,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002960140695448874,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006429731796556571,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001822745842791209,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009969531538920349,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8142521755003989, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000032831072242456266,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009761887490727594,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006122763413004143,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000340340353521653,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010619946056195964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000010332385960676326,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008960767791036667,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.9571441241754002, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000040388753109278167,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)
t1: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[64], typing.Literal[2]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009336185335478462,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0001692397053021, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000005141333931318957,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0003385080526823, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006962424022020573,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0005078050469876, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005115123297685667,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0006771306930664, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008422990024586488,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0008464849957674, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000028245220747761684,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.001015867959941, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007180424565592133,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0011852795904375, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000018973728416792996,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0013547198921082, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000906044106726912,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0015241888698057, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000717327634990032,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0016936865283832, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000013307196246722662,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0018632128726943, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002572692594322112,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.002032767907594, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003929937785484517,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.002202351637938, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008461377247994717,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0023719640685822, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000419488324163994,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0025416052043845, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000036366159286922646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0027112750502025, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002610944063243938,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0028809736108952, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000017530784779823324,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0030507008913223, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005753923525628267,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0032204568963443, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000008684922005117958,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0033902416308227, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009490035430981776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0035600550996193, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000008710380605818421,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0037298973075977, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000034958916958571545,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.003899768259621, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009753787549840241,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.004069667960554, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000010576221196292857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0042395964152628, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000004209188738127126,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0044095536286128, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000016700166857554785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0045795396054717, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000016231463554124514,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0047495543507072, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000023028539278028114,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.004919597869188, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000016418046976773032,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0050896701657839, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003726698431828413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.005259771245365, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000009499186535455033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0054299011128027, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000008680931314444582,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0056000597729693, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000040005474910301175,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.005770247230737, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007190499111509974,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.00594046349098, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000013908068671065786,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.006110708558573, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000814020864257305,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.006280982438391, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005762151043749534,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.00645128513531, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000006745278477310458,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0066216166542072, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000018998557240346293,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0067919769999607, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009637430032316406,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.006962366177449, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012528654462453979,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0071327841915512, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003020578887843694,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.007303231047148, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000048693942586085655,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0074737067491204, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005224029937687454,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0076442113023503, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009361543551478456,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0078147447117207, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000865251323306195,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.007985306982115, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003252058756084308,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0081558981184175, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000009917232268060916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0083265181255139, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000007136047404162522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0084971670082898, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000017268683712243217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0086678447716324, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000006619954693673941,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0088385514204294, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000356545690151302,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0090092869595693, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000003717310013708818,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0091800513939415, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007062572406825526,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0093508447284363, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000001432141230342882,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0095216669679448, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000001566818801313411,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0096925181173586, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000011043695780393687,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0098633981815708, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005767317427160398,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0100343071654745, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000048354849784403835,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0102052450739643, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007015121289715441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0103762119119353, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000007161802873619573,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0105472076842836, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000010504659134084051,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.010718232395906, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)
tz: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[65], typing.Literal[2]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000010231869534531498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.22119921692859512, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005313807232301296,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.21509100668250825, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005426586044764942,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.20893488914970404, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000026020337682703143,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2027304885886756, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003661886830920417,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.19647742631093923, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000050008114075382227,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.19017532065792075, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000006554697808700811,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.18382378697766022, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005149396189997403,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.17742243760133536, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000027604408719539223,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.17097088181959963, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002561592821517568,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.16446872585873495, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000038967887440685524,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.15791557285661761, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000022088650680117402,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.15131102283849607, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000017204900005057594,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.14465467269257748, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000005763785158040174,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1379461161454243, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000006146598011714697,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.13118494373715683, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000021452399010158893,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.12437074279646176, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005224526916735663,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.11750309741540454, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005530240945009792,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.11058158842404442, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000047460497709066285,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.10360579336484954, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000020811956998712977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.09657528646691327, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003325048324577564,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.08948963861996584, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000022920689673580445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.08234841734818421, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000010614261758612887,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.07515118678379518, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000001167464604196626,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.06789750764047242, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002152447043447057,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.06058693718652419, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000035480066918496995,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.05321902921787114, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003392457164103672,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04579333403081165, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000035877873473605866,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.0383093983945747, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004801151707083219,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03076676552365587, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000000859650273368323,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.023164975049937975, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000047493026566356186,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.015503562994591547, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000028192701381719798,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.007782061739756485, dtype=xp.float64, device=device),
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
                    xp.full(
                        (),
                        0.00000000000000004229455495208723,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.007843097206447935, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000020530467874932267,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.015747708586685727, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000018124461803844703,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0237143166023579, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000021578125052084337,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.03174340749910265, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000011038442468719412,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.03983547133623, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000005327900898877614,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.047991002016632756, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000002011958971782554,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.05621049731693195, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000022934210303960824,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.06449445891785943, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002976174935473522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.07284339243487747, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000508832530424018,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.08125780744903965, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000040889548002981385,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.08973821753809319, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000020315852964578147,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.09828514030782587, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000004184587797682552,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.10689909742365744, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005298211318168963,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1155806146424807, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000014900036878700333,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.12433022184475073, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000005370737708558031,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.13314845306682632, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000012069701773647767,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1420358465335656, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000037613173622701076,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1509929446911764, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000009002941214515411,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.16002029424032516, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000004156742078931154,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.16911844616950444, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000005439076284168112,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1782879557886632, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000006415816207759217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1875293827631006, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000000589991778046089,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19684329114762478, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000039295715071105525,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20623024942098067, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000000042223555445971666,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2156908305205475, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002822851245069697,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2252256118773076, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000000000003104366491258746,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.234835175451091, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000366171795099051,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.24452010776609512, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000013050032175111173,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.25428099994668374, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000001541497933603795,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2641184477534664, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000003187472928105996,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.27403305161966096, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000000002133257464457841,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2840254166877415, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)


def fasttwosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    if True:  # scope
        out = s
        return out

    return out


def fastsum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    yh: utils.ShapedArray[Shape, Device, utils.float64],
    yl: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    yh = xp.asarray(yh, copy=True)
    yl = xp.asarray(yl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_sl = [sl]
            tmp = fasttwosum(xp, device, xh, yh, e_sl)
            sl = e_sl[0]

        sh = tmp

    e[0] = ((xl) + (yl)) + (sl)
    if True:  # scope
        out = sh
        return out

    return out


def muldd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    ch = xp.asarray(ch, copy=True)
    cl = xp.asarray(cl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = (((ch) * (xl)) + ((cl) * (xh))) + (
        utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    if True:  # scope
        out = ahhh
        return out

    return out


def mulddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    c = xp.asarray(c, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (c) * (xh)
    l[0] = ((c) * (xl)) + (utils.mul_add_float64(xp, c, xh, -(h)))
    if True:  # scope
        out = h
        return out

    return out


def opolydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[tuple[int, typing.Literal[2]], Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    n = xp.asarray(n, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = (n) - (xp.full((), 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch = utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0)
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1)
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                tmp: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp = (i := i - 1)
                if True:  # scope
                    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond = utils._cast_bool(
                        xp, (tmp) < (xp.full((), 0, dtype=xp.int32, device=device))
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

            if True:  # scope
                tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    l_cl = [cl]
                    tmp_0 = muldd(xp, device, xh, xl, ch, cl, l_cl)
                    cl = l_cl[0]

                ch = tmp_0

            if True:  # scope
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_cl = [cl]
                    tmp_0_1 = fastsum(
                        xp,
                        device,
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                        ),
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                        ),
                        ch,
                        cl,
                        e_cl,
                    )
                    cl = e_cl[0]

                ch = tmp_0_1

            if xp.all(r_break):
                break

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def opolyddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[tuple[int, typing.Literal[2]], Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    n = xp.asarray(n, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = (n) - (xp.full((), 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = fasttwosum(
            xp,
            device,
            utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0),
            l[0],
            l,
        )
        ch = tmp

    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = (
        utils._index_flat(xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1)
    ) + (l[0])
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0 = (i := i - 1)
                if True:  # scope
                    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond = utils._cast_bool(
                        xp, (tmp_0) < (xp.full((), 0, dtype=xp.int32, device=device))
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

            if True:  # scope
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    l_cl = [cl]
                    tmp_0_1 = mulddd(xp, device, ch, cl, x, l_cl)
                    cl = l_cl[0]

                ch = tmp_0_1

            if True:  # scope
                tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_cl = [cl]
                    tmp_0_0 = fastsum(
                        xp,
                        device,
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                        ),
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                        ),
                        ch,
                        cl,
                        e_cl,
                    )
                    cl = e_cl[0]

                ch = tmp_0_0

            if xp.all(r_break):
                break

    l[0] = cl
    if True:  # scope
        out = ch
        return out

    return out


def as_ldexp[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    i: utils.ShapedArray[Shape, Device, utils.int64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    i = xp.asarray(i, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    ix = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, ix))
        + (
            (xp.astype(i, xp.uint64))
            << (xp.full((), 52, dtype=xp.uint64, device=device))
        ),
    )
    if True:  # scope
        out = ix
        return out

    return out


def as_expm1_database[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    f: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    f = xp.asarray(f, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 37, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
    c: utils.ShapedArray[tuple[typing.Literal[38]], Device, utils.float64]
    c = utils.Constant.eval(xp, device, db)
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
            r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                (), dtype=xp.bool, device=device
            )
            r_break = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                r_break,
                ...,
            )
            while True:
                if True:  # scope
                    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda a, b: utils._cast_bool(xp, (a) > (b)),
                        cond_0,
                        ...,
                        a=a,
                        b=b,
                    )
                    if xp.any(cond_0):
                        if True:  # scope
                            r_break = utils._apply_where_with_out(
                                xp,
                                cond_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_break,
                                ...,
                            )
                            if xp.all(r_break):
                                break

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
                        lambda cond, r_break: (cond) & (~(r_break)),
                        cond,
                        ...,
                        cond=cond,
                        r_break=r_break,
                    )

                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda c, m, ix: utils._cast_bool(
                            xp,
                            (
                                utils._view_float64_as_uint64(
                                    xp,
                                    utils._index_flat(xp, c, xp.astype(m, xp.uint64)),
                                )
                            )
                            < (utils._view_float64_as_uint64(xp, ix)),
                        ),
                        cond_0_0,
                        ...,
                        c=c,
                        m=m,
                        ix=ix,
                    )
                    if True:  # scope
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond_0_0: cond_0_0,
                            cond_0_1,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1):
                            a = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda m: (
                                    (m)
                                    + (xp.full((), 1, dtype=xp.int32, device=device))
                                ),
                                a,
                                ...,
                                m=m,
                            )

                        cond = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond, r_break: (cond) & (~(r_break)),
                            cond,
                            ...,
                            cond=cond,
                            r_break=r_break,
                        )

                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond_0_0: ~(cond_0_0),
                            cond_0_1_0,
                            ...,
                            cond_0_0=cond_0_0,
                        )
                        if xp.any(cond_0_1_0):
                            if True:  # scope
                                cond_0_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda c, m, ix: utils._cast_bool(
                                        xp,
                                        (
                                            utils._view_float64_as_uint64(
                                                xp,
                                                utils._index_flat(
                                                    xp, c, xp.astype(m, xp.uint64)
                                                ),
                                            )
                                        )
                                        == (utils._view_float64_as_uint64(xp, ix)),
                                    ),
                                    cond_0_0_0,
                                    ...,
                                    c=c,
                                    m=m,
                                    ix=ix,
                                )
                                if True:  # scope
                                    cond_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda cond_0_0_0: cond_0_0_0,
                                        cond_0_1_2,
                                        ...,
                                        cond_0_0_0=cond_0_0_0,
                                    )
                                    if xp.any(cond_0_1_2):
                                        s2: utils.ShapedArray[
                                            tuple[typing.Literal[2]],
                                            Device,
                                            utils.uint64,
                                        ]
                                        s2 = xp.stack(
                                            [
                                                xp.full(
                                                    (),
                                                    8571910355427349843,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                ),
                                                xp.full(
                                                    (),
                                                    3078,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                ),
                                            ],
                                            axis=0,
                                        )
                                        s: utils.ShapedArray[
                                            Shape, Device, utils.uint64
                                        ] = xp.zeros((), dtype=xp.uint64, device=device)
                                        s = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda: xp.full(
                                                (),
                                                206401791260,
                                                dtype=xp.uint64,
                                                device=device,
                                            ),
                                            s,
                                            ...,
                                        )
                                        jf: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        jf = utils._apply_where_with_out(
                                            xp, cond_0_1_2, lambda f: f, jf, ..., f=f
                                        )
                                        dr: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        dr = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda s, m, jf: (
                                                utils._view_uint64_as_float64(
                                                    xp,
                                                    (
                                                        (
                                                            (s)
                                                            >> (xp.astype(m, xp.uint64))
                                                        )
                                                        << (
                                                            xp.full(
                                                                (),
                                                                63,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                    | (
                                                        (
                                                            (
                                                                (
                                                                    (
                                                                        utils._view_float64_as_uint64(
                                                                            xp, jf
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
                                                                & (
                                                                    xp.full(
                                                                        (),
                                                                        2047,
                                                                        dtype=xp.uint64,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            - (
                                                                xp.full(
                                                                    (),
                                                                    54,
                                                                    dtype=xp.uint64,
                                                                    device=device,
                                                                )
                                                            )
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
                                                )
                                            ),
                                            dr,
                                            ...,
                                            s=s,
                                            m=m,
                                            jf=jf,
                                        )
                                        t: utils.ShapedArray[
                                            Shape, Device, utils.uint64
                                        ] = xp.zeros((), dtype=xp.uint64, device=device)
                                        t = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda s2, m: (
                                                (
                                                    (
                                                        utils._index_flat(
                                                            xp,
                                                            s2,
                                                            xp.astype(
                                                                (m)
                                                                >> (
                                                                    xp.full(
                                                                        (),
                                                                        5,
                                                                        dtype=xp.int32,
                                                                        device=device,
                                                                    )
                                                                ),
                                                                xp.uint64,
                                                            ),
                                                        )
                                                    )
                                                    >> (
                                                        xp.astype(
                                                            (
                                                                (m)
                                                                << (
                                                                    xp.full(
                                                                        (),
                                                                        1,
                                                                        dtype=xp.int32,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            & (
                                                                xp.full(
                                                                    (),
                                                                    63,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        )
                                                    )
                                                )
                                                & (
                                                    xp.full(
                                                        (),
                                                        3,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            ),
                                            t,
                                            ...,
                                            s2=s2,
                                            m=m,
                                        )
                                        if True:  # scope
                                            k: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            k = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2,
                                                lambda: xp.full(
                                                    (),
                                                    -1,
                                                    dtype=xp.int64,
                                                    device=device,
                                                ),
                                                k,
                                                ...,
                                            )
                                            if True:  # scope
                                                break_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.ones(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                break_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    break_0,
                                                    ...,
                                                )
                                                while True:
                                                    if True:  # scope
                                                        cond_0_1_2_3: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2,
                                                            lambda k: utils._cast_bool(
                                                                xp,
                                                                (k)
                                                                > (
                                                                    xp.full(
                                                                        (),
                                                                        1,
                                                                        dtype=xp.int64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            cond_0_1_2_3,
                                                            ...,
                                                            k=k,
                                                        )
                                                        if xp.any(cond_0_1_2_3):
                                                            if True:  # scope
                                                                break_0 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3,
                                                                    lambda: xp.full(
                                                                        (),
                                                                        True,
                                                                        dtype=xp.bool,
                                                                        device=device,
                                                                    ),
                                                                    break_0,
                                                                    ...,
                                                                )
                                                                if xp.all(break_0):
                                                                    break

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
                                                            lambda cond_0_1_2, break_0: (
                                                                (cond_0_1_2)
                                                                & (~(break_0))
                                                            ),
                                                            cond_0_1_2,
                                                            ...,
                                                            cond_0_1_2=cond_0_1_2,
                                                            break_0=break_0,
                                                        )

                                                    if True:  # scope
                                                        r: utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                        r = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2,
                                                            lambda jf, k: (
                                                                utils._view_uint64_as_float64(
                                                                    xp,
                                                                    (
                                                                        utils._view_float64_as_uint64(
                                                                            xp, jf
                                                                        )
                                                                    )
                                                                    + (
                                                                        xp.astype(
                                                                            k, xp.uint64
                                                                        )
                                                                    ),
                                                                )
                                                            ),
                                                            r,
                                                            ...,
                                                            jf=jf,
                                                            k=k,
                                                        )
                                                        if True:  # scope
                                                            cond_0_1_2_3_0: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2,
                                                                lambda r, t: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            (
                                                                                utils._view_float64_as_uint64(
                                                                                    xp,
                                                                                    r,
                                                                                )
                                                                            )
                                                                            & (
                                                                                xp.full(
                                                                                    (),
                                                                                    3,
                                                                                    dtype=xp.uint64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        )
                                                                        == (t),
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_0,
                                                                ...,
                                                                r=r,
                                                                t=t,
                                                            )
                                                            if xp.any(cond_0_1_2_3_0):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_0,
                                                                        lambda r, dr: (
                                                                            (r) + (dr)
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                        r=r,
                                                                        dr=dr,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    True,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            r_return,
                                                                            ...,
                                                                        )
                                                                        if xp.all(
                                                                            r_return
                                                                        ):
                                                                            return out

                                                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_0,
                                                                            ...,
                                                                        )
                                                                        break_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    True,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            break_0,
                                                                            ...,
                                                                        )

                                                            cond_0_1_2 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2,
                                                                lambda cond_0_1_2, break_0: (
                                                                    (cond_0_1_2)
                                                                    & (~(break_0))
                                                                ),
                                                                cond_0_1_2,
                                                                ...,
                                                                cond_0_1_2=cond_0_1_2,
                                                                break_0=break_0,
                                                            )

                                                    k = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2,
                                                        lambda k: (
                                                            (k)
                                                            + (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.int64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        k,
                                                        ...,
                                                        k=k,
                                                    )
                                                    if xp.all(break_0):
                                                        break

                                                r_break = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2,
                                                    lambda r_break, r_return: (
                                                        (r_break) & (~(r_return))
                                                    ),
                                                    r_break,
                                                    ...,
                                                    r_break=r_break,
                                                    r_return=r_return,
                                                )
                                                cond_0_1_2 = (
                                                    utils._apply_where_with_out(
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
                                                )

                                        if True:  # scope
                                            r_break = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2,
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

                                            cond_0_1_2 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2,
                                                ...,
                                            )

                                    cond_0_1_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda cond_0_1_0, r_break: (
                                            (cond_0_1_0) & (~(r_break))
                                        ),
                                        cond_0_1_0,
                                        ...,
                                        cond_0_1_0=cond_0_1_0,
                                        r_break=r_break,
                                    )

                                if True:  # scope
                                    cond_0_1_2_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda cond_0_0_0: ~(cond_0_0_0),
                                        cond_0_1_2_0,
                                        ...,
                                        cond_0_0_0=cond_0_0_0,
                                    )
                                    if xp.any(cond_0_1_2_0):
                                        b = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda m: (
                                                (m)
                                                - (
                                                    xp.full(
                                                        (),
                                                        1,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                            ),
                                            b,
                                            ...,
                                            m=m,
                                        )

                                    cond_0_1_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda cond_0_1_0, r_break: (
                                            (cond_0_1_0) & (~(r_break))
                                        ),
                                        cond_0_1_0,
                                        ...,
                                        cond_0_1_0=cond_0_1_0,
                                        r_break=r_break,
                                    )

                        cond = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond, r_break: (cond) & (~(r_break)),
                            cond,
                            ...,
                            cond=cond,
                            r_break=r_break,
                        )

                m = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda a, b: (
                        ((a) + (b)) >> (xp.full((), 1, dtype=xp.int32, device=device))
                    ),
                    m,
                    ...,
                    a=a,
                    b=b,
                )
                if xp.all(r_break):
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
            out = utils._apply_where_with_out(xp, cond, lambda f: f, out, ..., f=f)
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


def as_expm1_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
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
                    (xp.abs(x)) < (xp.full((), 0.25, dtype=xp.float64, device=device)),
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
                    cl: utils.ShapedArray[
                        tuple[typing.Literal[6]], Device, utils.float64
                    ]
                    cl = xp.stack(
                        [
                            xp.full(
                                (),
                                0.00000000001147074559877144,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000007647163730401437,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000000000000047794758077432926,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000000000000002811458162324019,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000000015631408654506689,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000000000000000008220634658394565,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ],
                        axis=0,
                    )
                    ch: utils.ShapedArray[
                        tuple[typing.Literal[11], typing.Literal[2]],
                        Device,
                        utils.float64,
                    ]
                    ch = xp.stack(
                        [
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.16666666666666666,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000009251858538542969,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.041666666666666664,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000002312964634635329,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.008333333333333333,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.00000000000000000011564823173247946,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.001388888888888889,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.000000000000000000053005439427021786,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0001984126984126984,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.00000000000000000000017209547147978358,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0000248015873015873,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000000000021496993363906636,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0000027557319223985893,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.00000000000000000000018583040755160046,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0000002755731922398589,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000000000024805440528173178,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.000000025052108385441717,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.0000000000000000000000014639725357390741,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0000000020876756987867674,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.00000000000000000000000018498580855208408,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.00000000016059043836822621,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000000000000012583393781282993,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                        ],
                        axis=0,
                    )
                    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x, cl: (
                            (x)
                            * (
                                (utils._index_flat(xp, cl, 0))
                                + (
                                    (x)
                                    * (
                                        (utils._index_flat(xp, cl, 1))
                                        + (
                                            (x)
                                            * (
                                                (utils._index_flat(xp, cl, 2))
                                                + (
                                                    (x)
                                                    * (
                                                        (utils._index_flat(xp, cl, 3))
                                                        + (
                                                            (x)
                                                            * (
                                                                (
                                                                    utils._index_flat(
                                                                        xp, cl, 4
                                                                    )
                                                                )
                                                                + (
                                                                    (x)
                                                                    * (
                                                                        utils._index_flat(
                                                                            xp, cl, 5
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
                                )
                            )
                        ),
                        fl,
                        ...,
                        x=x,
                        cl=cl,
                    )
                    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        if True:  # scope
                            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_fl = [fl]
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x, ch, l_fl: opolyddd(
                                    xp,
                                    device,
                                    x,
                                    xp.full((), 11, dtype=xp.int32, device=device),
                                    ch,
                                    l_fl,
                                ),
                                tmp,
                                ...,
                                x=x,
                                ch=ch,
                                l_fl=l_fl,
                            )
                            fl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda l_fl: l_fl[0], fl, ..., l_fl=l_fl
                            )

                        fh = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp: tmp, fh, ..., tmp=tmp
                        )

                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_fl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0 = [fl]
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda fh, fl, x, l_fl_0: mulddd(
                                    xp, device, fh, fl, x, l_fl_0
                                ),
                                tmp_0,
                                ...,
                                fh=fh,
                                fl=fl,
                                x=x,
                                l_fl_0=l_fl_0,
                            )
                            fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_fl_0: l_fl_0[0],
                                fl,
                                ...,
                                l_fl_0=l_fl_0,
                            )

                        fh = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp_0: tmp_0, fh, ..., tmp_0=tmp_0
                        )

                    if True:  # scope
                        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_fl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0_1 = [fl]
                            tmp_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda fh, fl, x, l_fl_0_1: mulddd(
                                    xp, device, fh, fl, x, l_fl_0_1
                                ),
                                tmp_0_1,
                                ...,
                                fh=fh,
                                fl=fl,
                                x=x,
                                l_fl_0_1=l_fl_0_1,
                            )
                            fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_fl_0_1: l_fl_0_1[0],
                                fl,
                                ...,
                                l_fl_0_1=l_fl_0_1,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1: tmp_0_1,
                            fh,
                            ...,
                            tmp_0_1=tmp_0_1,
                        )

                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_fl_0_1_2: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0_1_2 = [fl]
                            tmp_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda fh, fl, x, l_fl_0_1_2: mulddd(
                                    xp, device, fh, fl, x, l_fl_0_1_2
                                ),
                                tmp_0_0,
                                ...,
                                fh=fh,
                                fl=fl,
                                x=x,
                                l_fl_0_1_2=l_fl_0_1_2,
                            )
                            fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_fl_0_1_2: l_fl_0_1_2[0],
                                fl,
                                ...,
                                l_fl_0_1_2=l_fl_0_1_2,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_0: tmp_0_0,
                            fh,
                            ...,
                            tmp_0_0=tmp_0_0,
                        )

                    hx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    hx = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x: (
                            (xp.full((), 0.5, dtype=xp.float64, device=device)) * (x)
                        ),
                        hx,
                        ...,
                        x=x,
                    )
                    x2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x2h = utils._apply_where_with_out(
                        xp, cond_0_1, lambda x, hx: (x) * (hx), x2h, ..., x=x, hx=hx
                    )
                    x2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x2l = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x, hx, x2h: utils.mul_add_float64(xp, x, hx, -(x2h)),
                        x2l,
                        ...,
                        x=x,
                        hx=hx,
                        x2h=x2h,
                    )
                    if True:  # scope
                        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_fl = [fl]
                            tmp_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x2h, x2l, fh, fl, e_fl: fastsum(
                                    xp, device, x2h, x2l, fh, fl, e_fl
                                ),
                                tmp_0_1_2,
                                ...,
                                x2h=x2h,
                                x2l=x2l,
                                fh=fh,
                                fl=fl,
                                e_fl=e_fl,
                            )
                            fl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda e_fl: e_fl[0], fl, ..., e_fl=e_fl
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1_2: tmp_0_1_2,
                            fh,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
                        )

                    v2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    v0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_v2: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_v2 = [v2]
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x, fh, e_v2: fasttwosum(xp, device, x, fh, e_v2),
                                tmp_0_0_1,
                                ...,
                                x=x,
                                fh=fh,
                                e_v2=e_v2,
                            )
                            v2 = utils._apply_where_with_out(
                                xp, cond_0_1, lambda e_v2: e_v2[0], v2, ..., e_v2=e_v2
                            )

                        v0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_0_1: tmp_0_0_1,
                            v0,
                            ...,
                            tmp_0_0_1=tmp_0_0_1,
                        )

                    v1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_v2_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_v2_0 = [v2]
                            tmp_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda v2, fl, e_v2_0: fasttwosum(
                                    xp, device, v2, fl, e_v2_0
                                ),
                                tmp_0_1_2_3,
                                ...,
                                v2=v2,
                                fl=fl,
                                e_v2_0=e_v2_0,
                            )
                            v2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda e_v2_0: e_v2_0[0],
                                v2,
                                ...,
                                e_v2_0=e_v2_0,
                            )

                        v1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1_2_3: tmp_0_1_2_3,
                            v1,
                            ...,
                            tmp_0_1_2_3=tmp_0_1_2_3,
                        )

                    if True:  # scope
                        tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_v1: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_v1 = [v1]
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda v0, v1, e_v1: fasttwosum(
                                    xp, device, v0, v1, e_v1
                                ),
                                tmp_0_0_1_2,
                                ...,
                                v0=v0,
                                v1=v1,
                                e_v1=e_v1,
                            )
                            v1 = utils._apply_where_with_out(
                                xp, cond_0_1, lambda e_v1: e_v1[0], v1, ..., e_v1=e_v1
                            )

                        v0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_0_1_2: tmp_0_0_1_2,
                            v0,
                            ...,
                            tmp_0_0_1_2=tmp_0_0_1_2,
                        )

                    if True:  # scope
                        tmp_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            e_v2_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_v2_0_1 = [v2]
                            tmp_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda v1, v2, e_v2_0_1: fasttwosum(
                                    xp, device, v1, v2, e_v2_0_1
                                ),
                                tmp_0_1_2_3_4,
                                ...,
                                v1=v1,
                                v2=v2,
                                e_v2_0_1=e_v2_0_1,
                            )
                            v2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda e_v2_0_1: e_v2_0_1[0],
                                v2,
                                ...,
                                e_v2_0_1=e_v2_0_1,
                            )

                        v1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                            v1,
                            ...,
                            tmp_0_1_2_3_4=tmp_0_1_2_3_4,
                        )

                    ix = utils._apply_where_with_out(
                        xp, cond_0_1, lambda v1: v1, ix, ..., v1=v1
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ix: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float64_as_uint64(xp, ix))
                                    & (
                                        xp.full(
                                            (),
                                            4503599627370495,
                                            dtype=xp.uint64,
                                            device=device,
                                        )
                                    )
                                )
                                == (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2,
                            ...,
                            ix=ix,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ix: utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, ix))
                                            << (
                                                xp.full(
                                                    (),
                                                    1,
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
                                    ix=ix,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        tmp_0_0_1_2_3: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        tmp_0_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda x, v0: as_expm1_database(
                                                xp, device, x, v0
                                            ),
                                            tmp_0_0_1_2_3,
                                            ...,
                                            x=x,
                                            v0=v0,
                                        )
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                                                out,
                                                ...,
                                                tmp_0_0_1_2_3=tmp_0_0_1_2_3,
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

                            v: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            v = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda v2: v2, v, ..., v2=v2
                            )
                            d: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                                (), dtype=xp.int64, device=device
                            )
                            d = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ix, v: xp.astype(
                                    (
                                        (
                                            xp.astype(
                                                (
                                                    (
                                                        xp.astype(
                                                            utils._view_float64_as_uint64(
                                                                xp, ix
                                                            ),
                                                            xp.int64,
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            63,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                ^ (
                                                    (
                                                        xp.astype(
                                                            utils._view_float64_as_uint64(
                                                                xp, v
                                                            ),
                                                            xp.int64,
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            63,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                                xp.uint64,
                                            )
                                        )
                                        << (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                                    xp.int64,
                                ),
                                d,
                                ...,
                                ix=ix,
                                v=v,
                            )
                            ix = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda ix, d: utils._view_uint64_as_float64(
                                    xp,
                                    (utils._view_float64_as_uint64(xp, ix))
                                    + (xp.astype(d, xp.uint64)),
                                ),
                                ix,
                                ...,
                                ix=ix,
                                d=d,
                            )
                            v1 = utils._apply_where_with_out(
                                xp, cond_0_1_2, lambda ix: ix, v1, ..., ix=ix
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
                            lambda v0, v1: (v0) + (v1),
                            out,
                            ...,
                            v0=v0,
                            v1=v1,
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
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    ch_0: utils.ShapedArray[
                        tuple[typing.Literal[7], typing.Literal[2]],
                        Device,
                        utils.float64,
                    ]
                    ch_0 = xp.stack(
                        [
                            xp.stack(
                                [
                                    xp.full((), 1, dtype=xp.float64, device=device),
                                    xp.full((), 0, dtype=xp.float64, device=device),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full((), 0.5, dtype=xp.float64, device=device),
                                    xp.full(
                                        (),
                                        0.0000000000000000000000000000022752803697148587,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.16666666666666666,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000009251858538539695,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.041666666666666664,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.000000000000000002311375602431149,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.008333333333333333,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        0.00000000000000000011645814375470794,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0013888888892440137,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.00000000000000000007022792706270539,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                            xp.stack(
                                [
                                    xp.full(
                                        (),
                                        0.0001984126983733902,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.full(
                                        (),
                                        -0.000000000000000000010602991841308864,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                ],
                                axis=0,
                            ),
                        ],
                        axis=0,
                    )
                    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    s = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (), 5909.278887481194, dtype=xp.float64, device=device
                        ),
                        s,
                        ...,
                    )
                    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda x, s: xp.round((x) * (s)),
                        t,
                        ...,
                        x=x,
                        s=s,
                    )
                    jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    jt = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda t: xp.astype(t, xp.int64), jt, ..., t=t
                    )
                    i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    i0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda jt: (
                            ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                            & (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        i0,
                        ...,
                        jt=jt,
                    )
                    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    i1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda jt: (
                            (jt) & (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        i1,
                        ...,
                        jt=jt,
                    )
                    ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    ie = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda jt: (
                            (jt) >> (xp.full((), 12, dtype=xp.int64, device=device))
                        ),
                        ie,
                        ...,
                        jt=jt,
                    )
                    t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t0h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i0: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t0),
                                xp.astype(i0, xp.uint64),
                            ),
                            1,
                        ),
                        t0h,
                        ...,
                        i0=i0,
                    )
                    t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t0l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i0: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t0),
                                xp.astype(i0, xp.uint64),
                            ),
                            0,
                        ),
                        t0l,
                        ...,
                        i0=i0,
                    )
                    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t1h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i1: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t1),
                                xp.astype(i1, xp.uint64),
                            ),
                            1,
                        ),
                        t1h,
                        ...,
                        i1=i1,
                    )
                    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t1l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i1: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t1),
                                xp.astype(i1, xp.uint64),
                            ),
                            0,
                        ),
                        t1l,
                        ...,
                        i1=i1,
                    )
                    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_tl = [tl]
                            tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda t0h, t0l, t1h, t1l, l_tl: muldd(
                                    xp, device, t0h, t0l, t1h, t1l, l_tl
                                ),
                                tmp_0_1_2_3_4_5,
                                ...,
                                t0h=t0h,
                                t0l=t0l,
                                t1h=t1h,
                                t1l=t1l,
                                l_tl=l_tl,
                            )
                            tl = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda l_tl: l_tl[0], tl, ..., l_tl=l_tl
                            )

                        th = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                            th,
                            ...,
                            tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
                        )

                    l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (), 0.00016922538588914904, dtype=xp.float64, device=device
                        ),
                        l2h,
                        ...,
                    )
                    l2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (),
                            0.000000000000010256140314162804,
                            dtype=xp.float64,
                            device=device,
                        ),
                        l2l,
                        ...,
                    )
                    l2ll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2ll = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (),
                            0.00000000000000000000000000000032042720746546034,
                            dtype=xp.float64,
                            device=device,
                        ),
                        l2ll,
                        ...,
                    )
                    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda x, l2h, t: (x) - ((l2h) * (t)),
                        dx,
                        ...,
                        x=x,
                        l2h=l2h,
                        t=t,
                    )
                    dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dxl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda l2l, t: (l2l) * (t),
                        dxl,
                        ...,
                        l2l=l2l,
                        t=t,
                    )
                    dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dxll = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda l2ll, t, l2l, dxl: (
                            ((l2ll) * (t)) + (utils.mul_add_float64(xp, l2l, t, -(dxl)))
                        ),
                        dxll,
                        ...,
                        l2ll=l2ll,
                        t=t,
                        l2l=l2l,
                        dxl=dxl,
                    )
                    dxh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dxh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda dx, dxl: (dx) + (dxl),
                        dxh,
                        ...,
                        dx=dx,
                        dxl=dxl,
                    )
                    dxl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda dx, dxh, dxl, dxll: (((dx) - (dxh)) + (dxl)) + (dxll),
                        dxl,
                        ...,
                        dx=dx,
                        dxh=dxh,
                        dxl=dxl,
                        dxll=dxll,
                    )
                    fl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_fl_0_1_2_3: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0_1_2_3 = [fl_0]
                            tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda dxh, dxl, ch_0, l_fl_0_1_2_3: opolydd(
                                    xp,
                                    device,
                                    dxh,
                                    dxl,
                                    xp.full((), 7, dtype=xp.int32, device=device),
                                    ch_0,
                                    l_fl_0_1_2_3,
                                ),
                                tmp_0_0_1_2_3_4,
                                ...,
                                dxh=dxh,
                                dxl=dxl,
                                ch_0=ch_0,
                                l_fl_0_1_2_3=l_fl_0_1_2_3,
                            )
                            fl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_fl_0_1_2_3: l_fl_0_1_2_3[0],
                                fl_0,
                                ...,
                                l_fl_0_1_2_3=l_fl_0_1_2_3,
                            )

                        fh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_0_1_2_3_4: tmp_0_0_1_2_3_4,
                            fh_0,
                            ...,
                            tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
                        )

                    if True:  # scope
                        tmp_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_fl_0_1_2_3_4: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0_1_2_3_4 = [fl_0]
                            tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda dxh, dxl, fh_0, fl_0, l_fl_0_1_2_3_4: muldd(
                                    xp, device, dxh, dxl, fh_0, fl_0, l_fl_0_1_2_3_4
                                ),
                                tmp_0_1_2_3_4_5_6,
                                ...,
                                dxh=dxh,
                                dxl=dxl,
                                fh_0=fh_0,
                                fl_0=fl_0,
                                l_fl_0_1_2_3_4=l_fl_0_1_2_3_4,
                            )
                            fl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_fl_0_1_2_3_4: l_fl_0_1_2_3_4[0],
                                fl_0,
                                ...,
                                l_fl_0_1_2_3_4=l_fl_0_1_2_3_4,
                            )

                        fh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                            fh_0,
                            ...,
                            tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
                        )

                    if True:  # scope
                        tmp_0_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_fl_0_1_2_3_4_5: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0_1_2_3_4_5 = [fl_0]
                            tmp_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda fh_0, fl_0, th, tl, l_fl_0_1_2_3_4_5: muldd(
                                    xp, device, fh_0, fl_0, th, tl, l_fl_0_1_2_3_4_5
                                ),
                                tmp_0_0_1_2_3_4_5,
                                ...,
                                fh_0=fh_0,
                                fl_0=fl_0,
                                th=th,
                                tl=tl,
                                l_fl_0_1_2_3_4_5=l_fl_0_1_2_3_4_5,
                            )
                            fl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_fl_0_1_2_3_4_5: l_fl_0_1_2_3_4_5[0],
                                fl_0,
                                ...,
                                l_fl_0_1_2_3_4_5=l_fl_0_1_2_3_4_5,
                            )

                        fh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_0_1_2_3_4_5: tmp_0_0_1_2_3_4_5,
                            fh_0,
                            ...,
                            tmp_0_0_1_2_3_4_5=tmp_0_0_1_2_3_4_5,
                        )

                    if True:  # scope
                        tmp_0_1_2_3_4_5_6_7: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            e_fl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_fl_0 = [fl_0]
                            tmp_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda th, tl, fh_0, fl_0, e_fl_0: fastsum(
                                    xp, device, th, tl, fh_0, fl_0, e_fl_0
                                ),
                                tmp_0_1_2_3_4_5_6_7,
                                ...,
                                th=th,
                                tl=tl,
                                fh_0=fh_0,
                                fl_0=fl_0,
                                e_fl_0=e_fl_0,
                            )
                            fl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda e_fl_0: e_fl_0[0],
                                fl_0,
                                ...,
                                e_fl_0=e_fl_0,
                            )

                        fh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3_4_5_6_7: tmp_0_1_2_3_4_5_6_7,
                            fh_0,
                            ...,
                            tmp_0_1_2_3_4_5_6_7=tmp_0_1_2_3_4_5_6_7,
                        )

                    off: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    off = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda ie: utils._view_uint64_as_float64(
                            xp,
                            (
                                xp.astype(
                                    (xp.full((), 3071, dtype=xp.int64, device=device))
                                    - (ie),
                                    xp.uint64,
                                )
                            )
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                        ),
                        off,
                        ...,
                        ie=ie,
                    )
                    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ie: utils._cast_bool(
                                xp,
                                (ie) < (xp.full((), 53, dtype=xp.int64, device=device)),
                            ),
                            cond_0_0,
                            ...,
                            ie=ie,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0: cond_0_0,
                                cond_0_1_2_0,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    tmp_0_0_1_2_3_4_5_6: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_e: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_e = [e]
                                        tmp_0_0_1_2_3_4_5_6 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0,
                                                lambda off, fh_0, e_e: fasttwosum(
                                                    xp, device, off, fh_0, e_e
                                                ),
                                                tmp_0_0_1_2_3_4_5_6,
                                                ...,
                                                off=off,
                                                fh_0=fh_0,
                                                e_e=e_e,
                                            )
                                        )
                                        e = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda e_e: e_e[0],
                                            e,
                                            ...,
                                            e_e=e_e,
                                        )

                                    fh_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda tmp_0_0_1_2_3_4_5_6: tmp_0_0_1_2_3_4_5_6,
                                        fh_0,
                                        ...,
                                        tmp_0_0_1_2_3_4_5_6=tmp_0_0_1_2_3_4_5_6,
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
                                lambda cond_0_0: ~(cond_0_0),
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    cond_0_1_0_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda ie: utils._cast_bool(
                                            xp,
                                            (ie)
                                            < (
                                                xp.full(
                                                    (),
                                                    104,
                                                    dtype=xp.int64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0,
                                        ...,
                                        ie=ie,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_0_0: cond_0_1_0_0,
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0):
                                            if True:  # scope
                                                tmp_0_0_1_2_3_4_5_6_7: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    e_e_0: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    e_e_0 = [e]
                                                    tmp_0_0_1_2_3_4_5_6_7 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0,
                                                            lambda fh_0, off, e_e_0: (
                                                                fasttwosum(
                                                                    xp,
                                                                    device,
                                                                    fh_0,
                                                                    off,
                                                                    e_e_0,
                                                                )
                                                            ),
                                                            tmp_0_0_1_2_3_4_5_6_7,
                                                            ...,
                                                            fh_0=fh_0,
                                                            off=off,
                                                            e_e_0=e_e_0,
                                                        )
                                                    )
                                                    e = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda e_e_0: e_e_0[0],
                                                        e,
                                                        ...,
                                                        e_e_0=e_e_0,
                                                    )

                                                fh_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda tmp_0_0_1_2_3_4_5_6_7: (
                                                        tmp_0_0_1_2_3_4_5_6_7
                                                    ),
                                                    fh_0,
                                                    ...,
                                                    tmp_0_0_1_2_3_4_5_6_7=tmp_0_0_1_2_3_4_5_6_7,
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

                                    if True:  # scope
                                        cond_0_1_2_3_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                            cond_0_1_2_3_0_1,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0_1):
                                            e = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda: xp.full(
                                                    (),
                                                    0,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                e,
                                                ...,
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

                    fl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda fl_0, e: (fl_0) + (e),
                        fl_0,
                        ...,
                        fl_0=fl_0,
                        e=e,
                    )
                    if True:  # scope
                        tmp_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            e_fl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_fl_0_1 = [fl_0]
                            tmp_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda fh_0, fl_0, e_fl_0_1: fasttwosum(
                                    xp, device, fh_0, fl_0, e_fl_0_1
                                ),
                                tmp_0_0_1_2_3_4_5_6_7_8,
                                ...,
                                fh_0=fh_0,
                                fl_0=fl_0,
                                e_fl_0_1=e_fl_0_1,
                            )
                            fl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda e_fl_0_1: e_fl_0_1[0],
                                fl_0,
                                ...,
                                e_fl_0_1=e_fl_0_1,
                            )

                        fh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_0_1_2_3_4_5_6_7_8: tmp_0_0_1_2_3_4_5_6_7_8,
                            fh_0,
                            ...,
                            tmp_0_0_1_2_3_4_5_6_7_8=tmp_0_0_1_2_3_4_5_6_7_8,
                        )

                    ix = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda fl_0: fl_0, ix, ..., fl_0=fl_0
                    )
                    d_0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    d_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda ix: (
                            (
                                (utils._view_float64_as_uint64(xp, ix))
                                + (xp.full((), 8, dtype=xp.uint64, device=device))
                            )
                            & (
                                xp.full(
                                    (), 4503599627370495, dtype=xp.uint64, device=device
                                )
                            )
                        ),
                        d_0,
                        ...,
                        ix=ix,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda d_0: utils._cast_bool(
                                xp,
                                (d_0)
                                <= (xp.full((), 8, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            d_0=d_0,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            if True:  # scope
                                tmp_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda x, fh_0: as_expm1_database(
                                        xp, device, x, fh_0
                                    ),
                                    tmp_0_1_2_3_4_5_6_7_8,
                                    ...,
                                    x=x,
                                    fh_0=fh_0,
                                )
                                fh_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda tmp_0_1_2_3_4_5_6_7_8: tmp_0_1_2_3_4_5_6_7_8,
                                    fh_0,
                                    ...,
                                    tmp_0_1_2_3_4_5_6_7_8=tmp_0_1_2_3_4_5_6_7_8,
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
                        tmp_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        tmp_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda fh_0, ie: as_ldexp(xp, device, fh_0, ie),
                            tmp_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            fh_0=fh_0,
                            ie=ie,
                        )
                        fh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3_4_5_6_7_8_9: tmp_0_1_2_3_4_5_6_7_8_9,
                            fh_0,
                            ...,
                            tmp_0_1_2_3_4_5_6_7_8_9=tmp_0_1_2_3_4_5_6_7_8_9,
                        )

                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_1_0, lambda fh_0: fh_0, out, ..., fh_0=fh_0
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


def expm1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded e^x-1 function for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = expm1_impl(xp, device, x)
    return out


def expm1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    aix: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    aix = (utils._view_float64_as_uint64(xp, ix)) & (
        xp.full((), 9223372036854775807, dtype=xp.uint64, device=device)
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
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    < (
                        xp.full((), 4598175219545276416, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                aix=aix,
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
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda aix: utils._cast_bool(
                                xp,
                                (aix)
                                < (
                                    xp.full(
                                        (),
                                        4368491638549381120,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            aix=aix,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda aix: utils._cast_bool(
                                        xp,
                                        (aix)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    aix=aix,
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

                            res: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            res = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda x: utils.mul_add_float64(
                                    xp,
                                    xp.full(
                                        (),
                                        0.00000000000000005551115123125783,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.abs(x),
                                    x,
                                ),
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

                    sx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    sx = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x: (
                            (xp.full((), 128, dtype=xp.float64, device=device)) * (x)
                        ),
                        sx,
                        ...,
                        x=x,
                    )
                    fx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fx = utils._apply_where_with_out(
                        xp, cond_0_1, lambda sx: xp.round(sx), fx, ..., sx=sx
                    )
                    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z = utils._apply_where_with_out(
                        xp, cond_0_1, lambda sx, fx: (sx) - (fx), z, ..., sx=sx, fx=fx
                    )
                    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z2 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda z: (z) * (z), z2, ..., z=z
                    )
                    i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    i = utils._apply_where_with_out(
                        xp, cond_0_1, lambda fx: xp.astype(fx, xp.int64), i, ..., fx=fx
                    )
                    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda i: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, tz),
                                xp.astype(
                                    (i)
                                    + (xp.full((), 32, dtype=xp.int64, device=device)),
                                    xp.uint64,
                                ),
                            ),
                            1,
                        ),
                        th,
                        ...,
                        i=i,
                    )
                    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda i: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, tz),
                                xp.astype(
                                    (i)
                                    + (xp.full((), 32, dtype=xp.int64, device=device)),
                                    xp.uint64,
                                ),
                            ),
                            0,
                        ),
                        tl,
                        ...,
                        i=i,
                    )
                    c: utils.ShapedArray[
                        tuple[typing.Literal[6]], Device, utils.float64
                    ]
                    c = xp.stack(
                        [
                            xp.full((), 0.0078125, dtype=xp.float64, device=device),
                            xp.full(
                                (), 0.000030517578125, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (),
                                0.00000007947285970050844,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000015522042910260805,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000024253205264225237,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000000031579677127348593,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ],
                        axis=0,
                    )
                    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z, c: (z) * (utils._index_flat(xp, c, 0)),
                        fh,
                        ...,
                        z=z,
                        c=c,
                    )
                    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z2, c, z: (
                            (z2)
                            * (
                                (
                                    (utils._index_flat(xp, c, 1))
                                    + ((z) * (utils._index_flat(xp, c, 2)))
                                )
                                + (
                                    (z2)
                                    * (
                                        (utils._index_flat(xp, c, 3))
                                        + (
                                            (z)
                                            * (
                                                (utils._index_flat(xp, c, 4))
                                                + ((z) * (utils._index_flat(xp, c, 5)))
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        fl,
                        ...,
                        z2=z2,
                        c=c,
                        z=z,
                    )
                    e0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    e0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda: xp.full(
                            (),
                            0.00000000000000000004404571325722362,
                            dtype=xp.float64,
                            device=device,
                        ),
                        e0,
                        ...,
                    )
                    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    eps = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda z2, e0: (
                            ((z2) * (e0))
                            + (
                                xp.full(
                                    (),
                                    0.00000000000000000000000000000004930380657631324,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        ),
                        eps,
                        ...,
                        z2=z2,
                        e0=e0,
                    )
                    rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        if True:  # scope
                            e_rl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_rl = [rl]
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda th, fh, e_rl: fasttwosum(
                                    xp, device, th, fh, e_rl
                                ),
                                tmp,
                                ...,
                                th=th,
                                fh=fh,
                                e_rl=e_rl,
                            )
                            rl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda e_rl: e_rl[0], rl, ..., e_rl=e_rl
                            )

                        rh = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp: tmp, rh, ..., tmp=tmp
                        )

                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda rl, tl, fl: (rl) + ((tl) + (fl)),
                        rl,
                        ...,
                        rl=rl,
                        tl=tl,
                        fl=fl,
                    )
                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_fl = [fl]
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda th, tl, fh, fl, l_fl: muldd(
                                    xp, device, th, tl, fh, fl, l_fl
                                ),
                                tmp_0,
                                ...,
                                th=th,
                                tl=tl,
                                fh=fh,
                                fl=fl,
                                l_fl=l_fl,
                            )
                            fl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda l_fl: l_fl[0], fl, ..., l_fl=l_fl
                            )

                        fh = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp_0: tmp_0, fh, ..., tmp_0=tmp_0
                        )

                    if True:  # scope
                        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_fl = [fl]
                            tmp_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda rh, rl, fh, fl, e_fl: fastsum(
                                    xp, device, rh, rl, fh, fl, e_fl
                                ),
                                tmp_0_1,
                                ...,
                                rh=rh,
                                rl=rl,
                                fh=fh,
                                fl=fl,
                                e_fl=e_fl,
                            )
                            fl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda e_fl: e_fl[0], fl, ..., e_fl=e_fl
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1: tmp_0_1,
                            fh,
                            ...,
                            tmp_0_1=tmp_0_1,
                        )

                    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda fh, fl, eps: (fh) + ((fl) + (eps)),
                        ub,
                        ...,
                        fh=fh,
                        fl=fl,
                        eps=eps,
                    )
                    lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda fh, fl, eps: (fh) + ((fl) - (eps)),
                        lb,
                        ...,
                        fh=fh,
                        fl=fl,
                        eps=eps,
                    )
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                            cond_0_1_2_0,
                            ...,
                            ub=ub,
                            lb=lb,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                tmp_0_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: as_expm1_accurate(xp, device, x),
                                    tmp_0_0,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda tmp_0_0: tmp_0_0,
                                        out,
                                        ...,
                                        tmp_0_0=tmp_0_0,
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

                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_1, lambda lb: lb, out, ..., lb=lb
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
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda aix: utils._cast_bool(
                                xp,
                                (aix)
                                >= (
                                    xp.full(
                                        (),
                                        4649454530587146736,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            aix=aix,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda aix: utils._cast_bool(
                                        xp,
                                        (aix)
                                        > (
                                            xp.full(
                                                (),
                                                9218868437227405312,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0,
                                    ...,
                                    aix=aix,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda x: (x) + (x),
                                            out,
                                            ...,
                                            x=x,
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

                            if True:  # scope
                                cond_0_1_2_3_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda aix: utils._cast_bool(
                                        xp,
                                        (aix)
                                        == (
                                            xp.full(
                                                (),
                                                9218868437227405312,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0_1,
                                    ...,
                                    aix=aix,
                                )
                                if xp.any(cond_0_1_2_3_0_1):
                                    if True:  # scope
                                        cond_0_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda ix: utils._cast_bool(
                                                xp,
                                                (
                                                    (
                                                        utils._view_float64_as_uint64(
                                                            xp, ix
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            63,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                != (
                                                    xp.full(
                                                        (),
                                                        0,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_0,
                                            ...,
                                            ix=ix,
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
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_0: cond_0_0,
                                                    cond_0_1_2_3_4,
                                                    ...,
                                                    cond_0_0=cond_0_0,
                                                )
                                            )
                                            if xp.any(cond_0_1_2_3_4):
                                                if True:  # scope
                                                    out = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda: xp.full(
                                                            (),
                                                            -1,
                                                            dtype=xp.float64,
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

                                            cond_0_1_2_3_0_1 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_1_2_3_0_1, r_return: (
                                                        (cond_0_1_2_3_0_1)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                    cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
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
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_0: ~(cond_0_0),
                                                    cond_0_1_2_3_4_0,
                                                    ...,
                                                    cond_0_0=cond_0_0,
                                                )
                                            )
                                            if xp.any(cond_0_1_2_3_4_0):
                                                if True:  # scope
                                                    out = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0,
                                                        lambda x: x,
                                                        out,
                                                        ...,
                                                        x=x,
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

                                            cond_0_1_2_3_0_1 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda cond_0_1_2_3_0_1, r_return: (
                                                        (cond_0_1_2_3_0_1)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1,
                                                    ...,
                                                    cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                    r_return=r_return,
                                                )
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

                            if True:  # scope
                                cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda ix: utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, ix))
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
                                    cond_0_1_2_3_0_1_2,
                                    ...,
                                    ix=ix,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2):
                                    z_0: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    z_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_0_1_2,
                                        lambda: xp.full(
                                            (),
                                            89884656743115800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        z_0,
                                        ...,
                                    )
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2,
                                            lambda z_0: (z_0) * (z_0),
                                            out,
                                            ...,
                                            z_0=z_0,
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
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ix: utils._cast_bool(
                                xp,
                                (utils._view_float64_as_uint64(xp, ix))
                                >= (
                                    xp.full(
                                        (),
                                        13853739099206662138,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            ix=ix,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda ix: utils._cast_bool(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, ix))
                                        >= (
                                            xp.full(
                                                (),
                                                13853836650999914722,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_0_1_2_3,
                                    ...,
                                    ix=ix,
                                )
                                if xp.any(cond_0_1_2_3_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2_3,
                                            lambda: xp.full(
                                                (), -1, dtype=xp.float64, device=device
                                            ),
                                            out,
                                            ...,
                                        )
                                        if True:  # scope
                                            r_return = utils._apply_where_with_out(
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
                                            if xp.all(r_return):
                                                return out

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

                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda x: (
                                        (
                                            (
                                                (
                                                    (
                                                        xp.full(
                                                            (),
                                                            36.7368005696771,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (x)
                                                )
                                                + (
                                                    xp.full(
                                                        (),
                                                        0.0000000000000006739832990259606,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            * (
                                                xp.full(
                                                    (),
                                                    0.00000000000000008008566259537294,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        - (
                                            xp.full(
                                                (),
                                                0.9999999999999999,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    ),
                                    out,
                                    ...,
                                    x=x,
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

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda cond_0_1_0, r_return: (cond_0_1_0) & (~(r_return)),
                            cond_0_1_0,
                            ...,
                            cond_0_1_0=cond_0_1_0,
                            r_return=r_return,
                        )

                    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    s = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (), 5909.278887481194, dtype=xp.float64, device=device
                        ),
                        s,
                        ...,
                    )
                    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda x, s: xp.round((x) * (s)),
                        t,
                        ...,
                        x=x,
                        s=s,
                    )
                    jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    jt = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda t: xp.astype(t, xp.int64), jt, ..., t=t
                    )
                    i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    i0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda jt: (
                            ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                            & (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        i0,
                        ...,
                        jt=jt,
                    )
                    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    i1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda jt: (
                            (jt) & (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        i1,
                        ...,
                        jt=jt,
                    )
                    ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    ie = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda jt: (
                            (jt) >> (xp.full((), 12, dtype=xp.int64, device=device))
                        ),
                        ie,
                        ...,
                        jt=jt,
                    )
                    t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t0h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i0: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t0),
                                xp.astype(i0, xp.uint64),
                            ),
                            1,
                        ),
                        t0h,
                        ...,
                        i0=i0,
                    )
                    t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t0l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i0: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t0),
                                xp.astype(i0, xp.uint64),
                            ),
                            0,
                        ),
                        t0l,
                        ...,
                        i0=i0,
                    )
                    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t1h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i1: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t1),
                                xp.astype(i1, xp.uint64),
                            ),
                            1,
                        ),
                        t1h,
                        ...,
                        i1=i1,
                    )
                    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t1l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i1: utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, t1),
                                xp.astype(i1, xp.uint64),
                            ),
                            0,
                        ),
                        t1l,
                        ...,
                        i1=i1,
                    )
                    tl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    th_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_tl = [tl_0]
                            tmp_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda t0h, t0l, t1h, t1l, l_tl: muldd(
                                    xp, device, t0h, t0l, t1h, t1l, l_tl
                                ),
                                tmp_0_1_2,
                                ...,
                                t0h=t0h,
                                t0l=t0l,
                                t1h=t1h,
                                t1l=t1l,
                                l_tl=l_tl,
                            )
                            tl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_tl: l_tl[0],
                                tl_0,
                                ...,
                                l_tl=l_tl,
                            )

                        th_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2: tmp_0_1_2,
                            th_0,
                            ...,
                            tmp_0_1_2=tmp_0_1_2,
                        )

                    l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (), 0.00016922538588914904, dtype=xp.float64, device=device
                        ),
                        l2h,
                        ...,
                    )
                    l2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    l2l = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda: xp.full(
                            (),
                            0.000000000000010256140314162804,
                            dtype=xp.float64,
                            device=device,
                        ),
                        l2l,
                        ...,
                    )
                    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda x, l2h, t, l2l: ((x) - ((l2h) * (t))) + ((l2l) * (t)),
                        dx,
                        ...,
                        x=x,
                        l2h=l2h,
                        t=t,
                        l2l=l2l,
                    )
                    dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dx2 = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda dx: (dx) * (dx), dx2, ..., dx=dx
                    )
                    ch: utils.ShapedArray[
                        tuple[typing.Literal[4]], Device, utils.float64
                    ]
                    ch = xp.stack(
                        [
                            xp.full((), 1, dtype=xp.float64, device=device),
                            xp.full((), 0.5, dtype=xp.float64, device=device),
                            xp.full(
                                (), 0.16666666674124284, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (), 0.04166666665427057, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    )
                    p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    p = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda ch, dx, dx2: (
                            (
                                (utils._index_flat(xp, ch, 0))
                                + ((dx) * (utils._index_flat(xp, ch, 1)))
                            )
                            + (
                                (dx2)
                                * (
                                    (utils._index_flat(xp, ch, 2))
                                    + ((dx) * (utils._index_flat(xp, ch, 3)))
                                )
                            )
                        ),
                        p,
                        ...,
                        ch=ch,
                        dx=dx,
                        dx2=dx2,
                    )
                    fh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fh_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda th_0: th_0, fh_0, ..., th_0=th_0
                    )
                    tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tx = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda th_0, dx: (th_0) * (dx),
                        tx,
                        ...,
                        th_0=th_0,
                        dx=dx,
                    )
                    fl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    fl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda tl_0, tx, p: (tl_0) + ((tx) * (p)),
                        fl_0,
                        ...,
                        tl_0=tl_0,
                        tx=tx,
                        p=p,
                    )
                    eps_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    eps_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda th_0: (
                            (
                                xp.full(
                                    (),
                                    0.000000000000000000164,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (th_0)
                        ),
                        eps_0,
                        ...,
                        th_0=th_0,
                    )
                    off: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    off = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda ie: utils._view_uint64_as_float64(
                            xp,
                            (
                                xp.astype(
                                    (xp.full((), 3071, dtype=xp.int64, device=device))
                                    - (ie),
                                    xp.uint64,
                                )
                            )
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                        ),
                        off,
                        ...,
                        ie=ie,
                    )
                    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ie: utils._cast_bool(
                                xp,
                                (ie) < (xp.full((), 53, dtype=xp.int64, device=device)),
                            ),
                            cond_0_0_0,
                            ...,
                            ie=ie,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0_0: cond_0_0_0,
                                cond_0_1_2_0_1_2_3,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3):
                                if True:  # scope
                                    tmp_0_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_e: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_e = [e]
                                        tmp_0_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda off, fh_0, e_e: fasttwosum(
                                                xp, device, off, fh_0, e_e
                                            ),
                                            tmp_0_0_1,
                                            ...,
                                            off=off,
                                            fh_0=fh_0,
                                            e_e=e_e,
                                        )
                                        e = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda e_e: e_e[0],
                                            e,
                                            ...,
                                            e_e=e_e,
                                        )

                                    fh_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda tmp_0_0_1: tmp_0_0_1,
                                        fh_0,
                                        ...,
                                        tmp_0_0_1=tmp_0_0_1,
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
                            cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_0_0: ~(cond_0_0_0),
                                cond_0_1_2_0_1_2_3_4,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4):
                                if True:  # scope
                                    cond_0_1_0_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4,
                                        lambda ie: utils._cast_bool(
                                            xp,
                                            (ie)
                                            < (
                                                xp.full(
                                                    (),
                                                    75,
                                                    dtype=xp.int64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0,
                                        ...,
                                        ie=ie,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4,
                                                lambda cond_0_1_0_0: cond_0_1_0_0,
                                                cond_0_1_2_3_0_1_2_3_4,
                                                ...,
                                                cond_0_1_0_0=cond_0_1_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4):
                                            if True:  # scope
                                                tmp_0_0_1_2: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    e_e_0: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    e_e_0 = [e]
                                                    tmp_0_0_1_2 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1_2_3_4,
                                                            lambda fh_0, off, e_e_0: (
                                                                fasttwosum(
                                                                    xp,
                                                                    device,
                                                                    fh_0,
                                                                    off,
                                                                    e_e_0,
                                                                )
                                                            ),
                                                            tmp_0_0_1_2,
                                                            ...,
                                                            fh_0=fh_0,
                                                            off=off,
                                                            e_e_0=e_e_0,
                                                        )
                                                    )
                                                    e = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3_4,
                                                        lambda e_e_0: e_e_0[0],
                                                        e,
                                                        ...,
                                                        e_e_0=e_e_0,
                                                    )

                                                fh_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3_4,
                                                    lambda tmp_0_0_1_2: tmp_0_0_1_2,
                                                    fh_0,
                                                    ...,
                                                    tmp_0_0_1_2=tmp_0_0_1_2,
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
                                        cond_0_1_2_3_0_1_2_3_4_5: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3_4_5 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4,
                                                lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                                cond_0_1_2_3_0_1_2_3_4_5,
                                                ...,
                                                cond_0_1_0_0=cond_0_1_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                                            e = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3_4_5,
                                                lambda: xp.full(
                                                    (),
                                                    0,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                e,
                                                ...,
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

                    fl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda fl_0, e: (fl_0) + (e),
                        fl_0,
                        ...,
                        fl_0=fl_0,
                        e=e,
                    )
                    ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda fh_0, fl_0, eps_0: (fh_0) + ((fl_0) + (eps_0)),
                        ub_0,
                        ...,
                        fh_0=fh_0,
                        fl_0=fl_0,
                        eps_0=eps_0,
                    )
                    lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda fh_0, fl_0, eps_0: (fh_0) + ((fl_0) - (eps_0)),
                        lb_0,
                        ...,
                        fh_0=fh_0,
                        fl_0=fl_0,
                        eps_0=eps_0,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ub_0, lb_0: utils._cast_bool(xp, (ub_0) != (lb_0)),
                            cond_0_1_2_0_1_2_3_4_5,
                            ...,
                            ub_0=ub_0,
                            lb_0=lb_0,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5):
                            if True:  # scope
                                tmp_0_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda x: as_expm1_accurate(xp, device, x),
                                    tmp_0_0_1_2_3,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3_4_5,
                                        lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                                        out,
                                        ...,
                                        tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3_4_5,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_2_0_1_2_3_4_5 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3_4_5,
                                                lambda: xp.full(
                                                    (),
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2_0_1_2_3_4_5,
                                                ...,
                                            )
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
                        tmp_0_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda lb_0, ie: as_ldexp(xp, device, lb_0, ie),
                            tmp_0_0_1_2_3_4,
                            ...,
                            lb_0=lb_0,
                            ie=ie,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda tmp_0_0_1_2_3_4: tmp_0_0_1_2_3_4,
                                out,
                                ...,
                                tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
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
