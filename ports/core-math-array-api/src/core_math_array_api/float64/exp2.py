# Correctly rounded exp2 function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/7b70fd3d58466fb737558798cdf7fc6609d9ee7c/src/binary64/exp2/exp2.c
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


def mulddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    ch = xp.asarray(ch, copy=True)
    cl = xp.asarray(cl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = ((cl) * (xh)) + (utils.mul_add_float64(xp, ch, xh, -(ahhh)))
    if True:  # scope
        out = ahhh
        return out

    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[tuple[int, typing.Literal[2]], Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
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
                    tmp_0 = mulddd(xp, device, xh, ch, cl, l_cl)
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
    exact: utils.ShapedArray[Shape, Device, utils.int32],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    exact = xp.asarray(exact, copy=True)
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
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (exact) == (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            pass

    if True:  # scope
        out = ix
        return out

    return out


def as_exp2_database[Shape: tuple[int, ...], Device: utils.Device](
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
    db: utils.ShapedArray[tuple[typing.Literal[43]], Device, utils.float64]
    db = xp.stack(
        [
            xp.full((), 0.0018476455676928627, dtype=xp.float64, device=device),
            xp.full((), 0.00185919233062784, dtype=xp.float64, device=device),
            xp.full((), 0.00284846580791962, dtype=xp.float64, device=device),
            xp.full((), 0.0028763223538210525, dtype=xp.float64, device=device),
            xp.full((), 0.007714926958388578, dtype=xp.float64, device=device),
            xp.full((), 0.024231918711723883, dtype=xp.float64, device=device),
            xp.full((), 0.08770224256779562, dtype=xp.float64, device=device),
            xp.full((), 0.09578891800370937, dtype=xp.float64, device=device),
            xp.full((), 0.12355887769708004, dtype=xp.float64, device=device),
            xp.full((), 0.1778592311907721, dtype=xp.float64, device=device),
            xp.full((), 0.19649005786728485, dtype=xp.float64, device=device),
            xp.full((), 0.6214979415205624, dtype=xp.float64, device=device),
            xp.full((), 0.8499330453128527, dtype=xp.float64, device=device),
            xp.full((), 1.6214979415205624, dtype=xp.float64, device=device),
            xp.full((), -0.00015437939628496522, dtype=xp.float64, device=device),
            xp.full((), -0.0001790952260489193, dtype=xp.float64, device=device),
            xp.full((), -0.00018180307074928715, dtype=xp.float64, device=device),
            xp.full((), -0.00038686796803203853, dtype=xp.float64, device=device),
            xp.full((), -0.00039076062694585036, dtype=xp.float64, device=device),
            xp.full((), -0.0005263730620179473, dtype=xp.float64, device=device),
            xp.full((), -0.0006883713813297973, dtype=xp.float64, device=device),
            xp.full((), -0.0007454354460954939, dtype=xp.float64, device=device),
            xp.full((), -0.001045424250995566, dtype=xp.float64, device=device),
            xp.full((), -0.0012160551746951969, dtype=xp.float64, device=device),
            xp.full((), -0.0025002480913021924, dtype=xp.float64, device=device),
            xp.full((), -0.0030030613364612027, dtype=xp.float64, device=device),
            xp.full((), -0.003376149446912915, dtype=xp.float64, device=device),
            xp.full((), -0.00416730405122838, dtype=xp.float64, device=device),
            xp.full((), -0.004390090261576362, dtype=xp.float64, device=device),
            xp.full((), -0.005659344016099413, dtype=xp.float64, device=device),
            xp.full((), -0.007506895627101766, dtype=xp.float64, device=device),
            xp.full((), -0.00805569542034636, dtype=xp.float64, device=device),
            xp.full((), -0.01777907660294222, dtype=xp.float64, device=device),
            xp.full((), -0.018912661424181635, dtype=xp.float64, device=device),
            xp.full((), -0.041311682156002484, dtype=xp.float64, device=device),
            xp.full((), -0.07779822632567704, dtype=xp.float64, device=device),
            xp.full((), -0.15006695468714726, dtype=xp.float64, device=device),
            xp.full((), -0.22876988070583898, dtype=xp.float64, device=device),
            xp.full((), -0.24928514095356566, dtype=xp.float64, device=device),
            xp.full((), -0.37850205847943763, dtype=xp.float64, device=device),
            xp.full((), -0.47095680395564515, dtype=xp.float64, device=device),
            xp.full((), -0.9042110819962906, dtype=xp.float64, device=device),
            xp.full((), -1.3785020584794376, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    idb: utils.ShapedArray[tuple[typing.Literal[43]], Device, utils.float64]
    idb = db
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
    b = xp.full((), 42, dtype=xp.int32, device=device)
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
                                                    4260809581616653919,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                ),
                                                xp.full(
                                                    (),
                                                    3458967,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                ),
                                            ],
                                            axis=0,
                                        )
                                        k: utils.ShapedArray[
                                            Shape, Device, utils.int64
                                        ] = xp.zeros((), dtype=xp.int64, device=device)
                                        k = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda: xp.full(
                                                (),
                                                8677191773140,
                                                dtype=xp.int64,
                                                device=device,
                                            ),
                                            k,
                                            ...,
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
                                                                (m)
                                                                * (
                                                                    xp.full(
                                                                        (),
                                                                        2,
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
                                            p,
                                            ...,
                                            s2=s2,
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
                                        dy: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        dy = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda k, m: utils._view_uint64_as_float64(
                                                xp,
                                                (
                                                    xp.astype(
                                                        (
                                                            xp.full(
                                                                (),
                                                                15504,
                                                                dtype=xp.int64,
                                                                device=device,
                                                            )
                                                        )
                                                        | (
                                                            (
                                                                (k)
                                                                >> (
                                                                    xp.astype(
                                                                        m, xp.int64
                                                                    )
                                                                )
                                                            )
                                                            << (
                                                                xp.full(
                                                                    (),
                                                                    15,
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
                                                        (),
                                                        48,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            dy,
                                            ...,
                                            k=k,
                                            m=m,
                                        )
                                        if True:  # scope
                                            i: utils.ShapedArray[
                                                Shape, Device, utils.int64
                                            ] = xp.zeros(
                                                (), dtype=xp.int64, device=device
                                            )
                                            i = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2,
                                                lambda: xp.full(
                                                    (),
                                                    -1,
                                                    dtype=xp.int64,
                                                    device=device,
                                                ),
                                                i,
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
                                                            lambda i: utils._cast_bool(
                                                                xp,
                                                                (i)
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
                                                            i=i,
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
                                                        y: utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                        y = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2,
                                                            lambda jf, i: (
                                                                utils._view_uint64_as_float64(
                                                                    xp,
                                                                    (
                                                                        utils._view_float64_as_uint64(
                                                                            xp, jf
                                                                        )
                                                                    )
                                                                    + (
                                                                        xp.astype(
                                                                            i, xp.uint64
                                                                        )
                                                                    ),
                                                                )
                                                            ),
                                                            y,
                                                            ...,
                                                            jf=jf,
                                                            i=i,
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
                                                                lambda y, p: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            (
                                                                                utils._view_float64_as_uint64(
                                                                                    xp,
                                                                                    y,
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
                                                                y=y,
                                                                p=p,
                                                            )
                                                            if xp.any(cond_0_1_2_3_0):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_0,
                                                                        lambda y, dy: (
                                                                            (y) + (dy)
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                        y=y,
                                                                        dy=dy,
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

                                                    i = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2,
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


def as_exp2_accurate[Shape: tuple[int, ...], Device: utils.Device](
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
    sx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sx = (xp.full((), 4096, dtype=xp.float64, device=device)) * (x)
    fx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fx = xp.round(sx)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (sx) - (fx)
    k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    k = xp.astype(fx, xp.int64)
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i1 = (k) & (xp.full((), 63, dtype=xp.int64, device=device))
    i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i0 = ((k) >> (xp.full((), 6, dtype=xp.int64, device=device))) & (
        xp.full((), 63, dtype=xp.int64, device=device)
    )
    ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    ie = (k) >> (xp.full((), 12, dtype=xp.int64, device=device))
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

    cd: utils.ShapedArray[
        tuple[typing.Literal[6], typing.Literal[2]], Device, utils.float64
    ]
    cd = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.0001692253858788929, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000566173538536829,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000014318615612930102, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000005658823998678428,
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
                        0.0000000000008076910841165457,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000004611190128844,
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
                        0.000000000000000034170458845140945,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000010045988996358037,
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
                        0.0000000000000000000011565018170905508,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000874789726929187,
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
                        0.00000000000000000000000003261824437744861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000018822354885763482,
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
            tmp_0 = polydd(
                xp, device, z, xp.full((), 6, dtype=xp.int32, device=device), cd, l_fl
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
            tmp_0_1 = mulddd(xp, device, z, fh, fl, l_fl_0)
            fl = l_fl_0[0]

        fh = tmp_0_1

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
                lambda ix: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, ix))
                    <= (
                        xp.full(
                            (), 13875572859742453760, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0,
                ...,
                ix=ix,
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
                            lambda x: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (
                                            xp.full(
                                                (),
                                                -0.00000000000000008008566259537294,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        <= (x),
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (x)
                                        <= (
                                            xp.full(
                                                (),
                                                0.00000000000000016017132519074586,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_0,
                            ...,
                            x=x,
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
                                        lambda x: utils.mul_add_float64(
                                            xp,
                                            x,
                                            xp.full(
                                                (), 0.5, dtype=xp.float64, device=device
                                            ),
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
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
                                    cond_0_1_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda k: utils._cast_bool(
                                            xp,
                                            (
                                                (k)
                                                & (
                                                    xp.full(
                                                        (),
                                                        4095,
                                                        dtype=xp.int64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            == (
                                                xp.full(
                                                    (), 0, dtype=xp.int64, device=device
                                                )
                                            ),
                                        ),
                                        cond_0_1_0,
                                        ...,
                                        k=k,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0: cond_0_1_0,
                                            cond_0_1_2_3,
                                            ...,
                                            cond_0_1_0=cond_0_1_0,
                                        )
                                        if xp.any(cond_0_1_2_3):
                                            e: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            if True:  # scope
                                                tmp_0_0: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    e_e: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    e_e = [e]
                                                    tmp_0_0 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3,
                                                            lambda th, fh, e_e: (
                                                                fasttwosum(
                                                                    xp,
                                                                    device,
                                                                    th,
                                                                    fh,
                                                                    e_e,
                                                                )
                                                            ),
                                                            tmp_0_0,
                                                            ...,
                                                            th=th,
                                                            fh=fh,
                                                            e_e=e_e,
                                                        )
                                                    )
                                                    e = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda e_e: e_e[0],
                                                        e,
                                                        ...,
                                                        e_e=e_e,
                                                    )

                                                fh = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3,
                                                    lambda tmp_0_0: tmp_0_0,
                                                    fh,
                                                    ...,
                                                    tmp_0_0=tmp_0_0,
                                                )

                                            if True:  # scope
                                                tmp_0_1_0: utils.ShapedArray[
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
                                                    tmp_0_1_0 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3,
                                                            lambda e, fl, e_e_0: (
                                                                fasttwosum(
                                                                    xp,
                                                                    device,
                                                                    e,
                                                                    fl,
                                                                    e_e_0,
                                                                )
                                                            ),
                                                            tmp_0_1_0,
                                                            ...,
                                                            e=e,
                                                            fl=fl,
                                                            e_e_0=e_e_0,
                                                        )
                                                    )
                                                    e = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda e_e_0: e_e_0[0],
                                                        e,
                                                        ...,
                                                        e_e_0=e_e_0,
                                                    )

                                                fl = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3,
                                                    lambda tmp_0_1_0: tmp_0_1_0,
                                                    fl,
                                                    ...,
                                                    tmp_0_1_0=tmp_0_1_0,
                                                )

                                            ix = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda fl: fl,
                                                ix,
                                                ...,
                                                fl=fl,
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
                                                    lambda ix: utils._cast_bool(
                                                        xp,
                                                        (
                                                            (
                                                                utils._view_float64_as_uint64(
                                                                    xp, ix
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
                                                        == (
                                                            xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_3_4,
                                                    ...,
                                                    ix=ix,
                                                )
                                                if xp.any(cond_0_1_2_3_4):
                                                    v: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    v = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda e: e,
                                                        v,
                                                        ...,
                                                        e=e,
                                                    )
                                                    d: utils.ShapedArray[
                                                        Shape, Device, utils.int64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.int64,
                                                        device=device,
                                                    )
                                                    d = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda ix, v: (
                                                            (
                                                                (
                                                                    (
                                                                        xp.astype(
                                                                            (
                                                                                utils._view_float64_as_uint64(
                                                                                    xp,
                                                                                    ix,
                                                                                )
                                                                            )
                                                                            ^ (
                                                                                utils._view_float64_as_uint64(
                                                                                    xp,
                                                                                    v,
                                                                                )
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
                                                                * (
                                                                    xp.full(
                                                                        (),
                                                                        2,
                                                                        dtype=xp.int64,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            + (
                                                                xp.full(
                                                                    (),
                                                                    1,
                                                                    dtype=xp.int64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        d,
                                                        ...,
                                                        ix=ix,
                                                        v=v,
                                                    )
                                                    ix = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda ix, d: (
                                                            utils._view_uint64_as_float64(
                                                                xp,
                                                                (
                                                                    utils._view_float64_as_uint64(
                                                                        xp, ix
                                                                    )
                                                                )
                                                                + (
                                                                    xp.astype(
                                                                        d, xp.uint64
                                                                    )
                                                                ),
                                                            )
                                                        ),
                                                        ix,
                                                        ...,
                                                        ix=ix,
                                                        d=d,
                                                    )
                                                    fl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda ix: ix,
                                                        fl,
                                                        ...,
                                                        ix=ix,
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
                                            lambda cond_0_1_0: ~(cond_0_1_0),
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_0=cond_0_1_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0):
                                            if True:  # scope
                                                tmp_0_0_1: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    l_fl_0_1: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    l_fl_0_1 = [fl]
                                                    tmp_0_0_1 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda fh, fl, th, tl, l_fl_0_1: (
                                                            muldd(
                                                                xp,
                                                                device,
                                                                fh,
                                                                fl,
                                                                th,
                                                                tl,
                                                                l_fl_0_1,
                                                            )
                                                        ),
                                                        tmp_0_0_1,
                                                        ...,
                                                        fh=fh,
                                                        fl=fl,
                                                        th=th,
                                                        tl=tl,
                                                        l_fl_0_1=l_fl_0_1,
                                                    )
                                                    fl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda l_fl_0_1: l_fl_0_1[0],
                                                        fl,
                                                        ...,
                                                        l_fl_0_1=l_fl_0_1,
                                                    )

                                                fh = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda tmp_0_0_1: tmp_0_0_1,
                                                    fh,
                                                    ...,
                                                    tmp_0_0_1=tmp_0_0_1,
                                                )

                                            if True:  # scope
                                                tmp_0_1_0_1: utils.ShapedArray[
                                                    Shape, Device, utils.float64
                                                ] = xp.zeros(
                                                    (), dtype=xp.float64, device=device
                                                )
                                                if True:  # scope
                                                    e_fl: list[
                                                        utils.ShapedArray[
                                                            Shape, Device, utils.float64
                                                        ]
                                                    ]
                                                    e_fl = [fl]
                                                    tmp_0_1_0_1 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda th, tl, fh, fl, e_fl: (
                                                            fastsum(
                                                                xp,
                                                                device,
                                                                th,
                                                                tl,
                                                                fh,
                                                                fl,
                                                                e_fl,
                                                            )
                                                        ),
                                                        tmp_0_1_0_1,
                                                        ...,
                                                        th=th,
                                                        tl=tl,
                                                        fh=fh,
                                                        fl=fl,
                                                        e_fl=e_fl,
                                                    )
                                                    fl = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0,
                                                        lambda e_fl: e_fl[0],
                                                        fl,
                                                        ...,
                                                        e_fl=e_fl,
                                                    )

                                                fh = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda tmp_0_1_0_1: tmp_0_1_0_1,
                                                    fh,
                                                    ...,
                                                    tmp_0_1_0_1=tmp_0_1_0_1,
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
                        tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_fl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_fl_0 = [fl]
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda fh, fl, e_fl_0: fasttwosum(
                                    xp, device, fh, fl, e_fl_0
                                ),
                                tmp_0_0_1_2,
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
                            lambda tmp_0_0_1_2: tmp_0_0_1_2,
                            fh,
                            ...,
                            tmp_0_0_1_2=tmp_0_0_1_2,
                        )

                    ix = utils._apply_where_with_out(
                        xp, cond_0_1, lambda fl: fl, ix, ..., fl=fl
                    )
                    d_0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    d_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda ix: (
                            (
                                (utils._view_float64_as_uint64(xp, ix))
                                + (xp.full((), 2, dtype=xp.uint64, device=device))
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
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda d_0: utils._cast_bool(
                                xp,
                                (d_0)
                                <= (xp.full((), 2, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            d_0=d_0,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                tmp_0_1_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x, fh: as_exp2_database(xp, device, x, fh),
                                    tmp_0_1_0_1_2,
                                    ...,
                                    x=x,
                                    fh=fh,
                                )
                                fh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda tmp_0_1_0_1_2: tmp_0_1_0_1_2,
                                    fh,
                                    ...,
                                    tmp_0_1_0_1_2=tmp_0_1_0_1_2,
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
                        tmp_0_1_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        tmp_0_1_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda fh, ie: as_ldexp(xp, device, fh, ie),
                            tmp_0_1_0_1_2_3,
                            ...,
                            fh=fh,
                            ie=ie,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1_0_1_2_3: tmp_0_1_0_1_2_3,
                            fh,
                            ...,
                            tmp_0_1_0_1_2_3=tmp_0_1_0_1_2_3,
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
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0_1):
                    ix = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda ie: utils._view_uint64_as_float64(
                            xp,
                            (
                                (xp.full((), 1, dtype=xp.uint64, device=device))
                                - (xp.astype(ie, xp.uint64))
                            )
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                        ),
                        ix,
                        ...,
                        ie=ie,
                    )
                    if True:  # scope
                        tmp_0_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_fl_0_1_2: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_fl_0_1_2 = [fl]
                            tmp_0_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda fh, fl, th, tl, l_fl_0_1_2: muldd(
                                    xp, device, fh, fl, th, tl, l_fl_0_1_2
                                ),
                                tmp_0_0_1_2_3,
                                ...,
                                fh=fh,
                                fl=fl,
                                th=th,
                                tl=tl,
                                l_fl_0_1_2=l_fl_0_1_2,
                            )
                            fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda l_fl_0_1_2: l_fl_0_1_2[0],
                                fl,
                                ...,
                                l_fl_0_1_2=l_fl_0_1_2,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                            fh,
                            ...,
                            tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                        )

                    if True:  # scope
                        tmp_0_1_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            e_fl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_fl_0_1 = [fl]
                            tmp_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda th, tl, fh, fl, e_fl_0_1: fastsum(
                                    xp, device, th, tl, fh, fl, e_fl_0_1
                                ),
                                tmp_0_1_0_1_2_3_4,
                                ...,
                                th=th,
                                tl=tl,
                                fh=fh,
                                fl=fl,
                                e_fl_0_1=e_fl_0_1,
                            )
                            fl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_fl_0_1: e_fl_0_1[0],
                                fl,
                                ...,
                                e_fl_0_1=e_fl_0_1,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_1_0_1_2_3_4: tmp_0_1_0_1_2_3_4,
                            fh,
                            ...,
                            tmp_0_1_0_1_2_3_4=tmp_0_1_0_1_2_3_4,
                        )

                    e_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            e_e_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_e_0_1 = [e_0]
                            tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda ix, fh, e_e_0_1: fasttwosum(
                                    xp, device, ix, fh, e_e_0_1
                                ),
                                tmp_0_0_1_2_3_4,
                                ...,
                                ix=ix,
                                fh=fh,
                                e_e_0_1=e_e_0_1,
                            )
                            e_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_e_0_1: e_e_0_1[0],
                                e_0,
                                ...,
                                e_e_0_1=e_e_0_1,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_0_1_2_3_4: tmp_0_0_1_2_3_4,
                            fh,
                            ...,
                            tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
                        )

                    fl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda fl, e_0: (fl) + (e_0),
                        fl,
                        ...,
                        fl=fl,
                        e_0=e_0,
                    )
                    if True:  # scope
                        tmp_0_1_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        tmp_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda fh, fl: as_todenormal(
                                xp,
                                device,
                                (fh) + (fl),
                                xp.full((), 0, dtype=xp.int32, device=device),
                            ),
                            tmp_0_1_0_1_2_3_4_5,
                            ...,
                            fh=fh,
                            fl=fl,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_1_0_1_2_3_4_5: tmp_0_1_0_1_2_3_4_5,
                            fh,
                            ...,
                            tmp_0_1_0_1_2_3_4_5=tmp_0_1_0_1_2_3_4_5,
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


def exp2[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded exp2 function for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp2_impl(xp, device, x)
    return out


def exp2_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ax = (utils._view_float64_as_uint64(xp, ix)) << (
        xp.full((), 1, dtype=xp.uint64, device=device)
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
                    xp, (ax) == (xp.full((), 0, dtype=xp.uint64, device=device))
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full((), 1, dtype=xp.float64, device=device),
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
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    >= (
                        xp.full((), 9304436830147444736, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            > (
                                xp.full(
                                    (),
                                    18437736874454810624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1,
                        ...,
                        ax=ax,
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
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            == (
                                xp.full(
                                    (),
                                    18437736874454810624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda ix, x: xp.where(
                                    utils._cast_bool(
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
                                        != (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    xp.full((), 0, dtype=xp.float64, device=device),
                                    x,
                                ),
                                out,
                                ...,
                                ix=ix,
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

                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ix: utils._cast_bool(
                            xp,
                            (
                                (utils._view_float64_as_uint64(xp, ix))
                                >> (xp.full((), 63, dtype=xp.uint64, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        ix=ix,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_1_0_1: cond_0_1_0_1,
                            cond_0_1_2,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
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
                                        (utils._view_float64_as_uint64(xp, ix))
                                        >= (
                                            xp.full(
                                                (),
                                                13875814752300564480,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    ix=ix,
                                )
                                if xp.any(cond_0_1_2_3):
                                    z: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    z = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3,
                                        lambda: xp.full(
                                            (),
                                            0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022250738585072014,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        z,
                                        ...,
                                    )
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda z: (z) * (z),
                                            out,
                                            ...,
                                            z=z,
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
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_1_0_1: ~(cond_0_1_0_1),
                            cond_0_1_2_0,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: (
                                        (
                                            xp.full(
                                                (),
                                                89884656743115800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (x)
                                    ),
                                    out,
                                    ...,
                                    x=x,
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
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    <= (
                        xp.full((), 8731963520286393852, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_1,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x: (
                            (xp.full((), 1, dtype=xp.float64, device=device))
                            + (
                                xp.copysign(
                                    xp.full(
                                        (),
                                        0.00000000000000005551115123125783,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    x,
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

        m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond,
            lambda ix: (
                (utils._view_float64_as_uint64(xp, ix))
                << (xp.full((), 12, dtype=xp.uint64, device=device))
            ),
            m,
            ...,
            ix=ix,
        )
        ex: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        ex = utils._apply_where_with_out(
            xp,
            cond,
            lambda ax: (
                ((ax) >> (xp.full((), 53, dtype=xp.uint64, device=device)))
                - (xp.full((), 1023, dtype=xp.uint64, device=device))
            ),
            ex,
            ...,
            ax=ax,
        )
        frac: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        frac = utils._apply_where_with_out(
            xp,
            cond,
            lambda ex, m: (
                ((ex) >> (xp.full((), 63, dtype=xp.uint64, device=device)))
                | ((m) << ((ex) & (xp.full((), 63, dtype=xp.uint64, device=device))))
            ),
            frac,
            ...,
            ex=ex,
            m=m,
        )
        sx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sx = utils._apply_where_with_out(
            xp,
            cond,
            lambda x: (xp.full((), 4096, dtype=xp.float64, device=device)) * (x),
            sx,
            ...,
            x=x,
        )
        fx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fx = utils._apply_where_with_out(
            xp, cond, lambda sx: xp.round(sx), fx, ..., sx=sx
        )
        z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z_0 = utils._apply_where_with_out(
            xp, cond, lambda sx, fx: (sx) - (fx), z_0, ..., sx=sx, fx=fx
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(
            xp, cond, lambda z_0: (z_0) * (z_0), z2, ..., z_0=z_0
        )
        k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        k = utils._apply_where_with_out(
            xp, cond, lambda fx: xp.astype(fx, xp.int64), k, ..., fx=fx
        )
        i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda k: (k) & (xp.full((), 63, dtype=xp.int64, device=device)),
            i1,
            ...,
            k=k,
        )
        i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda k: (
                ((k) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            k=k,
        )
        ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ie = utils._apply_where_with_out(
            xp,
            cond,
            lambda k: (k) >> (xp.full((), 12, dtype=xp.int64, device=device)),
            ie,
            ...,
            k=k,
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

        c: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
        c = xp.stack(
            [
                xp.full((), 0.0001692253858788929, dtype=xp.float64, device=device),
                xp.full(
                    (), 0.000000014318615612930102, dtype=xp.float64, device=device
                ),
                xp.full(
                    (), 0.0000000000008076910844779527, dtype=xp.float64, device=device
                ),
                xp.full(
                    (),
                    0.00000000000000003417045885940598,
                    dtype=xp.float64,
                    device=device,
                ),
            ],
            axis=0,
        )
        tz: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tz = utils._apply_where_with_out(
            xp, cond, lambda th, z_0: (th) * (z_0), tz, ..., th=th, z_0=z_0
        )
        fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fh = utils._apply_where_with_out(xp, cond, lambda th: th, fh, ..., th=th)
        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp,
            cond,
            lambda tz, c, z_0, z2, tl: (
                (
                    (tz)
                    * (
                        (
                            (utils._index_flat(xp, c, 0))
                            + ((z_0) * (utils._index_flat(xp, c, 1)))
                        )
                        + (
                            (z2)
                            * (
                                (utils._index_flat(xp, c, 2))
                                + ((z_0) * (utils._index_flat(xp, c, 3)))
                            )
                        )
                    )
                )
                + (tl)
            ),
            fl,
            ...,
            tz=tz,
            c=c,
            z_0=z_0,
            z2=z2,
            tl=tl,
        )
        eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        eps = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (),
                0.00000000000000000021556988507621944,
                dtype=xp.float64,
                device=device,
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
                    <= (
                        xp.full(
                            (), 13875572859742453760, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                ix=ix,
            )
            if True:  # scope
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2: cond_0_0_1_2,
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1_2=cond_0_0_1_2,
                )
                if xp.any(cond_0_1_0_1_2):
                    if True:  # scope
                        cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda frac: utils._cast_bool(
                                xp,
                                (frac)
                                != (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1,
                            ...,
                            frac=frac,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            ub: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ub = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda fh, fl, eps: (fh) + ((fl) + (eps)),
                                ub,
                                ...,
                                fh=fh,
                                fl=fl,
                                eps=eps,
                            )
                            fh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1,
                                lambda fh, fl, eps: (fh) + ((fl) - (eps)),
                                fh,
                                ...,
                                fh=fh,
                                fl=fl,
                                eps=eps,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda ub, fh: utils._cast_bool(xp, (ub) != (fh)),
                                    cond_0_1_2_3_0,
                                    ...,
                                    ub=ub,
                                    fh=fh,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        tmp_0: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        tmp_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda x: as_exp2_accurate(xp, device, x),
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
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda fh, ie: as_ldexp(xp, device, fh, ie),
                            tmp_0_0,
                            ...,
                            fh=fh,
                            ie=ie,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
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
                cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2: ~(cond_0_0_1_2),
                    cond_0_1_0_1_2_3,
                    ...,
                    cond_0_0_1_2=cond_0_0_1_2,
                )
                if xp.any(cond_0_1_0_1_2_3):
                    ix = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda ie: utils._view_uint64_as_float64(
                            xp,
                            (
                                (xp.full((), 1, dtype=xp.uint64, device=device))
                                - (xp.astype(ie, xp.uint64))
                            )
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                        ),
                        ix,
                        ...,
                        ie=ie,
                    )
                    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_e = [e]
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda ix, fh, e_e: fasttwosum(xp, device, ix, fh, e_e),
                                tmp_0_0_1,
                                ...,
                                ix=ix,
                                fh=fh,
                                e_e=e_e,
                            )
                            e = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda e_e: e_e[0],
                                e,
                                ...,
                                e_e=e_e,
                            )

                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda tmp_0_0_1: tmp_0_0_1,
                            fh,
                            ...,
                            tmp_0_0_1=tmp_0_0_1,
                        )

                    fl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda fl, e: (fl) + (e),
                        fl,
                        ...,
                        fl=fl,
                        e=e,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda frac: utils._cast_bool(
                                xp,
                                (frac)
                                != (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            frac=frac,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            ub_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ub_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda fh, fl, eps: (fh) + ((fl) + (eps)),
                                ub_0,
                                ...,
                                fh=fh,
                                fl=fl,
                                eps=eps,
                            )
                            fh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda fh, fl, eps: (fh) + ((fl) - (eps)),
                                fh,
                                ...,
                                fh=fh,
                                fl=fl,
                                eps=eps,
                            )
                            if True:  # scope
                                cond_0_1_2_3_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda ub_0, fh: utils._cast_bool(
                                        xp, (ub_0) != (fh)
                                    ),
                                    cond_0_1_2_3_0_1,
                                    ...,
                                    ub_0=ub_0,
                                    fh=fh,
                                )
                                if xp.any(cond_0_1_2_3_0_1):
                                    if True:  # scope
                                        tmp_0_1: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        tmp_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1,
                                            lambda x: as_exp2_accurate(xp, device, x),
                                            tmp_0_1,
                                            ...,
                                            x=x,
                                        )
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda tmp_0_1: tmp_0_1,
                                                out,
                                                ...,
                                                tmp_0_1=tmp_0_1,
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
                        tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
                            lambda fh, frac: as_todenormal(
                                xp,
                                device,
                                fh,
                                xp.astype(
                                    utils._cast_bool(
                                        xp,
                                        (frac)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    xp.uint32,
                                ),
                            ),
                            tmp_0_1_0,
                            ...,
                            fh=fh,
                            frac=frac,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3,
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
