# Correctly rounded 10^x exponential function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/exp10/exp10.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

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
    l[0] = (((cl) * (xh)) + ((ch) * (xl))) + (
        utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    if True:  # scope
        out = ahhh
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

            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            th = (ch) + (
                utils._index_flat(
                    xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                )
            )
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tl = (
                (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                    )
                )
                - (th)
            ) + (ch)
            ch = th
            cl = (cl) + (
                (tl)
                + (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                    )
                )
            )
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


def as_todenormal[Shape: tuple[int, ...], Device: utils.Device](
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
    ix = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, ix))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device)),
    )
    if True:  # scope
        out = ix
        return out

    return out


def as_exp10_database[Shape: tuple[int, ...], Device: utils.Device](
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
    db: utils.ShapedArray[tuple[typing.Literal[49]], Device, utils.float64]
    db = xp.stack(
        [
            xp.full((), 0.0007364605311275651, dtype=xp.float64, device=device),
            xp.full((), 0.0014505068037747198, dtype=xp.float64, device=device),
            xp.full((), 0.0015977584647815055, dtype=xp.float64, device=device),
            xp.full((), 0.007513367657211573, dtype=xp.float64, device=device),
            xp.full((), 0.012232686966359051, dtype=xp.float64, device=device),
            xp.full((), 0.02332985862011024, dtype=xp.float64, device=device),
            xp.full((), 0.03582303488601718, dtype=xp.float64, device=device),
            xp.full((), 0.05012845490368938, dtype=xp.float64, device=device),
            xp.full((), 0.05953461944860893, dtype=xp.float64, device=device),
            xp.full((), 0.2684332529078538, dtype=xp.float64, device=device),
            xp.full((), 0.4414850852827455, dtype=xp.float64, device=device),
            xp.full((), 0.46076371772845026, dtype=xp.float64, device=device),
            xp.full((), 0.5623012489460103, dtype=xp.float64, device=device),
            xp.full((), 0.6604966849318432, dtype=xp.float64, device=device),
            xp.full((), 1.1159604077800511, dtype=xp.float64, device=device),
            xp.full((), 1.4607637177284503, dtype=xp.float64, device=device),
            xp.full((), 1.6397630472104643, dtype=xp.float64, device=device),
            xp.full((), 1.797618453838866, dtype=xp.float64, device=device),
            xp.full((), 3.863966482921384, dtype=xp.float64, device=device),
            xp.full((), 4.708287458043986, dtype=xp.float64, device=device),
            xp.full((), 24.56401351820388, dtype=xp.float64, device=device),
            xp.full((), 74.58761661405285, dtype=xp.float64, device=device),
            xp.full((), 230.94426408279878, dtype=xp.float64, device=device),
            xp.full((), -0.000038846252234572564, dtype=xp.float64, device=device),
            xp.full((), -0.00003913983282567077, dtype=xp.float64, device=device),
            xp.full((), -0.00004256052144087184, dtype=xp.float64, device=device),
            xp.full((), -0.00004691376711863881, dtype=xp.float64, device=device),
            xp.full((), -0.00006656924445567075, dtype=xp.float64, device=device),
            xp.full((), -0.00011539663640418542, dtype=xp.float64, device=device),
            xp.full((), -0.00018048137861368554, dtype=xp.float64, device=device),
            xp.full((), -0.0003393854240296026, dtype=xp.float64, device=device),
            xp.full((), -0.0003983436214502109, dtype=xp.float64, device=device),
            xp.full((), -0.00045885361041403806, dtype=xp.float64, device=device),
            xp.full((), -0.0006341499939259991, dtype=xp.float64, device=device),
            xp.full((), -0.0009124905646964254, dtype=xp.float64, device=device),
            xp.full((), -0.001875655562522814, dtype=xp.float64, device=device),
            xp.full((), -0.007674779510465974, dtype=xp.float64, device=device),
            xp.full((), -0.013314973137858817, dtype=xp.float64, device=device),
            xp.full((), -0.019261606163466862, dtype=xp.float64, device=device),
            xp.full((), -0.02118803680797971, dtype=xp.float64, device=device),
            xp.full((), -0.10395724288069548, dtype=xp.float64, device=device),
            xp.full((), -0.22039948306237964, dtype=xp.float64, device=device),
            xp.full((), -0.3349578431886918, dtype=xp.float64, device=device),
            xp.full((), -0.4376987510539897, dtype=xp.float64, device=device),
            xp.full((), -0.5392362822715497, dtype=xp.float64, device=device),
            xp.full((), -0.9091908472231233, dtype=xp.float64, device=device),
            xp.full((), -6.661465901292746, dtype=xp.float64, device=device),
            xp.full((), -20.80192488353596, dtype=xp.float64, device=device),
            xp.full((), -118.588931447397, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    idb: utils.ShapedArray[tuple[typing.Literal[49]], Device, utils.float64]
    idb = db
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 48, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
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

                t: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                t = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda idb, m: utils._view_float64_as_uint64(
                        xp, utils._index_flat(xp, idb, xp.astype(m, xp.uint64))
                    ),
                    t,
                    ...,
                    idb=idb,
                    m=m,
                )
                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda t, ix: utils._cast_bool(
                            xp, (t) < (utils._view_float64_as_uint64(xp, ix))
                        ),
                        cond_0_0,
                        ...,
                        t=t,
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
                                    lambda t, ix: utils._cast_bool(
                                        xp,
                                        (t) == (utils._view_float64_as_uint64(xp, ix)),
                                    ),
                                    cond_0_0_0,
                                    ...,
                                    t=t,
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
                                                    9129780463232083910,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                ),
                                                xp.full(
                                                    (),
                                                    14899943905,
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
                                                371470981966157,
                                                dtype=xp.uint64,
                                                device=device,
                                            ),
                                            s,
                                            ...,
                                        )
                                        d: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        d = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda s, m: utils._view_uint64_as_float64(
                                                xp,
                                                (
                                                    (
                                                        (
                                                            (s)
                                                            >> (xp.astype(m, xp.uint64))
                                                        )
                                                        & (
                                                            xp.full(
                                                                (),
                                                                1,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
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
                                                    xp.full(
                                                        (),
                                                        4363988038922010624,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            d,
                                            ...,
                                            s=s,
                                            m=m,
                                        )
                                        jf: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        jf = utils._apply_where_with_out(
                                            xp, cond_0_1_2, lambda f: f, jf, ..., f=f
                                        )
                                        p: utils.ShapedArray[
                                            Shape, Device, utils.uint64
                                        ] = xp.zeros((), dtype=xp.uint64, device=device)
                                        p = utils._apply_where_with_out(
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
                                                                xp.full(
                                                                    (),
                                                                    2,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            )
                                                            * (
                                                                (m)
                                                                & (
                                                                    xp.full(
                                                                        (),
                                                                        31,
                                                                        dtype=xp.int32,
                                                                        device=device,
                                                                    )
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
                                            p,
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
                                                                lambda r, p: (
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
                                                                        == (p),
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_0,
                                                                ...,
                                                                r=r,
                                                                p=p,
                                                            )
                                                            if xp.any(cond_0_1_2_3_0):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_0,
                                                                        lambda r, d: (
                                                                            (r) + (d)
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                        r=r,
                                                                        d=d,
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
                        ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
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


def as_exp10_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c: utils.ShapedArray[
        tuple[typing.Literal[6], typing.Literal[2]], Device, utils.float64
    ]
    c = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000021707562233820662,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.650949055239199, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000020935887830501475,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.034678592293476, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000001673822301795714,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.171255148912267, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000006627676914237881,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5393829293564817, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004348239792565992,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.20699584875639732, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007098878836043966,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = xp.round(
        (xp.full((), 13606.617476658635, dtype=xp.float64, device=device)) * (x)
    )
    jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    jt = xp.astype(t, xp.int64)
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i1 = (jt) & (xp.full((), 63, dtype=xp.int64, device=device))
    i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i0 = ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device))) & (
        xp.full((), 63, dtype=xp.int64, device=device)
    )
    ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    ie = (jt) >> (xp.full((), 12, dtype=xp.int64, device=device))
    t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t0h = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, t0), xp.astype(i0, xp.uint64)
        ),
        1,
    )
    t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t0l = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, t0), xp.astype(i0, xp.uint64)
        ),
        0,
    )
    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1h = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, t1), xp.astype(i1, xp.uint64)
        ),
        1,
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1l = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, t1), xp.astype(i1, xp.uint64)
        ),
        0,
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl = [tl]
            tmp = muldd(xp, device, t0h, t0l, t1h, t1l, l_tl)
            tl = l_tl[0]

        th = tmp

    l0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l0 = xp.full((), 0.00007349365125719487, dtype=xp.float64, device=device)
    l1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l1 = xp.full((), -0.00000000000002795678930181113, dtype=xp.float64, device=device)
    l2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2 = xp.full(
        (),
        -0.00000000000000000000000000000065950754538526695,
        dtype=xp.float64,
        device=device,
    )
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx = (x) - ((l0) * (t))
    dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxl = (l1) * (t)
    dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxll = ((l2) * (t)) + (utils.mul_add_float64(xp, l1, t, -(dxl)))
    dxh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxh = (dx) + (dxl)
    dxl = (((dx) - (dxh)) + (dxl)) + (dxll)
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl = [fl]
            tmp_0 = opolydd(
                xp,
                device,
                dxh,
                dxl,
                xp.full((), 6, dtype=xp.int32, device=device),
                c,
                l_fl,
            )
            fl = l_fl[0]

        fh = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0 = [fl]
            tmp_0_1 = muldd(xp, device, dxh, dxl, fh, fl, l_fl_0)
            fl = l_fl_0[0]

        fh = tmp_0_1

    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (utils._view_float64_as_uint64(xp, ix))
            < (xp.full((), 13867491935800207938, dtype=xp.uint64, device=device)),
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
                        lambda jt: utils._cast_bool(
                            xp,
                            ((jt) & (xp.full((), 4095, dtype=xp.int64, device=device)))
                            == (xp.full((), 0, dtype=xp.int64, device=device)),
                        ),
                        cond_0_0,
                        ...,
                        jt=jt,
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
                            if True:  # scope
                                tmp_0_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_fl: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_fl = [fl]
                                    tmp_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda fh, fl, e_fl: fasttwosum(
                                            xp, device, fh, fl, e_fl
                                        ),
                                        tmp_0_0,
                                        ...,
                                        fh=fh,
                                        fl=fl,
                                        e_fl=e_fl,
                                    )
                                    fl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda e_fl: e_fl[0],
                                        fl,
                                        ...,
                                        e_fl=e_fl,
                                    )

                                fh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda tmp_0_0: tmp_0_0,
                                    fh,
                                    ...,
                                    tmp_0_0=tmp_0_0,
                                )

                            if True:  # scope
                                tmp_0_1_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_fh: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_fh = [fh]
                                    tmp_0_1_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda th, fh, e_fh: fasttwosum(
                                            xp, device, th, fh, e_fh
                                        ),
                                        tmp_0_1_0,
                                        ...,
                                        th=th,
                                        fh=fh,
                                        e_fh=e_fh,
                                    )
                                    fh = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda e_fh: e_fh[0],
                                        fh,
                                        ...,
                                        e_fh=e_fh,
                                    )

                                th = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda tmp_0_1_0: tmp_0_1_0,
                                    th,
                                    ...,
                                    tmp_0_1_0=tmp_0_1_0,
                                )

                            if True:  # scope
                                tmp_0_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_fl_0: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_fl_0 = [fl]
                                    tmp_0_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda fh, fl, e_fl_0: fasttwosum(
                                            xp, device, fh, fl, e_fl_0
                                        ),
                                        tmp_0_0_1,
                                        ...,
                                        fh=fh,
                                        fl=fl,
                                        e_fl_0=e_fl_0,
                                    )
                                    fl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1,
                                        lambda e_fl_0: e_fl_0[0],
                                        fl,
                                        ...,
                                        e_fl_0=e_fl_0,
                                    )

                                fh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda tmp_0_0_1: tmp_0_0_1,
                                    fh,
                                    ...,
                                    tmp_0_0_1=tmp_0_0_1,
                                )

                            ix = utils._apply_where_with_out(
                                xp, cond_0_1, lambda fh: fh, ix, ..., fh=fh
                            )
                            if True:  # scope
                                cond_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda ix: utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, ix))
                                            << (
                                                xp.full(
                                                    (),
                                                    12,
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
                                    cond_0_1_2,
                                    ...,
                                    ix=ix,
                                )
                                if xp.any(cond_0_1_2):
                                    l: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    l = utils._apply_where_with_out(
                                        xp, cond_0_1_2, lambda fl: fl, l, ..., fl=fl
                                    )
                                    sfh: utils.ShapedArray[
                                        Shape, Device, utils.int64
                                    ] = xp.zeros((), dtype=xp.int64, device=device)
                                    sfh = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda ix, l: (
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
                                                            xp, l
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
                                        ),
                                        sfh,
                                        ...,
                                        ix=ix,
                                        l=l,
                                    )
                                    ix = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda ix, sfh: utils._view_uint64_as_float64(
                                            xp,
                                            (utils._view_float64_as_uint64(xp, ix))
                                            + (
                                                xp.astype(
                                                    (
                                                        xp.full(
                                                            (),
                                                            2251799813685248,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    )
                                                    ^ (sfh),
                                                    xp.uint64,
                                                )
                                            ),
                                        ),
                                        ix,
                                        ...,
                                        ix=ix,
                                        sfh=sfh,
                                    )

                            fh = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda th, ix: (th) + (ix),
                                fh,
                                ...,
                                th=th,
                                ix=ix,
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
                            if True:  # scope
                                tmp_0_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    l_fl_0_1: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    l_fl_0_1 = [fl]
                                    tmp_0_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda fh, fl, th, tl, l_fl_0_1: muldd(
                                            xp, device, fh, fl, th, tl, l_fl_0_1
                                        ),
                                        tmp_0_0_1_2,
                                        ...,
                                        fh=fh,
                                        fl=fl,
                                        th=th,
                                        tl=tl,
                                        l_fl_0_1=l_fl_0_1,
                                    )
                                    fl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda l_fl_0_1: l_fl_0_1[0],
                                        fl,
                                        ...,
                                        l_fl_0_1=l_fl_0_1,
                                    )

                                fh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda tmp_0_0_1_2: tmp_0_0_1_2,
                                    fh,
                                    ...,
                                    tmp_0_0_1_2=tmp_0_0_1_2,
                                )

                            if True:  # scope
                                tmp_0_1_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_fl_0_1: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_fl_0_1 = [fl]
                                    tmp_0_1_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda th, tl, fh, fl, e_fl_0_1: fastsum(
                                            xp, device, th, tl, fh, fl, e_fl_0_1
                                        ),
                                        tmp_0_1_0_1,
                                        ...,
                                        th=th,
                                        tl=tl,
                                        fh=fh,
                                        fl=fl,
                                        e_fl_0_1=e_fl_0_1,
                                    )
                                    fl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda e_fl_0_1: e_fl_0_1[0],
                                        fl,
                                        ...,
                                        e_fl_0_1=e_fl_0_1,
                                    )

                                fh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda tmp_0_1_0_1: tmp_0_1_0_1,
                                    fh,
                                    ...,
                                    tmp_0_1_0_1=tmp_0_1_0_1,
                                )

                            if True:  # scope
                                tmp_0_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_ix: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_ix = [ix]
                                    tmp_0_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda fh, fl, e_ix: fasttwosum(
                                            xp, device, fh, fl, e_ix
                                        ),
                                        tmp_0_0_1_2_3,
                                        ...,
                                        fh=fh,
                                        fl=fl,
                                        e_ix=e_ix,
                                    )
                                    ix = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0,
                                        lambda e_ix: e_ix[0],
                                        ix,
                                        ...,
                                        e_ix=e_ix,
                                    )

                                fh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                                    fh,
                                    ...,
                                    tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                                )

                            if True:  # scope
                                cond_0_1_2_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda ix: (
                                        (
                                            utils._cast_bool(
                                                xp,
                                                (
                                                    (
                                                        (
                                                            utils._view_float64_as_uint64(
                                                                xp, ix
                                                            )
                                                        )
                                                        + (
                                                            xp.full(
                                                                (),
                                                                4,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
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
                                                )
                                                <= (
                                                    xp.full(
                                                        (),
                                                        4,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                        | (
                                            utils._cast_bool(
                                                xp,
                                                (
                                                    (
                                                        (
                                                            utils._view_float64_as_uint64(
                                                                xp, ix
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
                                                < (
                                                    xp.full(
                                                        (),
                                                        918,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                    ),
                                    cond_0_1_2_0,
                                    ...,
                                    ix=ix,
                                )
                                if xp.any(cond_0_1_2_0):
                                    if True:  # scope
                                        tmp_0_1_0_1_2: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        tmp_0_1_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda x, fh: as_exp10_database(
                                                xp, device, x, fh
                                            ),
                                            tmp_0_1_0_1_2,
                                            ...,
                                            x=x,
                                            fh=fh,
                                        )
                                        fh = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda tmp_0_1_0_1_2: tmp_0_1_0_1_2,
                                            fh,
                                            ...,
                                            tmp_0_1_0_1_2=tmp_0_1_0_1_2,
                                        )

                if True:  # scope
                    tmp_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda fh, ie: as_ldexp(xp, device, fh, ie),
                        tmp_0_0_1_2_3_4,
                        ...,
                        fh=fh,
                        ie=ie,
                    )
                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda tmp_0_0_1_2_3_4: tmp_0_0_1_2_3_4,
                        fh,
                        ...,
                        tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
                    )

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = ~(cond)
            if xp.any(cond_0_0_1):
                ix = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda ie: utils._view_uint64_as_float64(
                        xp,
                        xp.astype(
                            ((xp.full((), 1, dtype=xp.int64, device=device)) - (ie))
                            << (xp.full((), 52, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                    ),
                    ix,
                    ...,
                    ie=ie,
                )
                if True:  # scope
                    tmp_0_0_1_2_3_4_5: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    if True:  # scope
                        l_fl_0_1_2: list[
                            utils.ShapedArray[Shape, Device, utils.float64]
                        ]
                        l_fl_0_1_2 = [fl]
                        tmp_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda fh, fl, th, tl, l_fl_0_1_2: muldd(
                                xp, device, fh, fl, th, tl, l_fl_0_1_2
                            ),
                            tmp_0_0_1_2_3_4_5,
                            ...,
                            fh=fh,
                            fl=fl,
                            th=th,
                            tl=tl,
                            l_fl_0_1_2=l_fl_0_1_2,
                        )
                        fl = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda l_fl_0_1_2: l_fl_0_1_2[0],
                            fl,
                            ...,
                            l_fl_0_1_2=l_fl_0_1_2,
                        )

                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda tmp_0_0_1_2_3_4_5: tmp_0_0_1_2_3_4_5,
                        fh,
                        ...,
                        tmp_0_0_1_2_3_4_5=tmp_0_0_1_2_3_4_5,
                    )

                if True:  # scope
                    tmp_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    if True:  # scope
                        e_fl_0_1_2: list[
                            utils.ShapedArray[Shape, Device, utils.float64]
                        ]
                        e_fl_0_1_2 = [fl]
                        tmp_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda th, tl, fh, fl, e_fl_0_1_2: fastsum(
                                xp, device, th, tl, fh, fl, e_fl_0_1_2
                            ),
                            tmp_0_1_0_1_2_3,
                            ...,
                            th=th,
                            tl=tl,
                            fh=fh,
                            fl=fl,
                            e_fl_0_1_2=e_fl_0_1_2,
                        )
                        fl = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda e_fl_0_1_2: e_fl_0_1_2[0],
                            fl,
                            ...,
                            e_fl_0_1_2=e_fl_0_1_2,
                        )

                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda tmp_0_1_0_1_2_3: tmp_0_1_0_1_2_3,
                        fh,
                        ...,
                        tmp_0_1_0_1_2_3=tmp_0_1_0_1_2_3,
                    )

                if True:  # scope
                    tmp_0_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    if True:  # scope
                        e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        e_tl = [tl]
                        tmp_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda ix, fh, e_tl: fasttwosum(xp, device, ix, fh, e_tl),
                            tmp_0_0_1_2_3_4_5_6,
                            ...,
                            ix=ix,
                            fh=fh,
                            e_tl=e_tl,
                        )
                        tl = utils._apply_where_with_out(
                            xp, cond_0_0_1, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
                        )

                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda tmp_0_0_1_2_3_4_5_6: tmp_0_0_1_2_3_4_5_6,
                        fh,
                        ...,
                        tmp_0_0_1_2_3_4_5_6=tmp_0_0_1_2_3_4_5_6,
                    )

                fl = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda fl, tl: (fl) + (tl), fl, ..., fl=fl, tl=tl
                )
                if True:  # scope
                    tmp_0_1_0_1_2_3_4: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    tmp_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda fh, fl: as_todenormal(xp, device, (fh) + (fl)),
                        tmp_0_1_0_1_2_3_4,
                        ...,
                        fh=fh,
                        fl=fl,
                    )
                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda tmp_0_1_0_1_2_3_4: tmp_0_1_0_1_2_3_4,
                        fh,
                        ...,
                        tmp_0_1_0_1_2_3_4=tmp_0_1_0_1_2_3_4,
                    )

    if True:  # scope
        out = fh
        return out

    return out


def exp10[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded 10^x exponential function for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp10_impl(xp, device, x)
    return out


def exp10_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                    > (
                        xp.full((), 4644130490496809470, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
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
                        cond_0_1,
                        ...,
                        aix=aix,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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
                        cond_0_1_0,
                        ...,
                        aix=aix,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda ix: utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float64_as_uint64(xp, ix))
                                        >> (
                                            xp.full(
                                                (), 63, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint64, device=device)),
                                ),
                                cond_0_1_2,
                                ...,
                                ix=ix,
                            )
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda cond_0_1_2: cond_0_1_2,
                                    cond_0_1_2_3,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda: xp.full(
                                                (), 0, dtype=xp.float64, device=device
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
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda cond_0_1_2: ~(cond_0_1_2),
                                    cond_0_1_2_3_0,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda x: x,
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

                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ix: utils._cast_bool(
                            xp,
                            (
                                (utils._view_float64_as_uint64(xp, ix))
                                >> (xp.full((), 63, dtype=xp.uint64, device=device))
                            )
                            == (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        ix=ix,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (), float("inf"), dtype=xp.float64, device=device
                                ),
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
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda aix: utils._cast_bool(
                            xp,
                            (aix)
                            > (
                                xp.full(
                                    (),
                                    4644400575056931666,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        aix=aix,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full((), 0, dtype=xp.float64, device=device),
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

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, ix))
                        << (xp.full((), 16, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda aix: utils._cast_bool(
                            xp,
                            ((aix) >> (xp.full((), 48, dtype=xp.uint64, device=device)))
                            <= (xp.full((), 16438, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        aix=aix,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        kx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        kx = utils._apply_where_with_out(
                            xp, cond_0_1_0_1_2_3, lambda x: xp.round(x), kx, ..., x=x
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda kx, x: utils._cast_bool(xp, (kx) == (x)),
                                cond_0_1_2_0,
                                ...,
                                kx=kx,
                                x=x,
                            )
                            if xp.any(cond_0_1_2_0):
                                k: utils.ShapedArray[Shape, Device, utils.int64] = (
                                    xp.zeros((), dtype=xp.int64, device=device)
                                )
                                k = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda kx: xp.astype(kx, xp.int64),
                                    k,
                                    ...,
                                    kx=kx,
                                )
                                if True:  # scope
                                    cond_0_1_2_3_0_1: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda k: utils._cast_bool(
                                            xp,
                                            (k)
                                            >= (
                                                xp.full(
                                                    (), 0, dtype=xp.int64, device=device
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1,
                                        ...,
                                        k=k,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1):
                                        r: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        r = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda: xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            r,
                                            ...,
                                        )
                                        if True:  # scope
                                            i: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            i = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda: xp.full(
                                                    (), 0, dtype=xp.int64, device=device
                                                ),
                                                i,
                                                ...,
                                            )
                                            if True:  # scope
                                                r_break: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.ones(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                r_break = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda: xp.full(
                                                        (),
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    r_break,
                                                    ...,
                                                )
                                                while True:
                                                    if True:  # scope
                                                        cond_0_1_2_3_4: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4 = (
                                                            utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_0_1,
                                                                lambda i, k: (
                                                                    utils._cast_bool(
                                                                        xp, (i) >= (k)
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_4,
                                                                ...,
                                                                i=i,
                                                                k=k,
                                                            )
                                                        )
                                                        if xp.any(cond_0_1_2_3_4):
                                                            if True:  # scope
                                                                r_break = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4,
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

                                                                cond_0_1_2_3_4 = utils._apply_where_with_out(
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

                                                        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_0_1,
                                                            lambda cond_0_1_2_3_0_1, r_break: (
                                                                (cond_0_1_2_3_0_1)
                                                                & (~(r_break))
                                                            ),
                                                            cond_0_1_2_3_0_1,
                                                            ...,
                                                            cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                            r_break=r_break,
                                                        )

                                                    r = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda r: (
                                                            (r)
                                                            * (
                                                                xp.full(
                                                                    (),
                                                                    10,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        r,
                                                        ...,
                                                        r=r,
                                                    )
                                                    i = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda i: (
                                                            (i)
                                                            + (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.int64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        i,
                                                        ...,
                                                        i=i,
                                                    )
                                                    if xp.all(r_break):
                                                        break

                                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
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

                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda r: r,
                                                out,
                                                ...,
                                                r=r,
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
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    <= (
                        xp.full((), 4358300793907373326, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x: (
                            (xp.full((), 1, dtype=xp.float64, device=device)) + (x)
                        ),
                        out,
                        ...,
                        x=x,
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

        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(
            xp,
            cond,
            lambda x: xp.round(
                (xp.full((), 13606.617476658635, dtype=xp.float64, device=device)) * (x)
            ),
            t,
            ...,
            x=x,
        )
        jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jt = utils._apply_where_with_out(
            xp, cond, lambda t: xp.astype(t, xp.int64), jt, ..., t=t
        )
        i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: (jt) & (xp.full((), 63, dtype=xp.int64, device=device)),
            i1,
            ...,
            jt=jt,
        )
        i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: (
                ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            jt=jt,
        )
        ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ie = utils._apply_where_with_out(
            xp,
            cond,
            lambda jt: (jt) >> (xp.full((), 12, dtype=xp.int64, device=device)),
            ie,
            ...,
            jt=jt,
        )
        t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t0h = utils._apply_where_with_out(
            xp,
            cond,
            lambda i0: utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, t0), xp.astype(i0, xp.uint64)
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
            cond,
            lambda i0: utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, t0), xp.astype(i0, xp.uint64)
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
            cond,
            lambda i1: utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, t1), xp.astype(i1, xp.uint64)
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
            cond,
            lambda i1: utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, t1), xp.astype(i1, xp.uint64)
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
            tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_tl = [tl]
                tmp = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda t0h, t0l, t1h, t1l, l_tl: muldd(
                        xp, device, t0h, t0l, t1h, t1l, l_tl
                    ),
                    tmp,
                    ...,
                    t0h=t0h,
                    t0l=t0l,
                    t1h=t1h,
                    t1l=t1l,
                    l_tl=l_tl,
                )
                tl = utils._apply_where_with_out(
                    xp, cond, lambda l_tl: l_tl[0], tl, ..., l_tl=l_tl
                )

            th = utils._apply_where_with_out(
                xp, cond, lambda tmp: tmp, th, ..., tmp=tmp
            )

        l0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (), 0.00007349365125719487, dtype=xp.float64, device=device
            ),
            l0,
            ...,
        )
        l1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (), 0.00000000000002795678930181113, dtype=xp.float64, device=device
            ),
            l1,
            ...,
        )
        dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, l0, t, l1: ((x) - ((l0) * (t))) - ((l1) * (t)),
            dx,
            ...,
            x=x,
            l0=l0,
            t=t,
            l1=l1,
        )
        dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx2 = utils._apply_where_with_out(
            xp, cond, lambda dx: (dx) * (dx), dx2, ..., dx=dx
        )
        ch: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
        ch = xp.stack(
            [
                xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
                xp.full((), 2.650949055239199, dtype=xp.float64, device=device),
                xp.full((), 2.0346785932039073, dtype=xp.float64, device=device),
                xp.full((), 1.171255149401227, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond,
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
        fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fh = utils._apply_where_with_out(xp, cond, lambda th: th, fh, ..., th=th)
        fx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fx = utils._apply_where_with_out(
            xp, cond, lambda th, dx: (th) * (dx), fx, ..., th=th, dx=dx
        )
        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp, cond, lambda tl, fx, p: (tl) + ((fx) * (p)), fl, ..., tl=tl, fx=fx, p=p
        )
        eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        eps = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (), 0.000000000000000000217, dtype=xp.float64, device=device
            ),
            eps,
            ...,
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ix: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, ix))
                    < (
                        xp.full(
                            (), 13867491935800207938, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                ix=ix,
            )
            if True:  # scope
                cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2: cond_0_0_1_2,
                    cond_0_1_0_1_2_3_4,
                    ...,
                    cond_0_0_1_2=cond_0_0_1_2,
                )
                if xp.any(cond_0_1_0_1_2_3_4):
                    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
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
                        cond_0_1_0_1_2_3_4,
                        lambda fh, fl, eps: (fh) + ((fl) - (eps)),
                        lb,
                        ...,
                        fh=fh,
                        fl=fl,
                        eps=eps,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda lb, ub: utils._cast_bool(xp, (lb) != (ub)),
                            cond_0_1_2_0_1,
                            ...,
                            lb=lb,
                            ub=ub,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                tmp_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x: as_exp10_accurate(xp, device, x),
                                    tmp_0,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda tmp_0: tmp_0,
                                        out,
                                        ...,
                                        tmp_0=tmp_0,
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
                                            return out

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1,
                                            ...,
                                        )

                        cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda cond_0_1_0_1_2_3_4, r_return: (
                                (cond_0_1_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_1_0_1_2_3_4,
                            ...,
                            cond_0_1_0_1_2_3_4=cond_0_1_0_1_2_3_4,
                            r_return=r_return,
                        )

                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda fh, fl, ie: as_ldexp(xp, device, (fh) + (fl), ie),
                            tmp_0_0,
                            ...,
                            fh=fh,
                            fl=fl,
                            ie=ie,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda tmp_0_0: tmp_0_0,
                            fh,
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

            if True:  # scope
                cond_0_1_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2: ~(cond_0_0_1_2),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    cond_0_0_1_2=cond_0_0_1_2,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5):
                    ix = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda ie: utils._view_uint64_as_float64(
                            xp,
                            xp.astype(
                                ((xp.full((), 1, dtype=xp.int64, device=device)) - (ie))
                                << (xp.full((), 52, dtype=xp.int64, device=device)),
                                xp.uint64,
                            ),
                        ),
                        ix,
                        ...,
                        ie=ie,
                    )
                    if True:  # scope
                        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_tl = [tl]
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda ix, fh, e_tl: fasttwosum(
                                    xp, device, ix, fh, e_tl
                                ),
                                tmp_0_0_1,
                                ...,
                                ix=ix,
                                fh=fh,
                                e_tl=e_tl,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda e_tl: e_tl[0],
                                tl,
                                ...,
                                e_tl=e_tl,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5,
                            lambda tmp_0_0_1: tmp_0_0_1,
                            fh,
                            ...,
                            tmp_0_0_1=tmp_0_0_1,
                        )

                    fl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda fl, tl: (fl) + (tl),
                        fl,
                        ...,
                        fl=fl,
                        tl=tl,
                    )
                    lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda fh, fl, eps: (fh) + ((fl) - (eps)),
                        lb_0,
                        ...,
                        fh=fh,
                        fl=fl,
                        eps=eps,
                    )
                    ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda fh, fl, eps: (fh) + ((fl) + (eps)),
                        ub_0,
                        ...,
                        fh=fh,
                        fl=fl,
                        eps=eps,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5,
                            lambda lb_0, ub_0: utils._cast_bool(xp, (lb_0) != (ub_0)),
                            cond_0_1_2_0_1_2,
                            ...,
                            lb_0=lb_0,
                            ub_0=ub_0,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            if True:  # scope
                                tmp_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda x: as_exp10_accurate(xp, device, x),
                                    tmp_0_1,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda tmp_0_1: tmp_0_1,
                                        out,
                                        ...,
                                        tmp_0_1=tmp_0_1,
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

                        cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5,
                            lambda cond_0_1_0_1_2_3_4_5, r_return: (
                                (cond_0_1_0_1_2_3_4_5) & (~(r_return))
                            ),
                            cond_0_1_0_1_2_3_4_5,
                            ...,
                            cond_0_1_0_1_2_3_4_5=cond_0_1_0_1_2_3_4_5,
                            r_return=r_return,
                        )

                    if True:  # scope
                        tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5,
                            lambda fh, fl: as_todenormal(xp, device, (fh) + (fl)),
                            tmp_0_1_0,
                            ...,
                            fh=fh,
                            fl=fl,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5,
                            lambda tmp_0_1_0: tmp_0_1_0,
                            fh,
                            ...,
                            tmp_0_1_0=tmp_0_1_0,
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
            out = utils._apply_where_with_out(xp, cond, lambda fh: fh, out, ..., fh=fh)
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
