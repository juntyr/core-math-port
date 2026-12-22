# Correctly-rounded exp2m1 function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/exp2m1/exp2m1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

Q_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[5]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), 0.16666666679041395, dtype=xp.float64, device=device),
            xp.full((), 0.0416666666881331, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
T1: typing.Final[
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
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000015234778603368577,
                        dtype=xp.float64,
                        device=device,
                    ),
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
                    xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000007600838874027088,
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
                    xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001759325738772092,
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
                    xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000006656660436056593,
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
                    xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000052660368715706944,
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
                    xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005165856758795457,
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
                    xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003250710218863827,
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
                    xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005554203254218079,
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
                    xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000006644981499252301,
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
                    xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000189878163130253,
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
                    xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000067113898212968784,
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
                    xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001713594918243561,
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
                    xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007181536135519454,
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
                    xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008927282594831732,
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
                    xp.full((), 1.3690024229745905, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009593797919118849,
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
                    xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000009614213209051323,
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
            xp.stack(
                [
                    xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012031642489053655,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000030237581349939873,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005600377186075216,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003483994556892796,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014192920154284036,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000001016455327754295,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5255981507445384, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011024941712342561,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000007949834809697621,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000037812070533575275,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010136916471278304,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.593142151342267, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010094406542311964,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000024707192569797888,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000006712955084707084,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010125679913674773,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6636765803267364, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000058909926967131,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008199010020581497,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000080237193703977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001851380418263111,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003164389299292957,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002960140695448873,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000006429731796556572,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018227458427912087,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8142521755003989, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000009969531538920349,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003283107224245627,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009761887490727594,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000006122763413004143,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000034034035352165297,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010619946056195963,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000010332385960676326,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.9571441241754002, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008960767791036668,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000040388753109278167,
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
T2: typing.Final[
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
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0001692397053021, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009336185335478462,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0003385080526823, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005141333931318957,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0005078050469876, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000006962424022020573,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0006771306930664, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000051151232976856676,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0008464849957674, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008422990024586487,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.001015867959941, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002824522074776168,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0011852795904375, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007180424565592132,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0013547198921082, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018973728416792993,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0015241888698057, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009060441067269122,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0016936865283832, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000717327634990032,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0018632128726943, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001330719624672266,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.002032767907594, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000025726925943221118,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.002202351637938, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003929937785484517,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0023719640685822, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008461377247994717,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0025416052043845, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000419488324163994,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0027112750502025, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003636615928692264,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0028809736108952, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000026109440632439383,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0030507008913223, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001753078477982332,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0032204568963443, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005753923525628267,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0033902416308227, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008684922005117956,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0035600550996193, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009490035430981778,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0037298973075977, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000008710380605818422,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.003899768259621, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000034958916958571545,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.004069667960554, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009753787549840241,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0042395964152628, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010576221196292857,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0044095536286128, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004209188738127126,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0045795396054717, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000016700166857554788,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0047495543507072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000016231463554124514,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.004919597869188, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023028539278028117,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0050896701657839, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000016418046976773032,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.005259771245365, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000037266984318284137,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0054299011128027, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000009499186535455032,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0056000597729693, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000008680931314444582,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.005770247230737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004000547491030117,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.00594046349098, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000007190499111509974,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.006110708558573, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013908068671065783,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.006280982438391, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000814020864257305,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.00645128513531, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005762151043749534,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0066216166542072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000006745278477310457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0067919769999607, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018998557240346296,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.006962366177449, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000009637430032316407,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0071327841915512, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012528654462453979,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.007303231047148, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003020578887843694,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0074737067491204, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004869394258608565,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0076442113023503, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005224029937687453,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0078147447117207, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000009361543551478456,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.007985306982115, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000865251323306195,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0081558981184175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003252058756084308,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0083265181255139, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000009917232268060914,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0084971670082898, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007136047404162523,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0086678447716324, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001726868371224322,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0088385514204294, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000661995469367394,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0090092869595693, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000035654569015130204,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0091800513939415, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003717310013708818,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0093508447284363, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000007062572406825528,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0095216669679448, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001432141230342882,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0096925181173586, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001566818801313411,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0098633981815708, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011043695780393688,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0100343071654745, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005767317427160398,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0102052450739643, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004835484978440383,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0103762119119353, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000007015121289715442,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0105472076842836, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000007161802873619574,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.010718232395906, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000001050465913408405,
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
Q_2: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[9]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000009251858539246562, dtype=xp.float64, device=device
            ),
            xp.full((), 0.041666666666666664, dtype=xp.float64, device=device),
            xp.full((), 0.008333333333333333, dtype=xp.float64, device=device),
            xp.full((), 0.0013888890379584226, dtype=xp.float64, device=device),
            xp.full((), 0.000198412702925094, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
P: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[12]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000023192061105416476, dtype=xp.float64, device=device
            ),
            xp.full((), 0.24022650695910072, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000009496310139986098,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.055504108664821576, dtype=xp.float64, device=device),
            xp.full((), 0.009618129107628479, dtype=xp.float64, device=device),
            xp.full((), 0.0013333558146444934, dtype=xp.float64, device=device),
            xp.full((), 0.00015403530393357304, dtype=xp.float64, device=device),
            xp.full((), 0.00001525273353654919, dtype=xp.float64, device=device),
            xp.full((), 0.000001321548690146947, dtype=xp.float64, device=device),
            xp.full((), 0.00000010179912590809149, dtype=xp.float64, device=device),
            xp.full((), 0.000000007055252991927373, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
Q: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[22]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000023190468138463, dtype=xp.float64, device=device
            ),
            xp.full((), 0.24022650695910072, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000009493931253182943,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.05550410866482158, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000003165822290397403,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.009618129107628477, dtype=xp.float64, device=device),
            xp.full(
                (),
                0.00000000000000000028324606793531896,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.0013333558146428443, dtype=xp.float64, device=device),
            xp.full(
                (),
                0.000000000000000000013928063887458134,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.0001540353039338161, dtype=xp.float64, device=device),
            xp.full(
                (),
                0.000000000000000000011783588001919348,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.000015252733804059841, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.0000000000000000000008040883904075278,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.000001321548679014431, dtype=xp.float64, device=device),
            xp.full((), 0.00000010178086009239721, dtype=xp.float64, device=device),
            xp.full((), 0.000000007054911620801671, dtype=xp.float64, device=device),
            xp.full((), 0.00000000044455382716893877, dtype=xp.float64, device=device),
            xp.full((), 0.0000000000256784358907723, dtype=xp.float64, device=device),
            xp.full(
                (), 0.0000000000013691496662690397, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.00000000000006779360276982027, dtype=xp.float64, device=device
            ),
            xp.full(
                (), 0.0000000000000031191452583847997, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
)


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
    a_mul(xp, device, hi, lo, ah, bh)
    lo[0] = utils.mul_add_float64(xp, ah, bl, lo[0])
    lo[0] = utils.mul_add_float64(xp, al, bh, lo[0])


def fast_two_sum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    hi[0] = (a) + (b)
    e = (hi[0]) - (a)
    lo[0] = (b) - (e)


def fast_sum[Shape: tuple[int, ...], Device: utils.Device](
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
    fast_two_sum(xp, device, hi, lo, a, bh)
    lo[0] = (lo[0]) + (bl)


def q_1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    zh: utils.ShapedArray[Shape, Device, utils.float64],
    zl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    zh = xp.asarray(zh, copy=True)
    zl = xp.asarray(zl, copy=True)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (zh) + (zl)
    q: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    q = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, Q_1), 4),
        zh,
        utils._index_flat(xp, utils.Constant.eval(xp, device, Q_1), 3),
    )
    q = utils.mul_add_float64(
        xp, q, z, utils._index_flat(xp, utils.Constant.eval(xp, device, Q_1), 2)
    )
    fast_two_sum(
        xp,
        device,
        hi,
        lo,
        utils._index_flat(xp, utils.Constant.eval(xp, device, Q_1), 1),
        (q) * (z),
    )
    d_mul(xp, device, hi, lo, zh, zl, hi[0], lo[0])
    fast_sum(
        xp,
        device,
        hi,
        lo,
        utils._index_flat(xp, utils.Constant.eval(xp, device, Q_1), 0),
        hi[0],
        lo[0],
    )


def exp_1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    k = xp.round(
        (xh) * (xp.full((), 5909.278887481194, dtype=xp.float64, device=device))
    )
    kh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    kl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        hi_kh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_kh = [kh]
        lo_kl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_kl = [kl]
        s_mul(
            xp,
            device,
            hi_kh,
            lo_kl,
            k,
            xp.full((), 0.0001692253858788929, dtype=xp.float64, device=device),
            xp.full(
                (),
                0.000000000000000000005661735385366942,
                dtype=xp.float64,
                device=device,
            ),
        )
        kh = hi_kh[0]
        kl = lo_kl[0]

    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        hi_yh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_yh = [yh]
        lo_yl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_yl = [yl]
        fast_two_sum(xp, device, hi_yh, lo_yl, (xh) - (kh), xl)
        yh = hi_yh[0]
        yl = lo_yl[0]

    yl = (yl) - (kl)
    K: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    K = xp.astype(k, xp.int64)
    M: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    M = ((K) >> (xp.full((), 12, dtype=xp.int64, device=device))) + (
        xp.full((), 1023, dtype=xp.int64, device=device)
    )
    i2: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i2 = ((K) >> (xp.full((), 6, dtype=xp.int64, device=device))) & (
        xp.full((), 63, dtype=xp.int64, device=device)
    )
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i1 = (K) & (xp.full((), 63, dtype=xp.int64, device=device))
    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1h = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T1), xp.astype(i2, xp.uint64)
        ),
        0,
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1l = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T1), xp.astype(i2, xp.uint64)
        ),
        1,
    )
    t2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t2h = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T2), xp.astype(i1, xp.uint64)
        ),
        0,
    )
    t2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t2l = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T2), xp.astype(i1, xp.uint64)
        ),
        1,
    )
    d_mul(xp, device, hi, lo, t2h, t2l, t1h, t1l)
    qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        hi_qh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_qh = [qh]
        lo_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ql = [ql]
        q_1(xp, device, hi_qh, lo_ql, yh, yl)
        qh = hi_qh[0]
        ql = lo_ql[0]

    d_mul(xp, device, hi, lo, hi[0], lo[0], qh, ql)
    _d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    _d = utils._view_uint64_as_float64(
        xp,
        xp.astype((M) << (xp.full((), 52, dtype=xp.int64, device=device)), xp.uint64),
    )
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (M) == (xp.full((), 2047, dtype=xp.int64, device=device))
        )
        if xp.any(cond):
            hi[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda hi: (hi[0]) * (xp.full((), 2, dtype=xp.float64, device=device)),
                hi[0],
                ...,
                hi=hi,
            )
            lo[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda lo: (lo[0]) * (xp.full((), 2, dtype=xp.float64, device=device)),
                lo[0],
                ...,
                lo=lo,
            )
            _d = utils._apply_where_with_out(
                xp,
                cond,
                lambda M: utils._view_uint64_as_float64(
                    xp,
                    xp.astype(
                        ((M) - (xp.full((), 1, dtype=xp.int64, device=device)))
                        << (xp.full((), 52, dtype=xp.int64, device=device)),
                        xp.uint64,
                    ),
                ),
                _d,
                ...,
                M=M,
            )

    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def q_2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    zh: utils.ShapedArray[Shape, Device, utils.float64],
    zl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    zh = xp.asarray(zh, copy=True)
    zl = xp.asarray(zl, copy=True)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (zh) + (zl)
    q: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    q = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 8),
        zh,
        utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 7),
    )
    q = utils.mul_add_float64(
        xp, q, z, utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 6)
    )
    q = utils.mul_add_float64(
        xp, q, z, utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 5)
    )
    a_mul(xp, device, hi, lo, q, z)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t = [t]
        fast_two_sum(
            xp,
            device,
            hi,
            lo_t,
            utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 3),
            hi[0],
        )
        t = lo_t[0]

    lo[0] = (lo[0]) + (
        (t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 4))
    )
    d_mul(xp, device, hi, lo, hi[0], lo[0], zh, zl)
    if True:  # scope
        lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0 = [t]
        fast_two_sum(
            xp,
            device,
            hi,
            lo_t_0,
            utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 2),
            hi[0],
        )
        t = lo_t_0[0]

    lo[0] = (lo[0]) + (t)
    d_mul(xp, device, hi, lo, hi[0], lo[0], zh, zl)
    if True:  # scope
        lo_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1 = [t]
        fast_two_sum(
            xp,
            device,
            hi,
            lo_t_0_1,
            utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 1),
            hi[0],
        )
        t = lo_t_0_1[0]

    lo[0] = (lo[0]) + (t)
    d_mul(xp, device, hi, lo, hi[0], lo[0], zh, zl)
    if True:  # scope
        lo_t_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_0 = [t]
        fast_two_sum(
            xp,
            device,
            hi,
            lo_t_0_0,
            utils._index_flat(xp, utils.Constant.eval(xp, device, Q_2), 0),
            hi[0],
        )
        t = lo_t_0_0[0]

    lo[0] = (lo[0]) + (t)


def exp_2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    x = xp.asarray(x, copy=True)
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    k = xp.round((x) * (xp.full((), 4096, dtype=xp.float64, device=device)))
    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yh = utils.mul_add_float64(
        xp, -(k), xp.full((), 0.000244140625, dtype=xp.float64, device=device), x
    )
    if True:  # scope
        hi_yh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_yh = [yh]
        lo_yl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_yl = [yl]
        s_mul(
            xp,
            device,
            hi_yh,
            lo_yl,
            yh,
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000023190468138462996, dtype=xp.float64, device=device
            ),
        )
        yh = hi_yh[0]
        yl = lo_yl[0]

    K: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    K = xp.astype(k, xp.int64)
    M: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    M = ((K) >> (xp.full((), 12, dtype=xp.int64, device=device))) + (
        xp.full((), 1023, dtype=xp.int64, device=device)
    )
    i2: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i2 = ((K) >> (xp.full((), 6, dtype=xp.int64, device=device))) & (
        xp.full((), 63, dtype=xp.int64, device=device)
    )
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i1 = (K) & (xp.full((), 63, dtype=xp.int64, device=device))
    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1h = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T1), xp.astype(i2, xp.uint64)
        ),
        0,
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1l = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T1), xp.astype(i2, xp.uint64)
        ),
        1,
    )
    t2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t2h = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T2), xp.astype(i1, xp.uint64)
        ),
        0,
    )
    t2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t2l = utils._index_flat(
        xp,
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, T2), xp.astype(i1, xp.uint64)
        ),
        1,
    )
    d_mul(xp, device, hi, lo, t2h, t2l, t1h, t1l)
    qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        hi_qh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_qh = [qh]
        lo_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ql = [ql]
        q_2(xp, device, hi_qh, lo_ql, yh, yl)
        qh = hi_qh[0]
        ql = lo_ql[0]

    d_mul(xp, device, hi, lo, hi[0], lo[0], qh, ql)
    _d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    _d = utils._view_uint64_as_float64(
        xp,
        xp.astype((M) << (xp.full((), 52, dtype=xp.int64, device=device)), xp.uint64),
    )
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (M) == (xp.full((), 2047, dtype=xp.int64, device=device))
        )
        if xp.any(cond):
            hi[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda hi: (hi[0]) * (xp.full((), 2, dtype=xp.float64, device=device)),
                hi[0],
                ...,
                hi=hi,
            )
            lo[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda lo: (lo[0]) * (xp.full((), 2, dtype=xp.float64, device=device)),
                lo[0],
                ...,
                lo=lo,
            )
            _d = utils._apply_where_with_out(
                xp,
                cond,
                lambda M: utils._view_uint64_as_float64(
                    xp,
                    xp.astype(
                        ((M) - (xp.full((), 1, dtype=xp.int64, device=device)))
                        << (xp.full((), 52, dtype=xp.int64, device=device)),
                        xp.uint64,
                    ),
                ),
                _d,
                ...,
                M=M,
            )

    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def exp2m1_fast_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x4 = (x2) * (x2)
    c8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c8 = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 10),
        x,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 9),
    )
    c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c6 = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 8),
        x,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 7),
    )
    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c4 = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 6),
        x,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 5),
    )
    c8 = utils.mul_add_float64(
        xp, utils._index_flat(xp, utils.Constant.eval(xp, device, P), 11), x2, c8
    )
    c4 = utils.mul_add_float64(xp, c6, x2, c4)
    c4 = utils.mul_add_float64(xp, c8, x4, c4)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    a_mul(xp, device, h, l, c4, x)
    if True:  # scope
        lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t = [t]
        fast_two_sum(
            xp,
            device,
            h,
            lo_t,
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 4),
            h[0],
        )
        t = lo_t[0]

    l[0] = (l[0]) + (t)
    s_mul(xp, device, h, l, x, h[0], l[0])
    if True:  # scope
        lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0 = [t]
        fast_two_sum(
            xp,
            device,
            h,
            lo_t_0,
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 2),
            h[0],
        )
        t = lo_t_0[0]

    l[0] = (l[0]) + (
        (t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, P), 3))
    )
    s_mul(xp, device, h, l, x, h[0], l[0])
    if True:  # scope
        lo_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1 = [t]
        fast_two_sum(
            xp,
            device,
            h,
            lo_t_0_1,
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 0),
            h[0],
        )
        t = lo_t_0_1[0]

    l[0] = (l[0]) + (
        (t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, P), 1))
    )
    s_mul(xp, device, h, l, x, h[0], l[0])
    if True:  # scope
        out = (
            xp.full(
                (),
                0.00000000000000000001768181277393352,
                dtype=xp.float64,
                device=device,
            )
        ) * (h[0])
        return out

    return out


def exp2m1_fast[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
    tiny: utils.ShapedArray[Shape, Device, utils.int32],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    tiny = xp.asarray(tiny, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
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
                lambda tiny: utils._cast_bool(
                    xp, (tiny) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                tiny=tiny,
            )
            if xp.any(cond_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda h, l, x: exp2m1_fast_tiny(xp, device, h, l, x),
                        tmp,
                        ...,
                        h=h,
                        l=l,
                        x=x,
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

        utils._apply_where_else_fill_with_out(
            xp,
            cond,
            lambda h, l, x: s_mul(
                xp,
                device,
                h,
                l,
                x,
                xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    0.000000000000000023190468138462996,
                    dtype=xp.float64,
                    device=device,
                ),
            ),
            0,
            ...,
            h=h,
            l=l,
            x=x,
        )
        utils._apply_where_else_fill_with_out(
            xp, cond, lambda h, l: exp_1(xp, device, h, l, h[0], l[0]), 0, ..., h=h, l=l
        )
        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: utils._cast_bool(
                    xp, (x) >= (xp.full((), 0, dtype=xp.float64, device=device))
                ),
                cond_0_0,
                ...,
                x=x,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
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
                    if True:  # scope
                        lo_u: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        lo_u = [u]
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1,
                            lambda h, lo_u: fast_two_sum(
                                xp,
                                device,
                                h,
                                lo_u,
                                h[0],
                                xp.full((), -1, dtype=xp.float64, device=device),
                            ),
                            0,
                            ...,
                            h=h,
                            lo_u=lo_u,
                        )
                        u = utils._apply_where_with_out(
                            xp, cond_0_1, lambda lo_u: lo_u[0], u, ..., lo_u=lo_u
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
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_0,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0):
                    if True:  # scope
                        lo_u_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        lo_u_0 = [u]
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1_0,
                            lambda h, lo_u_0: fast_two_sum(
                                xp,
                                device,
                                h,
                                lo_u_0,
                                xp.full((), -1, dtype=xp.float64, device=device),
                                h[0],
                            ),
                            0,
                            ...,
                            h=h,
                            lo_u_0=lo_u_0,
                        )
                        u = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda lo_u_0: lo_u_0[0],
                            u,
                            ...,
                            lo_u_0=lo_u_0,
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

        l[0] = utils._apply_where_with_out(
            xp, cond, lambda l, u: (l[0]) + (u), l[0], ..., l=l, u=u
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda h: (
                    (
                        xp.full(
                            (),
                            0.0000000000000000000005327043144841498,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (h[0])
                ),
                out,
                ...,
                h=h,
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


def exp2m1_accurate_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    exceptions: utils.ShapedArray[
        tuple[typing.Literal[59], typing.Literal[3]], Device, utils.float64
    ]
    exceptions = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), -0.12278409237595427, dtype=xp.float64, device=device),
                    xp.full((), -0.08158640209756125, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000019316624209121148,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.10038038917415064, dtype=xp.float64, device=device),
                    xp.full((), -0.06721298481552045, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000085099522220368,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.044870511267564674, dtype=xp.float64, device=device),
                    xp.full((), -0.030623180795555503, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000288322087026596,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.004777485592554721, dtype=xp.float64, device=device),
                    xp.full((), -0.003306023697638213, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000021684043449710086,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.002963679682293283, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0020521576551170684, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000021684043449710086,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0020172549508062966, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0013972774791501917, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000010842021724855043,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0017078509440462278, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.001183091661259104, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000010845443442462133,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0005116368358408819, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00035457675303318805, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000009234219519312202,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00007545337463355651, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000052298926254455155, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000069219315866129096,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000037878404784198557, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00002625496481265408, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000009754132400515731,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000009399783560693283, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000065154122475777, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000005439963814805675,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000005650832172979455, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003916850717638336, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000004235164736271501,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000003044811089940802, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000021104999952218727, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000021175823681357506,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000023982937350444826, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000001662369158863522, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000010587911840678753,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000010099616299378509, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000007000518112287646, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000772686093667396,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000010027057201916185, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000006950224013539687, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000008169896224786663,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000001799943925980855, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000012476259796310927, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000013234889800848441,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000126150797255502, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000008744106562007029, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000018231073397823436,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000009362744406199928, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000006489759676875967, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000016970126136299796,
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
                        -0.0000000022947124197232864,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000015905734426621239,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000005913065932532891,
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
                        -0.0000000017479662015776751,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000012115978436036578,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000010339757656912845,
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
                        -0.0000000001005320249507885,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000006968348964819323,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000003532779497252999,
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
                        -0.00000000005281545939454397,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000003660888676863632,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000014622604822287468,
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
                        -0.00000000005090413106879984,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000003528405492857004,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000003231174267785264,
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
                        -0.0000000000006491833564702144,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000004499796132036698,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000025243548967072375,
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
                        -0.0000000000003712109138435508,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000002573037983237049,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000089947960050721,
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
                        -0.00000000000007971326932106605,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000005525302788311099,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000003155443620884047,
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
                        -0.0000000000000709097883252254,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000049150919851731304,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000004826489467987332,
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
                        -0.00000000000005270032560375819,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000003652908210683542,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000004185674174915627,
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
                        -0.00000000000000750338065435211,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000052009471452321885,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000031451450496577893,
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
                        -0.0000000000000014670155695310487,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000010168577058579883,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000008331716821305256,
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
                        -0.0000000000000010237965477254078,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000007096416905228716,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000013698447562149587,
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
                        -0.0000000000000005209619764979153,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000036110332518846645,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000001724227188272615,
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
                        0.0000000000000005431177824170555,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000003764605595943519,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000000002599514657450709,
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
                        0.0000000000000005754661934429896,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000003988827694925724,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000003137048468313579,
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
                        0.0000000000000010332934283789047,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000007162244265719578,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000000005911256329814553,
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
                        0.000000000000001628694478899465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000001128924986042714,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000009160131595271457,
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
                        0.0000000000000034879997433782045,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000002417697187916418,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000019721522630525293,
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
                        0.000000000000012517717913690074,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000008676620878919033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000004417297514296508,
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
                        0.000000000001521976864389819,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000010549539724298258,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000014774042685348398,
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
                        0.000000000007054327681144706,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000048896873429433844,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000002690753644081643,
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
                        0.00000000000735564417154007,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000005098544018718192,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000403896783473158,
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
                        0.000000000016449718530381023,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000011402076020403297,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000003604636283115757,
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
                        0.000000000017132578624936076,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000011875398569666537,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000807793566946316,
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
                        0.000000000049499228111234884,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000034310250405784647,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000003231174267785264,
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
                        0.00000000007225006444518273,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000005007992846670676,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000004669061481826341,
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
                        0.00000000020078648793383584,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000013917458801555659,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000012924697071141056,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000001418333740990071, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000009831140384928735, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000499759669826509,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000028217479246444796, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000019558866373456605, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000011519305354074444,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000013238547648287946, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009176262398138216, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000006617444900424221,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000029283501565567025, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000002029777860709433, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000013234889800848443,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000030484671563110977, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000021130366376727915, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000013234889800848441,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000026115998741058626, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000018102394741242213, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000013166393149136769,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001234400030369351, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00008556575061339192, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000004676430733617873,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0002027927077448631, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00014057507336120726, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000013552527156068804,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00022734989526060226, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.00015759935637441, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000009231549821628936,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0030514476928963957, dtype=xp.float64, device=device),
                    xp.full((), 0.0021173407718394384, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000017054967754271135,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.022128796799082185, dtype=xp.float64, device=device),
                    xp.full((), 0.015456751864736393, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000001343601697767561,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11441890823353033, dtype=xp.float64, device=device),
                    xp.full((), 0.08253893037722897, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000005258700447901321,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    c: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    if True:  # scope
        a = xp.full((), 0, dtype=xp.int32, device=device)
        b = xp.full((), 59, dtype=xp.int32, device=device)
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
                        xp,
                        ((a) + (xp.full((), 1, dtype=xp.int32, device=device))) == (b),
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
                    c = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
                    if True:  # scope
                        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                            (), dtype=xp.bool, device=device
                        )
                        cond_0 = utils._cast_bool(
                            xp,
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(c, xp.uint64)
                                    ),
                                    0,
                                )
                            )
                            <= (x),
                        )
                        if True:  # scope
                            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0 = cond_0
                            if xp.any(cond_0_0):
                                a = utils._apply_where_with_out(
                                    xp, cond_0_0, lambda c: c, a, ..., c=c
                                )

                        if True:  # scope
                            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0_1 = ~(cond_0)
                            if xp.any(cond_0_0_1):
                                b = utils._apply_where_with_out(
                                    xp, cond_0_0_1, lambda c: c, b, ..., c=c
                                )

                if xp.all(r_break):
                    break

    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_1 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0_1):
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda x, exceptions, a: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        utils._index_flat(
                            xp,
                            utils._index_flat(xp, exceptions, xp.astype(a, xp.uint64)),
                            0,
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                x=x,
                exceptions=exceptions,
                a=a,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda exceptions, a: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(a, xp.uint64)
                                    ),
                                    1,
                                )
                            )
                            + (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(a, xp.uint64)
                                    ),
                                    2,
                                )
                            )
                        ),
                        out,
                        ...,
                        exceptions=exceptions,
                        a=a,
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2,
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

        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        x2 = utils._apply_where_with_out(
            xp, cond_0_1, lambda x: (x) * (x), x2, ..., x=x
        )
        x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        x4 = utils._apply_where_with_out(
            xp, cond_0_1, lambda x2: (x2) * (x2), x4, ..., x2=x2
        )
        c13: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c13 = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda x: utils.mul_add_float64(
                xp,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 20),
                x,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 19),
            ),
            c13,
            ...,
            x=x,
        )
        c11: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c11 = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda x: utils.mul_add_float64(
                xp,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 18),
                x,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 17),
            ),
            c11,
            ...,
            x=x,
        )
        c13 = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda x2, c13: utils.mul_add_float64(
                xp,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 21),
                x2,
                c13,
            ),
            c13,
            ...,
            x2=x2,
            c13=c13,
        )
        if True:  # scope
            hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h = [h]
            lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h, lo_l, x, c11, x2, c13, x4: fast_two_sum(
                    xp,
                    device,
                    hi_h,
                    lo_l,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 15),
                    (
                        (
                            (
                                utils._index_flat(
                                    xp, utils.Constant.eval(xp, device, Q), 16
                                )
                            )
                            * (x)
                        )
                        + ((c11) * (x2))
                    )
                    + ((c13) * (x4)),
                ),
                0,
                ...,
                hi_h=hi_h,
                lo_l=lo_l,
                x=x,
                c11=c11,
                x2=x2,
                c13=c13,
                x4=x4,
            )
            h = utils._apply_where_with_out(
                xp, cond_0_1, lambda hi_h: hi_h[0], h, ..., hi_h=hi_h
            )
            l = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_l: lo_l[0], l, ..., lo_l=lo_l
            )

        if True:  # scope
            hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0 = [h]
            lo_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0, lo_l_0, x, h, l: s_mul(
                    xp, device, hi_h_0, lo_l_0, x, h, l
                ),
                0,
                ...,
                hi_h_0=hi_h_0,
                lo_l_0=lo_l_0,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp, cond_0_1, lambda hi_h_0: hi_h_0[0], h, ..., hi_h_0=hi_h_0
            )
            l = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_l_0: lo_l_0[0], l, ..., lo_l_0=lo_l_0
            )

        if True:  # scope
            hi_h_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1 = [h]
            lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1, lo_t, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1,
                    lo_t,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 14),
                    h,
                ),
                0,
                ...,
                hi_h_0_1=hi_h_0_1,
                lo_t=lo_t,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp, cond_0_1, lambda hi_h_0_1: hi_h_0_1[0], h, ..., hi_h_0_1=hi_h_0_1
            )
            t = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_t: lo_t[0], t, ..., lo_t=lo_t
            )

        l = utils._apply_where_with_out(
            xp, cond_0_1, lambda l, t: (l) + (t), l, ..., l=l, t=t
        )
        if True:  # scope
            hi_h_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0 = [h]
            lo_l_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_1 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0, lo_l_0_1, x, h, l: s_mul(
                    xp, device, hi_h_0_0, lo_l_0_1, x, h, l
                ),
                0,
                ...,
                hi_h_0_0=hi_h_0_0,
                lo_l_0_1=lo_l_0_1,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp, cond_0_1, lambda hi_h_0_0: hi_h_0_0[0], h, ..., hi_h_0_0=hi_h_0_0
            )
            l = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_l_0_1: lo_l_0_1[0], l, ..., lo_l_0_1=lo_l_0_1
            )

        if True:  # scope
            hi_h_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1_2 = [h]
            lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2, lo_t_0, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2,
                    lo_t_0,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 12),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2=hi_h_0_1_2,
                lo_t_0=lo_t_0,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2: hi_h_0_1_2[0],
                h,
                ...,
                hi_h_0_1_2=hi_h_0_1_2,
            )
            t = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_t_0: lo_t_0[0], t, ..., lo_t_0=lo_t_0
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + (
                    (t)
                    + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 13))
                )
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0_1 = [h]
            lo_l_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_0 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1, lo_l_0_0, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1, lo_l_0_0, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1=hi_h_0_0_1,
                lo_l_0_0=lo_l_0_0,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1: hi_h_0_0_1[0],
                h,
                ...,
                hi_h_0_0_1=hi_h_0_0_1,
            )
            l = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_l_0_0: lo_l_0_0[0], l, ..., lo_l_0_0=lo_l_0_0
            )

        if True:  # scope
            hi_h_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1_2_3 = [h]
            lo_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_1 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3, lo_t_0_1, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3,
                    lo_t_0_1,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 10),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3=hi_h_0_1_2_3,
                lo_t_0_1=lo_t_0_1,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3: hi_h_0_1_2_3[0],
                h,
                ...,
                hi_h_0_1_2_3=hi_h_0_1_2_3,
            )
            t = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_t_0_1: lo_t_0_1[0], t, ..., lo_t_0_1=lo_t_0_1
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + (
                    (t)
                    + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 11))
                )
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0_1_2 = [h]
            lo_l_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_1_2 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2, lo_l_0_1_2, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2, lo_l_0_1_2, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2=hi_h_0_0_1_2,
                lo_l_0_1_2=lo_l_0_1_2,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2: hi_h_0_0_1_2[0],
                h,
                ...,
                hi_h_0_0_1_2=hi_h_0_0_1_2,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_1_2: lo_l_0_1_2[0],
                l,
                ...,
                lo_l_0_1_2=lo_l_0_1_2,
            )

        if True:  # scope
            hi_h_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1_2_3_4 = [h]
            lo_t_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_0 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4, lo_t_0_0, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4,
                    lo_t_0_0,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 8),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4=hi_h_0_1_2_3_4,
                lo_t_0_0=lo_t_0_0,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4: hi_h_0_1_2_3_4[0],
                h,
                ...,
                hi_h_0_1_2_3_4=hi_h_0_1_2_3_4,
            )
            t = utils._apply_where_with_out(
                xp, cond_0_1, lambda lo_t_0_0: lo_t_0_0[0], t, ..., lo_t_0_0=lo_t_0_0
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 9)))
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0_1_2_3 = [h]
            lo_l_0_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_0_1 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3, lo_l_0_0_1, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3, lo_l_0_0_1, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3=hi_h_0_0_1_2_3,
                lo_l_0_0_1=lo_l_0_0_1,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3: hi_h_0_0_1_2_3[0],
                h,
                ...,
                hi_h_0_0_1_2_3=hi_h_0_0_1_2_3,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_0_1: lo_l_0_0_1[0],
                l,
                ...,
                lo_l_0_0_1=lo_l_0_0_1,
            )

        if True:  # scope
            hi_h_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1_2_3_4_5 = [h]
            lo_t_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_1_2 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5, lo_t_0_1_2, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4_5,
                    lo_t_0_1_2,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 6),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4_5=hi_h_0_1_2_3_4_5,
                lo_t_0_1_2=lo_t_0_1_2,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5: hi_h_0_1_2_3_4_5[0],
                h,
                ...,
                hi_h_0_1_2_3_4_5=hi_h_0_1_2_3_4_5,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_t_0_1_2: lo_t_0_1_2[0],
                t,
                ...,
                lo_t_0_1_2=lo_t_0_1_2,
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 7)))
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0_1_2_3_4 = [h]
            lo_l_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_1_2_3 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4, lo_l_0_1_2_3, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3_4, lo_l_0_1_2_3, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3_4=hi_h_0_0_1_2_3_4,
                lo_l_0_1_2_3=lo_l_0_1_2_3,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4: hi_h_0_0_1_2_3_4[0],
                h,
                ...,
                hi_h_0_0_1_2_3_4=hi_h_0_0_1_2_3_4,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_1_2_3: lo_l_0_1_2_3[0],
                l,
                ...,
                lo_l_0_1_2_3=lo_l_0_1_2_3,
            )

        if True:  # scope
            hi_h_0_1_2_3_4_5_6: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1_2_3_4_5_6 = [h]
            lo_t_0_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_0_1 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6, lo_t_0_0_1, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4_5_6,
                    lo_t_0_0_1,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 4),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4_5_6=hi_h_0_1_2_3_4_5_6,
                lo_t_0_0_1=lo_t_0_0_1,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6: hi_h_0_1_2_3_4_5_6[0],
                h,
                ...,
                hi_h_0_1_2_3_4_5_6=hi_h_0_1_2_3_4_5_6,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_t_0_0_1: lo_t_0_0_1[0],
                t,
                ...,
                lo_t_0_0_1=lo_t_0_0_1,
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 5)))
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0_1_2_3_4_5 = [h]
            lo_l_0_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_0_1_2 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5, lo_l_0_0_1_2, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3_4_5, lo_l_0_0_1_2, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3_4_5=hi_h_0_0_1_2_3_4_5,
                lo_l_0_0_1_2=lo_l_0_0_1_2,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5: hi_h_0_0_1_2_3_4_5[0],
                h,
                ...,
                hi_h_0_0_1_2_3_4_5=hi_h_0_0_1_2_3_4_5,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_0_1_2: lo_l_0_0_1_2[0],
                l,
                ...,
                lo_l_0_0_1_2=lo_l_0_0_1_2,
            )

        if True:  # scope
            hi_h_0_1_2_3_4_5_6_7: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1_2_3_4_5_6_7 = [h]
            lo_t_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_1_2_3 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7, lo_t_0_1_2_3, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4_5_6_7,
                    lo_t_0_1_2_3,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 2),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4_5_6_7=hi_h_0_1_2_3_4_5_6_7,
                lo_t_0_1_2_3=lo_t_0_1_2_3,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7: hi_h_0_1_2_3_4_5_6_7[0],
                h,
                ...,
                hi_h_0_1_2_3_4_5_6_7=hi_h_0_1_2_3_4_5_6_7,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_t_0_1_2_3: lo_t_0_1_2_3[0],
                t,
                ...,
                lo_t_0_1_2_3=lo_t_0_1_2_3,
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 3)))
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1_2_3_4_5_6: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_0_1_2_3_4_5_6 = [h]
            lo_l_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_1_2_3_4 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6, lo_l_0_1_2_3_4, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3_4_5_6, lo_l_0_1_2_3_4, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3_4_5_6=hi_h_0_0_1_2_3_4_5_6,
                lo_l_0_1_2_3_4=lo_l_0_1_2_3_4,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6: hi_h_0_0_1_2_3_4_5_6[0],
                h,
                ...,
                hi_h_0_0_1_2_3_4_5_6=hi_h_0_0_1_2_3_4_5_6,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_1_2_3_4: lo_l_0_1_2_3_4[0],
                l,
                ...,
                lo_l_0_1_2_3_4=lo_l_0_1_2_3_4,
            )

        if True:  # scope
            hi_h_0_1_2_3_4_5_6_7_8: list[
                utils.ShapedArray[Shape, Device, utils.float64]
            ]
            hi_h_0_1_2_3_4_5_6_7_8 = [h]
            lo_t_0_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_0_1_2 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7_8, lo_t_0_0_1_2, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8,
                    lo_t_0_0_1_2,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 0),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4_5_6_7_8=hi_h_0_1_2_3_4_5_6_7_8,
                lo_t_0_0_1_2=lo_t_0_0_1_2,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7_8: hi_h_0_1_2_3_4_5_6_7_8[0],
                h,
                ...,
                hi_h_0_1_2_3_4_5_6_7_8=hi_h_0_1_2_3_4_5_6_7_8,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_t_0_0_1_2: lo_t_0_0_1_2[0],
                t,
                ...,
                lo_t_0_0_1_2=lo_t_0_0_1_2,
            )

        l = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, t: (
                (l)
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 1)))
            ),
            l,
            ...,
            l=l,
            t=t,
        )
        if True:  # scope
            hi_h_0_0_1_2_3_4_5_6_7: list[
                utils.ShapedArray[Shape, Device, utils.float64]
            ]
            hi_h_0_0_1_2_3_4_5_6_7 = [h]
            lo_l_0_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_0_1_2_3 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6_7, lo_l_0_0_1_2_3, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3_4_5_6_7, lo_l_0_0_1_2_3, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3_4_5_6_7=hi_h_0_0_1_2_3_4_5_6_7,
                lo_l_0_0_1_2_3=lo_l_0_0_1_2_3,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6_7: hi_h_0_0_1_2_3_4_5_6_7[0],
                h,
                ...,
                hi_h_0_0_1_2_3_4_5_6_7=hi_h_0_0_1_2_3_4_5_6_7,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_0_1_2_3: lo_l_0_0_1_2_3[0],
                l,
                ...,
                lo_l_0_0_1_2_3=lo_l_0_0_1_2_3,
            )

        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda h, l: (h) + (l), out, ..., h=h, l=l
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
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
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
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
            )


def exp2m1_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    ux: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ux = utils._view_float64_as_uint64(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ax = (ux) & (xp.full((), 9223372036854775807, dtype=xp.uint64, device=device))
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
                    xp,
                    (ax)
                    <= (
                        xp.full((), 4593671619917905920, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: exp2m1_accurate_tiny(xp, device, x),
                        tmp,
                        ...,
                        x=x,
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

        exceptions: utils.ShapedArray[
            tuple[typing.Literal[93], typing.Literal[3]], Device, utils.float64
        ]
        exceptions = xp.stack(
            [
                xp.stack(
                    [
                        xp.full(
                            (), -1.8520870847455853, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.7230086334424767, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000002763207800340289,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), -1.61858796079535, dtype=xp.float64, device=device),
                        xp.full(
                            (), -0.6743459578520525, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000011941720287229393,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.9474027387296536, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.4814348131379837, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000022198146036763223,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.9042110819962906, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.46567518765304955, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000023650526540710913,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.8520870847455853, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.44601726688495336, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000005526415600680578,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.808367782247107, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.4289724655984942, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000023226473648247815,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.7285352295947867, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.39648364606762826, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000011504412166628595,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), -0.61858796079535, dtype=xp.float64, device=device),
                        xp.full(
                            (), -0.34869191570410507, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000023883440574458786,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.5942709405182012, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.3376208990512553, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000022070625490270187,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.47095680395564515, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.278514054725795, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000001564001278124733,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.4557538400279928, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2708709134882273, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000012745097218201565,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.41105730737700524, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.24792799903904633, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004299807490032733,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.382964523377998, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2331398129041458, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000013877787807814444,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.36504995353993586, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.22355800988894428, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000036798521217039216,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.35688257177933275, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.21914995265826914, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000036887354133403357,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.3547058369349735, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2179709187269862, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000001711291915993198,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.35169525198408874, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.21633729336254967, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000016053630964954237,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.34154895264687657, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.21080646250876608, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000003040426026215861,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.3379506223107506, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.20883562088108298, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005134736273492817,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.3320554611234142, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2055961395371323, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004788941028761817,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.2985944140751486, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.18695585844053372, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000009059659809176579,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.28636861270915265, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.18003661855896874, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005973237530964472,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.2678571976328644, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.16944776937795356, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000026657086124455654,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.2647725161934817, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.1676700340464701, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000007785729424020513,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.24972527598613406, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.15894344249261497, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005316368098731497,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.24928514095356566, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.15868681519627215, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000025355337784844736,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.24045294541051004, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.15352048823462403, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000014769477613824572,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.22876988070583898, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.1466377958906263, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000025337750868351288,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.20706585793531793, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.13370269031823692, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000017705341265753075,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.19687139849015434, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.12755952854887723, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005779443747360864,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.19376966383928576, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.1256817998335444, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000006034783190399815,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.18188424020216856, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.11844911054121303, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000022916716917839982,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.17416552564054666, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.11371999276212698, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000006957734905027512,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.1658083487741203, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.10857109231746977, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000010224161085392742,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.16390986076595385, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.10739726066792046, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000031531242052051983,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.16219315086590466, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.10633449135885097, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000000525870290638843,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.15801179805422155, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.10374062987970402, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000002891082980488416,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.15701201244795443, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.10311930815147323, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005322457926713573,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.1524686626423359, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.10029039032065237, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000036075463958728867,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.14856337056759403, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.09785162911505503, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000009591341377086037,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.14230054931343158, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.09392683900450187, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000047398980921873797,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.12829765408101035, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.08508961390664284, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000006938893903907206,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.1280929859094549, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.08495981078573304, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000037714089123867956,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.12501320266431476, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0830043486181446, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000008854544022105633,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.12833917203434814, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0930346771299503, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000069388939039072245,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.12870625393996366, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.09331282621232331, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000010473037500343054,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.13192655555247917, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.09575598248852821, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000012891693602927795,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.13335424047101746, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.09684087469417542, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000003707116206081038,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.13591787505035263, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.09879166743548264, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000006938893903907223,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.13680944368136638, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.09947091767399172, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000416862566600075,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.13795472197301234, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.10034407525522866, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000008941642349613568,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.13852252895512573, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.10077722709688569, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005576541336266701,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.14631957712702348, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1067424848789264, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000017372098729822643,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.1473361998443215, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1075226470331841, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000008328178421239903,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.14791291525441475, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.10796546623009329, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000011052831201361156,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.15906578131639196, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1165638718178263, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000005838779669065298,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.16415243398235257, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.12050759985968686, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000016958964973411552,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.16813419521156844, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1236044125191935, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000007779593962881657,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.17149492916832731, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.12622488118054445, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000002939012239892907,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.1763219145563831, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.12999932790042631, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000007907818081884413,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.1778592311907721, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.13120408191572352, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000005084171618346085,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.17939237457430027, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.13240684469304312, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000025317595767410884,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.18468229582695816, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1365666557945317, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000042386142573374313,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.18613422030675938, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1377110692466338, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000016763434553287518,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.19163221775289296, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.14205506880301155, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004645294729649563,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.19525848271281604, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.14492927526711916, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000009277933914417966,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.19649005786728485, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.14590707614743637, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000026306572220810313,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.20332096113952025, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.15134560650410936, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000016644777578435404,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.21096706717947697, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.15746379492488025, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000011875083421952802,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.21529875541619667, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.16094429955046682, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000046783636664734545,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.2205523818433618, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1651796272822403, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000027212826381880124,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.2293328410314304, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.17229270957700035, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000020473300519756756,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.23892817296061505, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.18011558780124676, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000012842322230658052,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 0.27169886789535, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.20722858172968722, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000019007883997805824,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.2912296911110705, dtype=xp.float64, device=device
                        ),
                        xp.full((), 0.223682847859329, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000003691542481817897,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.38141203920465006, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.30261616859178986, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004776688114891757,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 0.40847378373504, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.3272809505659345, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000027755575615628883,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4297210029004063, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.3469730658722428, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000027755575615628877,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.43275556944523513, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.3498092724902501, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000020030894781073616,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.43877072478005513, dtype=xp.float64, device=device
                        ),
                        xp.full((), 0.355448899747718, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005488614037509684,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4924437140826445, dtype=xp.float64, device=device
                        ),
                        xp.full((), 0.406825815555895, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.000000000000000000000000000000016502994399494628,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.5442461599720072, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.45825817302354543, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000002549019443640313,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.5593207134779832, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4735752276028194, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000027755575615628907,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.6452941630650265, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.5640581625460276, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000003422583831986396,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.9238795075428708, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.8972101705544034, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000008767180286164308,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1.1479129152544147, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 1.2159309324601866, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000022105662402722312,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1.38141203920465, dtype=xp.float64, device=device),
                        xp.full(
                            (), 1.6052323371835797, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000009553376229783514,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1.5442461599720072, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 1.9165163460470909, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005098038887280626,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 2.1479129152544147, dtype=xp.float64, device=device
                        ),
                        xp.full((), 3.431861864920373, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000044211324805444623,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 3.1479129152544147, dtype=xp.float64, device=device
                        ),
                        xp.full((), 7.863723729840746, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000008842264961088925,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 63.99181975023878, dtype=xp.float64, device=device),
                        xp.full(
                            (), 18342444849310329000, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000003114343049443412,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 86.10486930786558, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            83204810226019060000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            -0.0000010229032938995225,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 91.80058931319718, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            4312518815424032000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (), 0.00004080046394684792, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
            ],
            axis=0,
        )
        a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        c: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        if True:  # scope
            a = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 0, dtype=xp.int32, device=device), a, ...
            )
            b = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 93, dtype=xp.int32, device=device), b, ...
            )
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
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda a, b: utils._cast_bool(
                                xp,
                                ((a) + (xp.full((), 1, dtype=xp.int32, device=device)))
                                == (b),
                            ),
                            cond_0_0,
                            ...,
                            a=a,
                            b=b,
                        )
                        if xp.any(cond_0_0):
                            if True:  # scope
                                r_break = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_break,
                                    ...,
                                )
                                if xp.all(r_break):
                                    break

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
                            lambda cond, r_break: (cond) & (~(r_break)),
                            cond,
                            ...,
                            cond=cond,
                            r_break=r_break,
                        )

                    if True:  # scope
                        c = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda a, b: (
                                ((a) + (b))
                                // (xp.full((), 2, dtype=xp.int32, device=device))
                            ),
                            c,
                            ...,
                            a=a,
                            b=b,
                        )
                        if True:  # scope
                            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda exceptions, c, x: utils._cast_bool(
                                    xp,
                                    (
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp, exceptions, xp.astype(c, xp.uint64)
                                            ),
                                            0,
                                        )
                                    )
                                    <= (x),
                                ),
                                cond_0_0_1,
                                ...,
                                exceptions=exceptions,
                                c=c,
                                x=x,
                            )
                            if True:  # scope
                                cond_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond,
                                    lambda cond_0_0_1: cond_0_0_1,
                                    cond_0_1,
                                    ...,
                                    cond_0_0_1=cond_0_0_1,
                                )
                                if xp.any(cond_0_1):
                                    a = utils._apply_where_with_out(
                                        xp, cond_0_1, lambda c: c, a, ..., c=c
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
                                cond_0_1_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond,
                                    lambda cond_0_0_1: ~(cond_0_0_1),
                                    cond_0_1_0,
                                    ...,
                                    cond_0_0_1=cond_0_0_1,
                                )
                                if xp.any(cond_0_1_0):
                                    b = utils._apply_where_with_out(
                                        xp, cond_0_1_0, lambda c: c, b, ..., c=c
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
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x, exceptions, a: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        utils._index_flat(
                            xp,
                            utils._index_flat(xp, exceptions, xp.astype(a, xp.uint64)),
                            0,
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                x=x,
                exceptions=exceptions,
                a=a,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda exceptions, a: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(a, xp.uint64)
                                    ),
                                    1,
                                )
                            )
                            + (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(a, xp.uint64)
                                    ),
                                    2,
                                )
                            )
                        ),
                        out,
                        ...,
                        exceptions=exceptions,
                        a=a,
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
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

        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h = [h]
            lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_h, lo_l, x: exp_2(xp, device, hi_h, lo_l, x),
                0,
                ...,
                hi_h=hi_h,
                lo_l=lo_l,
                x=x,
            )
            h = utils._apply_where_with_out(
                xp, cond, lambda hi_h: hi_h[0], h, ..., hi_h=hi_h
            )
            l = utils._apply_where_with_out(
                xp, cond, lambda lo_l: lo_l[0], l, ..., lo_l=lo_l
            )

        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: utils._cast_bool(
                    xp, (x) >= (xp.full((), 0, dtype=xp.float64, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                x=x,
            )
            if True:  # scope
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3: cond_0_0_1_2_3,
                    cond_0_1_0_1,
                    ...,
                    cond_0_0_1_2_3=cond_0_0_1_2_3,
                )
                if xp.any(cond_0_1_0_1):
                    if True:  # scope
                        hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        hi_h_0 = [h]
                        lo_u: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        lo_u = [u]
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda hi_h_0, lo_u, h: fast_two_sum(
                                xp,
                                device,
                                hi_h_0,
                                lo_u,
                                h,
                                xp.full((), -1, dtype=xp.float64, device=device),
                            ),
                            0,
                            ...,
                            hi_h_0=hi_h_0,
                            lo_u=lo_u,
                            h=h,
                        )
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda hi_h_0: hi_h_0[0],
                            h,
                            ...,
                            hi_h_0=hi_h_0,
                        )
                        u = utils._apply_where_with_out(
                            xp, cond_0_1_0_1, lambda lo_u: lo_u[0], u, ..., lo_u=lo_u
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
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3: ~(cond_0_0_1_2_3),
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1_2_3=cond_0_0_1_2_3,
                )
                if xp.any(cond_0_1_0_1_2):
                    if True:  # scope
                        hi_h_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        hi_h_0_0 = [h]
                        lo_u_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        lo_u_0 = [u]
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda hi_h_0_0, lo_u_0, h: fast_two_sum(
                                xp,
                                device,
                                hi_h_0_0,
                                lo_u_0,
                                xp.full((), -1, dtype=xp.float64, device=device),
                                h,
                            ),
                            0,
                            ...,
                            hi_h_0_0=hi_h_0_0,
                            lo_u_0=lo_u_0,
                            h=h,
                        )
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda hi_h_0_0: hi_h_0_0[0],
                            h,
                            ...,
                            hi_h_0_0=hi_h_0_0,
                        )
                        u = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda lo_u_0: lo_u_0[0],
                            u,
                            ...,
                            lo_u_0=lo_u_0,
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

        l = utils._apply_where_with_out(
            xp, cond, lambda l, u: (l) + (u), l, ..., l=l, u=u
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda h, l: (h) + (l), out, ..., h=h, l=l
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


def exp2m1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded exp2m1 function for binary64 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp2m1_impl(xp, device, x)
    return out


def exp2m1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    ux: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ux = utils._view_float64_as_uint64(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ax = (ux) & (xp.full((), 9223372036854775807, dtype=xp.uint64, device=device))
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
                lambda ux: utils._cast_bool(
                    xp,
                    (ux)
                    >= (
                        xp.full(
                            (), 13856168678535462912, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0,
                ...,
                ux=ux,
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
                            lambda ux: utils._cast_bool(
                                xp,
                                (
                                    (ux)
                                    >> (xp.full((), 52, dtype=xp.uint64, device=device))
                                )
                                == (xp.full((), 4095, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2,
                            ...,
                            ux=ux,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ux, x: xp.where(
                                        utils._cast_bool(
                                            xp,
                                            (ux)
                                            > (
                                                xp.full(
                                                    (),
                                                    18442240474082181120,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        (x) + (x),
                                        xp.full(
                                            (), -1, dtype=xp.float64, device=device
                                        ),
                                    ),
                                    out,
                                    ...,
                                    ux=ux,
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
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda: xp.full((), -1, dtype=xp.float64, device=device),
                            out,
                            ...,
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
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                >= (
                                    xp.full(
                                        (),
                                        4652218415073722368,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_0,
                            ...,
                            ax=ax,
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
                                    cond_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda ux: utils._cast_bool(
                                            xp,
                                            (
                                                (ux)
                                                >> (
                                                    xp.full(
                                                        (),
                                                        52,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            == (
                                                xp.full(
                                                    (),
                                                    2047,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3,
                                        ...,
                                        ux=ux,
                                    )
                                    if xp.any(cond_0_1_2_3):
                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda x: (x) + (x),
                                                out,
                                                ...,
                                                x=x,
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
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda x: (
                                            (
                                                xp.full(
                                                    (),
                                                    179769313486231570000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (x)
                                                * (
                                                    xp.full(
                                                        (),
                                                        19490628022799996000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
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
                                    cond_0_1_2_3_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            <= (
                                                xp.full(
                                                    (),
                                                    4377589537808310861,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0,
                                        ...,
                                        ax=ax,
                                    )
                                    if xp.any(cond_0_1_2_3_0):
                                        h: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        l: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        if True:  # scope
                                            cond_0_1_0_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_0_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda ax: utils._cast_bool(
                                                    xp,
                                                    (ax)
                                                    <= (
                                                        xp.full(
                                                            (),
                                                            4138808057553485824,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_0_0,
                                                ...,
                                                ax=ax,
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
                                                        cond_0_1_2_3_0,
                                                        lambda cond_0_1_0_0: (
                                                            cond_0_1_0_0
                                                        ),
                                                        cond_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_0_0=cond_0_1_0_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4):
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
                                                            lambda x: utils._cast_bool(
                                                                xp,
                                                                (x)
                                                                == (
                                                                    xp.full(
                                                                        (),
                                                                        0,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            cond_0_1_2_3_4_5,
                                                            ...,
                                                            x=x,
                                                        )
                                                        if xp.any(cond_0_1_2_3_4_5):
                                                            if True:  # scope
                                                                out = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5,
                                                                    lambda x: x,
                                                                    out,
                                                                    ...,
                                                                    x=x,
                                                                )
                                                                if True:  # scope
                                                                    r_return = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5,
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

                                                                    cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            False,
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        ),
                                                                        cond_0_1_2_3_4_5,
                                                                        ...,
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

                                                    x = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda x: (
                                                            (x)
                                                            * (
                                                                xp.full(
                                                                    (),
                                                                    81129638414606680000000000000000,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        x,
                                                        ...,
                                                        x=x,
                                                    )
                                                    if True:  # scope
                                                        hi_h: list[
                                                            utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.float64,
                                                            ]
                                                        ]
                                                        hi_h = [h]
                                                        lo_l: list[
                                                            utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.float64,
                                                            ]
                                                        ]
                                                        lo_l = [l]
                                                        utils._apply_where_else_fill_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda hi_h, lo_l, x: a_mul(
                                                                xp,
                                                                device,
                                                                hi_h,
                                                                lo_l,
                                                                xp.full(
                                                                    (),
                                                                    0.6931471805599453,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                x,
                                                            ),
                                                            0,
                                                            ...,
                                                            hi_h=hi_h,
                                                            lo_l=lo_l,
                                                            x=x,
                                                        )
                                                        h = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda hi_h: hi_h[0],
                                                            h,
                                                            ...,
                                                            hi_h=hi_h,
                                                        )
                                                        l = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda lo_l: lo_l[0],
                                                            l,
                                                            ...,
                                                            lo_l=lo_l,
                                                        )

                                                    l = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda x, l: (
                                                            utils.mul_add_float64(
                                                                xp,
                                                                xp.full(
                                                                    (),
                                                                    0.000000000000000023190468138462996,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                x,
                                                                l,
                                                            )
                                                        ),
                                                        l,
                                                        ...,
                                                        x=x,
                                                        l=l,
                                                    )
                                                    h2: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    h2 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda h, l: (h) + (l),
                                                        h2,
                                                        ...,
                                                        h=h,
                                                        l=l,
                                                    )
                                                    h2 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda h2: (
                                                            (h2)
                                                            * (
                                                                xp.full(
                                                                    (),
                                                                    0.00000000000000000000000000000001232595164407831,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        h2,
                                                        ...,
                                                        h2=h2,
                                                    )
                                                    h = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda h2, h: (
                                                            utils.mul_add_float64(
                                                                xp,
                                                                -(h2),
                                                                xp.full(
                                                                    (),
                                                                    81129638414606680000000000000000,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                h,
                                                            )
                                                        ),
                                                        h,
                                                        ...,
                                                        h2=h2,
                                                        h=h,
                                                    )
                                                    h = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda h, l: (h) + (l),
                                                        h,
                                                        ...,
                                                        h=h,
                                                        l=l,
                                                    )
                                                    res: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    res = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda h, h2: (
                                                            utils.mul_add_float64(
                                                                xp,
                                                                h,
                                                                xp.full(
                                                                    (),
                                                                    0.00000000000000000000000000000001232595164407831,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                h2,
                                                            )
                                                        ),
                                                        res,
                                                        ...,
                                                        h=h,
                                                        h2=h2,
                                                    )
                                                    if True:  # scope
                                                        cond_0_1_2_3_4_5_0: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda ax, res: (
                                                                (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (ax)
                                                                        <= (
                                                                            xp.full(
                                                                                (),
                                                                                6497320848556797,
                                                                                dtype=xp.uint64,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                )
                                                                | (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (xp.abs(res))
                                                                        < (
                                                                            xp.full(
                                                                                (),
                                                                                0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022250738585072014,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                )
                                                            ),
                                                            cond_0_1_2_3_4_5_0,
                                                            ...,
                                                            ax=ax,
                                                            res=res,
                                                        )
                                                        if xp.any(cond_0_1_2_3_4_5_0):
                                                            dummy: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.float64,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                            dummy = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_5_0,
                                                                lambda res: (
                                                                    (res) * (res)
                                                                ),
                                                                dummy,
                                                                ...,
                                                                res=res,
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

                                                    if True:  # scope
                                                        out = (
                                                            utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4,
                                                                lambda res: res,
                                                                out,
                                                                ...,
                                                                res=res,
                                                            )
                                                        )
                                                        if True:  # scope
                                                            r_return = utils._apply_where_with_out(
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
                                                            if xp.all(r_return):
                                                                return out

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

                                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda cond_0_1_2_3_0, r_return: (
                                                        (cond_0_1_2_3_0) & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0,
                                                    ...,
                                                    cond_0_1_2_3_0=cond_0_1_2_3_0,
                                                    r_return=r_return,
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
                                                        cond_0_1_2_3_0,
                                                        lambda cond_0_1_0_0: (
                                                            ~(cond_0_1_0_0)
                                                        ),
                                                        cond_0_1_2_3_4_0,
                                                        ...,
                                                        cond_0_1_0_0=cond_0_1_0_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0):
                                                    exceptions: utils.ShapedArray[
                                                        tuple[
                                                            typing.Literal[56],
                                                            typing.Literal[3],
                                                        ],
                                                        Device,
                                                        utils.float64,
                                                    ]
                                                    exceptions = xp.stack(
                                                        [
                                                            xp.stack(
                                                                [
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000002262767013158205,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000015684305754346584,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000041785069391435774,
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
                                                                        -0.0000000000000000026855803487720835,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000018615024469185643,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000019807932847017678,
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
                                                                        -0.0000000000000000018354753228597977,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000012722545450276241,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000001518080430225718,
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
                                                                        -0.0000000000000000015002771839238629,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000103991290009524,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000001717242092349922,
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
                                                                        -0.0000000000000000004413164030043231,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000030589722047730316,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000001802353761422662,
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
                                                                        -0.00000000000000000023060394972896027,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000015984247758061618,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000012941724738834814,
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
                                                                        -0.00000000000000000005269977853139467,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000036528702905169746,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000030092655381050557,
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
                                                                        -0.000000000000000000050053881509886925,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000346947068446597,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000323355254956086,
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
                                                                        -0.00000000000000000004324387025820057,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000299743667459718,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000007378248317147908,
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
                                                                        -0.0000000000000000000011986887214201721,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000830867707621398,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000005584849032202481,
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
                                                                        -0.0000000000000000000008600306688299149,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000059612783329453955,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000005103127752488689,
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
                                                                        -0.0000000000000000000001017986952877573,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000007056147862338997,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000006468488338511652,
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
                                                                        -0.00000000000000000000008923428779427285,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000006185249499387497,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000009457913368411745,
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
                                                                        -0.00000000000000000000005594956899589215,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000038781286003046776,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000004524483703842581,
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
                                                                        -0.000000000000000000000017749818510074446,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000012303236655708832,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000007265967512085205,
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
                                                                        -0.000000000000000000000001559715723592268,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000010811125562829957,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000918354961579912,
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
                                                                        -0.000000000000000000000000414009818242425,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000002869697382388723,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000040024174153269516,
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
                                                                        -0.00000000000000000000000005780333498260417,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000004006621867015414,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000028698592549372254,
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
                                                                        -0.0000000000000000000000000569444879439728,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000039470911266794545,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000005875051171002315,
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
                                                                        -0.000000000000000000000000020756824067283217,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000014387534079616178,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000004644553903915923,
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
                                                                        -0.000000000000000000000000010930736886723495,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000007576609454474985,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000004278609918927945,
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
                                                                        -0.000000000000000000000000008019753788883795,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000055588697275497414,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000005554488194671163,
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
                                                                        -0.0000000000000000000000000011649061977687595,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000008074514466002217,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000001564217772767659,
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
                                                                        -0.0000000000000000000000000006247218232472215,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000004330241704180801,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000000000004143962336162295,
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
                                                                        -0.00000000000000000000000000054114946202706385,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000003750962238655905,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000016837415951476209,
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
                                                                        -0.0000000000000000000000000005218034404760911,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000003616865835724818,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000000000004011811853979363,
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
                                                                        -0.0000000000000000000000000000913383534910497,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000006331092219930874,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000010157799844682674,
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
                                                                        -0.00000000000000000000000000005287329241767113,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000036648973566230273,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000002977759236690236,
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
                                                                        -0.000000000000000000000000000038175943447633545,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000002646154756594311,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000000021238032858714834,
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
                                                                        -0.000000000000000000000000000011944887028402765,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000827956476584444,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000002385958409742666,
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
                                                                        -0.000000000000000000000000000007201291326819999,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000499155477957607,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000000013041193351259068,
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
                                                                        -0.0000000000000000000000000000055781610553483565,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000038664866082240024,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000000946202546689493,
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
                                                                        -0.000000000000000000000000000003517799437800763,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000024383527620869597,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000000004070639680114791,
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
                                                                        0.00000000000000000000000000000007595222272244775,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000005264606903732568,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000005815936009160618,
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
                                                                        0.0000000000000000000000000000010409180305795279,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000007215093980902107,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000000000000000691638918065852,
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
                                                                        0.000000000000000000000000000013037145705505905,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000009036660788320616,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000007006492321624087,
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
                                                                        0.0000000000000000000000000007964696114550766,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000055207066558176145,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000000000001325369162348312,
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
                                                                        0.000000000000000000000000001247474104799572,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000008646831585633652,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000008968310171678828,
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
                                                                        0.0000000000000000000000000041052008435101166,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000028455083903113464,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000017936620343357657,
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
                                                                        0.000000000000000000000000027476239573459837,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000001904507799273328,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000000006304227832951461,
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
                                                                        0.00000000000000000000000016556670651656494,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000011476209581655292,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000003137500384243271,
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
                                                                        0.0000000000000000000000021910021879469015,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000015186869891760661,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000000013280903945053413,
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
                                                                        0.0000000000000000000000045625693571160565,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000031625320859941966,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000001836709923159824,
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
                                                                        0.000000000000000000000006090917798936215,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000004221902499355025,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000003673419846319648,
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
                                                                        0.000000000000000000258687456030994,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000017930848079410832,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000012037062152420223,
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
                                                                        0.000000000000000000316825821377888,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000021960692481667193,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000024074124304840445,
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
                                                                        0.0000000000000000011900133436050536,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000008248543939485563,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000003412564550372343,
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
                                                                        0.0000000000000000013908811405004106,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000009640853410318608,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000009629649721936178,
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
                                                                        0.000000000000000002517454441530675,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000001744966448335099,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000014408231896947874,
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
                                                                        0.000000000000000021568281609151345,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000014949993586906175,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000005183869721948792,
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
                                                                        0.00000000000000003200724667528236,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000002218573279045865,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000015407439555097885,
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
                                                                        0.00000000000000003914598812628011,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000027133931299964158,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000015407439555097885,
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
                                                                        0.000000000000000052802421014864327,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000036599849253192415,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000004067098334452397,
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
                                                                        0.0000000000000001421326764989463,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000009851886398068343,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000016756415370850406,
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
                                                                        0.0000000000000004077773574780353,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000002826497256320851,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000024685886693084047,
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
                                                                        0.0000000000000004492082870260096,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000003113674576362413,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000008490719269883319,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                ],
                                                                axis=0,
                                                            ),
                                                        ],
                                                        axis=0,
                                                    )
                                                    a: utils.ShapedArray[
                                                        Shape, Device, utils.int32
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                    b: utils.ShapedArray[
                                                        Shape, Device, utils.int32
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                    c: utils.ShapedArray[
                                                        Shape, Device, utils.int32
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                    if True:  # scope
                                                        a = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda: xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            ),
                                                            a,
                                                            ...,
                                                        )
                                                        b = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda: xp.full(
                                                                (),
                                                                56,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            ),
                                                            b,
                                                            ...,
                                                        )
                                                        if True:  # scope
                                                            r_break: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.ones(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            r_break = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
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
                                                                    cond_0_1_2_3_4_5_0_1: utils.ShapedArray[
                                                                        Shape,
                                                                        Device,
                                                                        utils.bool,
                                                                    ] = xp.zeros(
                                                                        (),
                                                                        dtype=xp.bool,
                                                                        device=device,
                                                                    )
                                                                    cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_0,
                                                                        lambda a, b: (
                                                                            utils._cast_bool(
                                                                                xp,
                                                                                (
                                                                                    (a)
                                                                                    + (
                                                                                        xp.full(
                                                                                            (),
                                                                                            1,
                                                                                            dtype=xp.int32,
                                                                                            device=device,
                                                                                        )
                                                                                    )
                                                                                )
                                                                                == (b),
                                                                            )
                                                                        ),
                                                                        cond_0_1_2_3_4_5_0_1,
                                                                        ...,
                                                                        a=a,
                                                                        b=b,
                                                                    )
                                                                    if xp.any(
                                                                        cond_0_1_2_3_4_5_0_1
                                                                    ):
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_break = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_0_1,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        True,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                r_break,
                                                                                ...,
                                                                            )
                                                                            if xp.all(
                                                                                r_break
                                                                            ):
                                                                                break

                                                                            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_0_1,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_0_1,
                                                                                ...,
                                                                            )

                                                                    cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_0,
                                                                        lambda cond_0_1_2_3_4_0, r_break: (
                                                                            (
                                                                                cond_0_1_2_3_4_0
                                                                            )
                                                                            & (
                                                                                ~(
                                                                                    r_break
                                                                                )
                                                                            )
                                                                        ),
                                                                        cond_0_1_2_3_4_0,
                                                                        ...,
                                                                        cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                        r_break=r_break,
                                                                    )

                                                                if True:  # scope
                                                                    c = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_0,
                                                                        lambda a, b: (
                                                                            ((a) + (b))
                                                                            // (
                                                                                xp.full(
                                                                                    (),
                                                                                    2,
                                                                                    dtype=xp.int32,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        ),
                                                                        c,
                                                                        ...,
                                                                        a=a,
                                                                        b=b,
                                                                    )
                                                                    if True:  # scope
                                                                        cond_0_1_2_0_0: utils.ShapedArray[
                                                                            Shape,
                                                                            Device,
                                                                            utils.bool,
                                                                        ] = xp.zeros(
                                                                            (),
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        )
                                                                        cond_0_1_2_0_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_0,
                                                                            lambda exceptions, c, x: (
                                                                                utils._cast_bool(
                                                                                    xp,
                                                                                    (
                                                                                        utils._index_flat(
                                                                                            xp,
                                                                                            utils._index_flat(
                                                                                                xp,
                                                                                                exceptions,
                                                                                                xp.astype(
                                                                                                    c,
                                                                                                    xp.uint64,
                                                                                                ),
                                                                                            ),
                                                                                            0,
                                                                                        )
                                                                                    )
                                                                                    <= (
                                                                                        x
                                                                                    ),
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_0_0,
                                                                            ...,
                                                                            exceptions=exceptions,
                                                                            c=c,
                                                                            x=x,
                                                                        )
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.bool,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.bool,
                                                                                device=device,
                                                                            )
                                                                            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_0,
                                                                                lambda cond_0_1_2_0_0: (
                                                                                    cond_0_1_2_0_0
                                                                                ),
                                                                                cond_0_1_2_3_4_5_0_1_2,
                                                                                ...,
                                                                                cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                                            )
                                                                            if xp.any(
                                                                                cond_0_1_2_3_4_5_0_1_2
                                                                            ):
                                                                                a = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_0_1_2,
                                                                                    lambda c: (
                                                                                        c
                                                                                    ),
                                                                                    a,
                                                                                    ...,
                                                                                    c=c,
                                                                                )

                                                                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_0,
                                                                                lambda cond_0_1_2_3_4_0, r_break: (
                                                                                    (
                                                                                        cond_0_1_2_3_4_0
                                                                                    )
                                                                                    & (
                                                                                        ~(
                                                                                            r_break
                                                                                        )
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_0,
                                                                                ...,
                                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                                r_break=r_break,
                                                                            )

                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            cond_0_1_2_3_4_5_0_1_2_3: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.bool,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.bool,
                                                                                device=device,
                                                                            )
                                                                            cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_0,
                                                                                lambda cond_0_1_2_0_0: (
                                                                                    ~(
                                                                                        cond_0_1_2_0_0
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_0_1_2_3,
                                                                                ...,
                                                                                cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                                            )
                                                                            if xp.any(
                                                                                cond_0_1_2_3_4_5_0_1_2_3
                                                                            ):
                                                                                b = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_0_1_2_3,
                                                                                    lambda c: (
                                                                                        c
                                                                                    ),
                                                                                    b,
                                                                                    ...,
                                                                                    c=c,
                                                                                )

                                                                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_0,
                                                                                lambda cond_0_1_2_3_4_0, r_break: (
                                                                                    (
                                                                                        cond_0_1_2_3_4_0
                                                                                    )
                                                                                    & (
                                                                                        ~(
                                                                                            r_break
                                                                                        )
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_0,
                                                                                ...,
                                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                                r_break=r_break,
                                                                            )

                                                                if xp.all(r_break):
                                                                    break

                                                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda cond_0_1_2_3_4_0, r_return: (
                                                                    (cond_0_1_2_3_4_0)
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0,
                                                                ...,
                                                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                                r_return=r_return,
                                                            )

                                                    if True:  # scope
                                                        cond_0_1_2_3_4_5_0_1_2_3_4: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda x, exceptions, a: (
                                                                utils._cast_bool(
                                                                    xp,
                                                                    (x)
                                                                    == (
                                                                        utils._index_flat(
                                                                            xp,
                                                                            utils._index_flat(
                                                                                xp,
                                                                                exceptions,
                                                                                xp.astype(
                                                                                    a,
                                                                                    xp.uint64,
                                                                                ),
                                                                            ),
                                                                            0,
                                                                        )
                                                                    ),
                                                                )
                                                            ),
                                                            cond_0_1_2_3_4_5_0_1_2_3_4,
                                                            ...,
                                                            x=x,
                                                            exceptions=exceptions,
                                                            a=a,
                                                        )
                                                        if xp.any(
                                                            cond_0_1_2_3_4_5_0_1_2_3_4
                                                        ):
                                                            if True:  # scope
                                                                out = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                    lambda exceptions, a: (
                                                                        (
                                                                            utils._index_flat(
                                                                                xp,
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    exceptions,
                                                                                    xp.astype(
                                                                                        a,
                                                                                        xp.uint64,
                                                                                    ),
                                                                                ),
                                                                                1,
                                                                            )
                                                                        )
                                                                        + (
                                                                            utils._index_flat(
                                                                                xp,
                                                                                utils._index_flat(
                                                                                    xp,
                                                                                    exceptions,
                                                                                    xp.astype(
                                                                                        a,
                                                                                        xp.uint64,
                                                                                    ),
                                                                                ),
                                                                                2,
                                                                            )
                                                                        )
                                                                    ),
                                                                    out,
                                                                    ...,
                                                                    exceptions=exceptions,
                                                                    a=a,
                                                                )
                                                                if True:  # scope
                                                                    r_return = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1_2_3_4,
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

                                                                    cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            False,
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        ),
                                                                        cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                        ...,
                                                                    )

                                                        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda cond_0_1_2_3_4_0, r_return: (
                                                                (cond_0_1_2_3_4_0)
                                                                & (~(r_return))
                                                            ),
                                                            cond_0_1_2_3_4_0,
                                                            ...,
                                                            cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                                                            r_return=r_return,
                                                        )

                                                    C2: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    C2 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0,
                                                        lambda: xp.full(
                                                            (),
                                                            0.24022650695910072,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        ),
                                                        C2,
                                                        ...,
                                                    )
                                                    if True:  # scope
                                                        hi_h_0: list[
                                                            utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.float64,
                                                            ]
                                                        ]
                                                        hi_h_0 = [h]
                                                        lo_l_0: list[
                                                            utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.float64,
                                                            ]
                                                        ]
                                                        lo_l_0 = [l]
                                                        utils._apply_where_else_fill_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda hi_h_0, lo_l_0, x: (
                                                                a_mul(
                                                                    xp,
                                                                    device,
                                                                    hi_h_0,
                                                                    lo_l_0,
                                                                    xp.full(
                                                                        (),
                                                                        0.6931471805599453,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    x,
                                                                )
                                                            ),
                                                            0,
                                                            ...,
                                                            hi_h_0=hi_h_0,
                                                            lo_l_0=lo_l_0,
                                                            x=x,
                                                        )
                                                        h = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda hi_h_0: hi_h_0[0],
                                                            h,
                                                            ...,
                                                            hi_h_0=hi_h_0,
                                                        )
                                                        l = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0,
                                                            lambda lo_l_0: lo_l_0[0],
                                                            l,
                                                            ...,
                                                            lo_l_0=lo_l_0,
                                                        )

                                                    l = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0,
                                                        lambda x, l: (
                                                            utils.mul_add_float64(
                                                                xp,
                                                                xp.full(
                                                                    (),
                                                                    0.000000000000000023190468138462996,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                x,
                                                                l,
                                                            )
                                                        ),
                                                        l,
                                                        ...,
                                                        x=x,
                                                        l=l,
                                                    )
                                                    l = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0,
                                                        lambda l, C2, x: (
                                                            (l) + (((C2) * (x)) * (x))
                                                        ),
                                                        l,
                                                        ...,
                                                        l=l,
                                                        C2=C2,
                                                        x=x,
                                                    )
                                                    if True:  # scope
                                                        out = (
                                                            utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda h, l: (h) + (l),
                                                                out,
                                                                ...,
                                                                h=h,
                                                                l=l,
                                                            )
                                                        )
                                                        if True:  # scope
                                                            r_return = utils._apply_where_with_out(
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
                                                            if xp.all(r_return):
                                                                return out

                                                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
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

                                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0,
                                                    lambda cond_0_1_2_3_0, r_return: (
                                                        (cond_0_1_2_3_0) & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0,
                                                    ...,
                                                    cond_0_1_2_3_0=cond_0_1_2_3_0,
                                                    r_return=r_return,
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
                lambda ux: utils._cast_bool(
                    xp,
                    ((ux) << (xp.full((), 17, dtype=xp.uint64, device=device)))
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0_1):
                i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda x: xp.astype(xp.floor(x), xp.int32),
                    i,
                    ...,
                    x=x,
                )
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x, i: (
                            (
                                (
                                    utils._cast_bool(
                                        xp, (x) == (xp.astype(i, xp.float64))
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (
                                            xp.full(
                                                (), -53, dtype=xp.int32, device=device
                                            )
                                        )
                                        <= (i),
                                    )
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (i)
                                    <= (xp.full((), 53, dtype=xp.int32, device=device)),
                                )
                            )
                        ),
                        cond_0_1_0_1,
                        ...,
                        x=x,
                        i=i,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda i: xp.where(
                                    utils._cast_bool(
                                        xp,
                                        (i)
                                        >= (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    xp.astype(
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                            << (xp.astype(i, xp.uint64))
                                        )
                                        - (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                        xp.float64,
                                    ),
                                    (xp.full((), -1, dtype=xp.float64, device=device))
                                    + (
                                        utils._ldexp_float64(
                                            xp,
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            i,
                                        )
                                    ),
                                ),
                                out,
                                ...,
                                i=i,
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

        err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                h_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
                h_h = [h_0]
                l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_l = [l_0]
                tmp = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda h_h, l_l, x, ax: exp2m1_fast(
                        xp,
                        device,
                        h_h,
                        l_l,
                        x,
                        xp.astype(
                            utils._cast_bool(
                                xp,
                                (ax)
                                <= (
                                    xp.full(
                                        (),
                                        4593671619917905920,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            xp.uint32,
                        ),
                    ),
                    tmp,
                    ...,
                    h_h=h_h,
                    l_l=l_l,
                    x=x,
                    ax=ax,
                )
                h_0 = utils._apply_where_with_out(
                    xp, cond, lambda h_h: h_h[0], h_0, ..., h_h=h_h
                )
                l_0 = utils._apply_where_with_out(
                    xp, cond, lambda l_l: l_l[0], l_0, ..., l_l=l_l
                )

            err = utils._apply_where_with_out(
                xp, cond, lambda tmp: tmp, err, ..., tmp=tmp
            )

        left: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        left = utils._apply_where_with_out(
            xp,
            cond,
            lambda h_0, l_0, err: (h_0) + ((l_0) - (err)),
            left,
            ...,
            h_0=h_0,
            l_0=l_0,
            err=err,
        )
        right: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        right = utils._apply_where_with_out(
            xp,
            cond,
            lambda h_0, l_0, err: (h_0) + ((l_0) + (err)),
            right,
            ...,
            h_0=h_0,
            l_0=l_0,
            err=err,
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda left, right: utils._cast_bool(xp, (left) == (right)),
                cond_0_0_1_2,
                ...,
                left=left,
                right=right,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1_2, lambda left: left, out, ..., left=left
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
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

        if True:  # scope
            tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0 = utils._apply_where_with_out(
                xp, cond, lambda x: exp2m1_accurate(xp, device, x), tmp_0, ..., x=x
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp, cond, lambda tmp_0: tmp_0, out, ..., tmp_0=tmp_0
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
