# Correctly-rounded exp10m1 function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/exp10m1/exp10m1.c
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
        utils.ShapedArray[tuple[typing.Literal[14]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
            xp.full(
                (), -0.00000000000000021707546607094228, dtype=xp.float64, device=device
            ),
            xp.full((), 2.650949055239199, dtype=xp.float64, device=device),
            xp.full(
                (), -0.0000000000000002089170730716296, dtype=xp.float64, device=device
            ),
            xp.full((), 2.034678592293476, dtype=xp.float64, device=device),
            xp.full(
                (), 0.00000000000000016554546039940104, dtype=xp.float64, device=device
            ),
            xp.full((), 1.1712551489122647, dtype=xp.float64, device=device),
            xp.full((), 0.5393829291955852, dtype=xp.float64, device=device),
            xp.full((), 0.2069958487001662, dtype=xp.float64, device=device),
            xp.full((), 0.0680893650720275, dtype=xp.float64, device=device),
            xp.full((), 0.019597692689207545, dtype=xp.float64, device=device),
            xp.full((), 0.005013929368087779, dtype=xp.float64, device=device),
            xp.full((), 0.0011549970229609366, dtype=xp.float64, device=device),
            xp.full((), 0.00024166483528382377, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
Q: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[25]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
            xp.full(
                (), -0.00000000000000021707562233822494, dtype=xp.float64, device=device
            ),
            xp.full((), 2.650949055239199, dtype=xp.float64, device=device),
            xp.full(
                (), -0.0000000000000002093588783050336, dtype=xp.float64, device=device
            ),
            xp.full((), 2.034678592293476, dtype=xp.float64, device=device),
            xp.full(
                (), 0.0000000000000001674908643488406, dtype=xp.float64, device=device
            ),
            xp.full((), 1.171255148912267, dtype=xp.float64, device=device),
            xp.full(
                (), 0.00000000000000006633480942232184, dtype=xp.float64, device=device
            ),
            xp.full((), 0.5393829291955814, dtype=xp.float64, device=device),
            xp.full(
                (), 0.000000000000000014823412200626148, dtype=xp.float64, device=device
            ),
            xp.full((), 0.2069958486968681, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000004369036863336832,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.06808936507443707, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.000000000000000004174027869756555,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.019597694626478524, dtype=xp.float64, device=device),
            xp.full(
                (),
                -0.0000000000000000004457634514542615,
                dtype=xp.float64,
                device=device,
            ),
            xp.full((), 0.005013928833775441, dtype=xp.float64, device=device),
            xp.full((), 0.0011544997789984341, dtype=xp.float64, device=device),
            xp.full((), 0.0002416667255437872, dtype=xp.float64, device=device),
            xp.full((), 0.00004637151664288097, dtype=xp.float64, device=device),
            xp.full((), 0.000008213412666103406, dtype=xp.float64, device=device),
            xp.full((), 0.000001350862873109336, dtype=xp.float64, device=device),
            xp.full((), 0.0000002073455374341197, dtype=xp.float64, device=device),
            xp.full((), 0.00000002985187602354753, dtype=xp.float64, device=device),
            xp.full((), 0.000000005246316064884447, dtype=xp.float64, device=device),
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
    eh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    k = xp.round(
        (x) * (xp.full((), 13606.617476658635, dtype=xp.float64, device=device))
    )
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (k) == (xp.full((), 4194304, dtype=xp.float64, device=device))
        )
        if xp.any(cond):
            k = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), 4194303, dtype=xp.float64, device=device),
                k,
                ...,
            )

    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yh = utils.mul_add_float64(
        xp,
        -(k),
        xp.full((), 0.00007349365128515166, dtype=xp.float64, device=device),
        x,
    )
    if True:  # scope
        hi_yh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_yh = [yh]
        lo_yl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_yl = [yl]
        fast_two_sum(
            xp,
            device,
            hi_yh,
            lo_yl,
            yh,
            (-(k))
            * (
                xp.full(
                    (),
                    -0.000000000000000000000684503937318198,
                    dtype=xp.float64,
                    device=device,
                )
            ),
        )
        yh = hi_yh[0]
        yl = lo_yl[0]

    yl = utils.mul_add_float64(
        xp,
        -(k),
        xp.full(
            (),
            -0.00000000000000000000000000000012935335983574488,
            dtype=xp.float64,
            device=device,
        ),
        yl,
    )
    if True:  # scope
        hi_eh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_eh = [eh]
        lo_el: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_el = [el]
        s_mul(
            xp,
            device,
            hi_eh,
            lo_el,
            yh,
            xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
            xp.full(
                (), -0.00000000000000021707562233822494, dtype=xp.float64, device=device
            ),
        )
        eh = hi_eh[0]
        el = lo_el[0]

    yh = eh
    yl = utils.mul_add_float64(
        xp, yl, xp.full((), 2.302585092994046, dtype=xp.float64, device=device), el
    )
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
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._cast_bool(
            xp, (M) == (xp.full((), 2047, dtype=xp.int64, device=device))
        )
        if xp.any(cond_0):
            hi[0] = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda hi: (hi[0]) * (xp.full((), 2, dtype=xp.float64, device=device)),
                hi[0],
                ...,
                hi=hi,
            )
            lo[0] = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda lo: (lo[0]) * (xp.full((), 2, dtype=xp.float64, device=device)),
                lo[0],
                ...,
                lo=lo,
            )
            _d = utils._apply_where_with_out(
                xp,
                cond_0,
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


def exp10m1_fast_tiny[Shape: tuple[int, ...], Device: utils.Device](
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
    c9: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c9 = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 12),
        x,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 11),
    )
    c7: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c7 = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 10),
        x,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 9),
    )
    c5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c5 = utils.mul_add_float64(
        xp,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 8),
        x,
        utils._index_flat(xp, utils.Constant.eval(xp, device, P), 7),
    )
    c9 = utils.mul_add_float64(
        xp, utils._index_flat(xp, utils.Constant.eval(xp, device, P), 13), x2, c9
    )
    c5 = utils.mul_add_float64(xp, c7, x2, c5)
    c5 = utils.mul_add_float64(xp, c9, x4, c5)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    a_mul(xp, device, h, l, c5, x)
    if True:  # scope
        lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t = [t]
        fast_two_sum(
            xp,
            device,
            h,
            lo_t,
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 6),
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
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 4),
            h[0],
        )
        t = lo_t_0[0]

    l[0] = (l[0]) + (
        (t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, P), 5))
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
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 2),
            h[0],
        )
        t = lo_t_0_1[0]

    l[0] = (l[0]) + (
        (t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, P), 3))
    )
    s_mul(xp, device, h, l, x, h[0], l[0])
    if True:  # scope
        lo_t_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_0 = [t]
        fast_two_sum(
            xp,
            device,
            h,
            lo_t_0_0,
            utils._index_flat(xp, utils.Constant.eval(xp, device, P), 0),
            h[0],
        )
        t = lo_t_0_0[0]

    l[0] = (l[0]) + (
        (t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, P), 1))
    )
    s_mul(xp, device, h, l, x, h[0], l[0])
    if True:  # scope
        out = (
            xp.full(
                (),
                0.000000000000000000003520480687025686,
                dtype=xp.float64,
                device=device,
            )
        ) * (h[0])
        return out

    return out


def exp10m1_fast[Shape: tuple[int, ...], Device: utils.Device](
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
                        lambda h, l, x: exp10m1_fast_tiny(xp, device, h, l, x),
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
                xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    -0.00000000000000021707562233822494,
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
                            0.00000000000000000000031267427154504446,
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


def exp10m1_accurate_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    exceptions: utils.ShapedArray[
        tuple[typing.Literal[145], typing.Literal[3]], Device, utils.float64
    ]
    exceptions = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), -0.046605936666163944, dtype=xp.float64, device=device),
                    xp.full((), -0.10175654105426417, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000069388939039072276,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.024936403812347477, dtype=xp.float64, device=device),
                    xp.full((), -0.05580086943901499, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000029531998087586773,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.014281879434668382, dtype=xp.float64, device=device),
                    xp.full((), -0.03235040191375912, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000031735543882563945,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.010860335665592144, dtype=xp.float64, device=device),
                    xp.full((), -0.024696765904067105, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000017347234759768069,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.010675179397871978, dtype=xp.float64, device=device),
                    xp.full((), -0.024280868363275494, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000017022841577632732,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0030765961610263863, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.007059091195671761, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000043368086899420173,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0023401053226875606, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0053738008272769065, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000003145969159551139,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0018701585033350995, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.004296940710253363, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000015402042072747096,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0014813462840435126, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.00340511527193652, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000005137018575779635,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0009396988277611991, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.00216139732229344, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000008451300055222057,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0009103958370665062, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0020940682564915282, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000024480346245675927,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0008761480707535742, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0020153718922814754, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000009897756723509906,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0008504692393308297, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0019563616175818322, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000045937264779949676,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0003194320805477129, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.000735249118697111, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000004667282471901783,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00020174570892537495, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0004644287814973923, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000011106048322393391,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0001796579608849553, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00041359218973156445, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000271050543121376,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0001143117061632809, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00026317779321354445, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000014069290264001567,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000012157458222665074, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000027993190255543993, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000057157271490001665,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000010963910825982728, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000025245018967969437, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000016940658945086003,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000006518039069196915, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00001500822697172032, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000008348388494934624,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000034851683572336964, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000008024864506543417, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000008470329472543002,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000003186967668155905, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007338237319554581, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000004812622530934032,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000960102678270208, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000022107156710931487, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000004200978278849494,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000008016827597857094, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000018459410682415904, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000004688587121865412,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0000006148101477753907, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000014156516792532967, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000044706670582867685,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000310353674144654, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000007146154883036422, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000025583820055007465,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000015427508477294704, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000355231447323875, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000906879539748006,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000010931077609319775, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000002516973318600283, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000452486842323062,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000008568014045236814, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000019728579471041403, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000015854055652405096,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000008397180187661736, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000001933522005404094, dtype=xp.float64, device=device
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
                        (), -0.00000005440060210518468, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000001252620076120128, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000001323488980084844,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000004488272207896648, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000010334628145179563, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000661744490042422,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000002946966043951171, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000006785639852137051, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000007182353897223793,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000010197498192444888, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000023480607048087868, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000004104059765212358,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000000820432164679529, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000018891148543601444, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000001654361225106055,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000002804104954806215, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000006456690247283108, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000022142943255728123,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000002083618036438233, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000004797707818687199, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000011956784595855188,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000001793935538933514, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000004130689221209252, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000004135903062765138,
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
                        -0.0000000015114094641351693,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000034801488954720413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000001090859516230878,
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
                        -0.0000000006855065605550552,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000001578437186237958, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000010339757656912846,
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
                        -0.00000000044781032056432956,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000010311213680887044,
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
                        -0.0000000004021848003458429,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000009260647254763264,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000015579182459341072,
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
                        -0.00000000036260933459794626,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000008349388480771597,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000022196976465898652,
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
                        -0.00000000031385337160951534,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000007226740945928617,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000051698788284564207,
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
                        -0.00000000007200453668541016,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000016579657278602406,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000012924697071141053,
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
                        -0.00000000003824933762909812,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000008807235463777918,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000005262577876692827,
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
                        -0.000000000017470162596759448,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000040226535966671365,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000003241887794257078,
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
                        -0.000000000008978499082127086,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002067375814375285,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000350503241170365,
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
                        -0.0000000000065085634850484066,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000014986521257365537,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000001833816154029176,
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
                        -0.000000000005898762490853673,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000013582402578459852,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000008077935669463161,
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
                        -0.000000000004569377680161814,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000010521380930544958,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000025447709311923684,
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
                        -0.0000000000033421606335798238,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000007695609253242826,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000010045928768338862,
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
                        -0.0000000000021975678160659048,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000005060086894104031,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000009430758241528125,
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
                        -0.0000000000021120198577083197,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000048631054404547575,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000009012978181463068,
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
                        -0.0000000000015534552872445309,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000035769629870356425,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000020194839173657898,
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
                        -0.0000000000013766635939193838,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000031698850694213574,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000029587540388196564,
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
                        -0.0000000000011746282301964445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000002704681452656654,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000010591287395312915,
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
                        -0.0000000000008947416756909026,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000002060218844524263,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000010725427945064345,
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
                        -0.0000000000006687246518281381,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000015397954146159187,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000005454823587219177,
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
                        -0.00000000000033075360726693404,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000007615883255465593,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000005048709793414473,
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
                        -0.00000000000025549854908849633,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000588307150412606,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000001552581792767721,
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
                        -0.00000000000018961892896979217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000043661371919524493,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000011538868787934506,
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
                        -0.000000000000027660447798721118,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000006369053476687318,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000006310887241768094,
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
                        -0.00000000000002359398059456574,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000054327148001436386,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000009203718466869079,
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
                        -0.00000000000001915974845557672,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000004411695117932567,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000035937657423462865,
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
                        -0.000000000000014031144998836243,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000032307905311957767,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000005401439755734739,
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
                        -0.000000000000010924727381887433,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000025155114414557557,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000027405248726300867,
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
                        -0.000000000000009230157255226674,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000002125322250187555,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000015777218104420234,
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
                        -0.000000000000006631784493686474,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000015270248115111423,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000004605333482882084,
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
                        -0.0000000000000029354876350892804,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000006759210069224899,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000003944304526105058,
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
                        -0.0000000000000027297270182741814,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000006285428740221195,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000012588901641129791,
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
                        -0.000000000000001849944132889522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000042596537832632,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000013369158446739729,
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
                        -0.0000000000000009756383639946511,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000224649035308718,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000010619383832406536,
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
                        -0.0000000000000006630162344072662,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000001526651297759216,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000004804671050957231,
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
                        -0.0000000000000003008239601300039,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000006926727662107818,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000019575930556016523,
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
                        -0.00000000000000015588999956383353,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000003589499891425313,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000012347908568248454,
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
                        -0.00000000000000012339383998602466,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000028412481651911294,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000005670724442355873,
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
                        -0.00000000000000009461463741145608,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000021785825368265548,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000012325951644078308,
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
                        -0.00000000000000007197661085091504,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000016573227118955042,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000012325951644078305,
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
                        -0.00000000000000005815721664887898,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000013391194010573385,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000001301215772058103,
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
                        0.000000000000000111184111572522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000002560108778846759,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000002465190328815662,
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
                        0.0000000000000010516417695717492,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000002421494661785792,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000005406188408465018,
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
                        0.0000000000000021143266824502173,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000004868417100729438,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000011667971821581261,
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
                        0.000000000000004192433811885359,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000009653435598611477,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000006914238570018745,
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
                        0.000000000000015593684370899797,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000003590578517728875,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000003155443620884047,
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
                        0.000000000000017183524437334927,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000003956652721450708,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000003155443620884047,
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
                        0.000000000000026756680769151508,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000006160953427705061,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000006310887241768093,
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
                        0.00000000000002924828813139505,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000006734667224694718,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000006310887241768092,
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
                        0.00000000000003060586381469234,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000007047260577791894,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000004203720026926239,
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
                        0.000000000000044425906339484636,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000010229442968005223,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000011856018897807106,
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
                        0.000000000000050445817811523855,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000011615578809671509,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000215854103222445,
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
                        0.00000000000005466888024069043,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000012587974869289845,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000003929951152149365,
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
                        0.00000000000006055169003642362,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000001394254188334748,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000012621774483536187,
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
                        0.00000000000009075053240793197,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000020896082310379903,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000003808895173286805,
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
                        0.0000000000000924795500308886,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000021294203330794381,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000003458517824468992,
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
                        0.00000000000016920040080346769,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000038959832061875834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000015218978425291018,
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
                        0.0000000000001759741745688481,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000040519551111424363,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000009116709144954769,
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
                        0.00000000000026236700406702635,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000006041223524584255,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000011951824933312907,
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
                        0.00000000000034398054441759143,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000007920444738562359,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000049653474589167815,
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
                        0.0000000000008465621702483955,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000019492814335085425,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000020194839173657895,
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
                        0.000000000001663660406320714,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000038307196514058305,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000004169446827839077,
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
                        0.000000000013512049354586323,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000003111264342015428,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000032311742677852636,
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
                        0.000000000017200594172338043,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000039605831732650144,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000010184155091328135,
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
                        0.00000000004169239078140794,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000009600027750916031,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000013158636885972825,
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
                        0.00000000005245396049420972,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000012077970750975976,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000002250495875709201,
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
                        0.000000000057275368011013034,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000000131881408586603, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000013191056861425226,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000002578930032475433, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000005938205850415696, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000005169878828456422,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000002879202638205841, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000006629609076639483, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000005045097236203953,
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
                        0.00000000033155911704578384,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000007634430806473125, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000030212016291848485,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000015075188108070721, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000034711903471970563, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000020679515313825687,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000001525828956128044, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000035133510150109177, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000010659169387596852,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000016250887234835765, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000003741905076486933, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000003958454965319547,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000002125601563265592, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004894378485197662, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000004135903062765138,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000012625773598753446, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000029071918498595685, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000014603963642339768,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000015236817422360463, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000035084069276845106, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000054693494373803186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000019558110695229497, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000004503421514800308, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000033087224502121103,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000011162397064967377, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000025702372386933534, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000026469779601696883,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000019058025811081373, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000438827357629614, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000005719582576399121,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000003433522642527725, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007905981178367135, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000052939559203393765,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000003558676111018288, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000008194157921234101, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000005293955920339376,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000011064543607203936, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002547708562476982, dtype=xp.float64, device=device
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
                        (), 0.000002004114474757146, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004614654761715925, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000002111067715068136,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000035522637514078114, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000008179423011672727, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000014569572665850856,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000006258458794025084, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000014410737757923469, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000006738481027127807,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000010155477682268844, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000023384124927813074, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000012495206831875177,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000010250197721912116, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002360223100298794, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000024309989096798088,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000011964678555347335, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000027550069980216184, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000003271499813580522,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000013908515082479666, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003202605231766495, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000033324001455409275,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000014391432666645936, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003313804737800883, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000014032438030420488,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000030257902638489356, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00006967382266869682, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000162700067282253,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00003361735471532642, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000774098158185848, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000020371468755679468,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00009234825519025527, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00021266232519197775, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000013552527156068805,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0002100454336993349, dtype=xp.float64, device=device),
                    xp.full((), 0.0004837644607898546, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000027105054312137608,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00022306272721604387, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0005137528362957568, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000054210108624275216,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0003827408686657376, dtype=xp.float64, device=device),
                    xp.full((), 0.000881681871819568, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000032312231214617763,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0007525541784635281, dtype=xp.float64, device=device),
                    xp.full((), 0.0017343222331894358, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000019101454365316475,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.001545621273283327, dtype=xp.float64, device=device),
                    xp.full((), 0.0035652649946320432, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000002168404344971008,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0018447379839232, dtype=xp.float64, device=device),
                    xp.full((), 0.004256700303040137, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000007912682959556847,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0026220092392108944, dtype=xp.float64, device=device),
                    xp.full((), 0.006055661216403944, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004336808689942018,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003599170889165146, dtype=xp.float64, device=device),
                    xp.full((), 0.008321832774268706, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000024910037509109023,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005402778944793803, dtype=xp.float64, device=device),
                    xp.full((), 0.012518061399814494, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000013411451608773426,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005930453128252843, dtype=xp.float64, device=device),
                    xp.full((), 0.013749033410444615, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000008673617379884034,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.006643780469192701, dtype=xp.float64, device=device),
                    xp.full((), 0.015415481249957385, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000086736173798840345,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.026660350555483797, dtype=xp.float64, device=device),
                    xp.full((), 0.06331110738354319, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000069388939039072276,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.05953461944860893, dtype=xp.float64, device=device),
                    xp.full((), 0.14692394393340158, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000017285750482220414,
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
        b = xp.full((), 145, dtype=xp.int32, device=device)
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
        c15: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c15 = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda x: utils.mul_add_float64(
                xp,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 23),
                x,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 22),
            ),
            c15,
            ...,
            x=x,
        )
        c13: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c13 = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda x: utils.mul_add_float64(
                xp,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 21),
                x,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 20),
            ),
            c13,
            ...,
            x=x,
        )
        c15 = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda x2, c15: utils.mul_add_float64(
                xp,
                utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 24),
                x2,
                c15,
            ),
            c15,
            ...,
            x2=x2,
            c15=c15,
        )
        if True:  # scope
            hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h = [h]
            lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h, lo_l, x, c13, x2, c15, x4: fast_two_sum(
                    xp,
                    device,
                    hi_h,
                    lo_l,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 18),
                    (
                        (
                            (
                                utils._index_flat(
                                    xp, utils.Constant.eval(xp, device, Q), 19
                                )
                            )
                            * (x)
                        )
                        + ((c13) * (x2))
                    )
                    + ((c15) * (x4)),
                ),
                0,
                ...,
                hi_h=hi_h,
                lo_l=lo_l,
                x=x,
                c13=c13,
                x2=x2,
                c15=c15,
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 17),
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 16),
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
            xp, cond_0_1, lambda l, t: (l) + (t), l, ..., l=l, t=t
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 14),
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
                    + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 15))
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 12),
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 10),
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 8),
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
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 9)))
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 6),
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
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 7)))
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
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 4),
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
                + ((t) + (utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 5)))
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
            hi_h_0_1_2_3_4_5_6_7_8_9: list[
                utils.ShapedArray[Shape, Device, utils.float64]
            ]
            hi_h_0_1_2_3_4_5_6_7_8_9 = [h]
            lo_t_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_1_2_3_4 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7_8_9, lo_t_0_1_2_3_4, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9,
                    lo_t_0_1_2_3_4,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 2),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4_5_6_7_8_9=hi_h_0_1_2_3_4_5_6_7_8_9,
                lo_t_0_1_2_3_4=lo_t_0_1_2_3_4,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7_8_9: hi_h_0_1_2_3_4_5_6_7_8_9[0],
                h,
                ...,
                hi_h_0_1_2_3_4_5_6_7_8_9=hi_h_0_1_2_3_4_5_6_7_8_9,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_t_0_1_2_3_4: lo_t_0_1_2_3_4[0],
                t,
                ...,
                lo_t_0_1_2_3_4=lo_t_0_1_2_3_4,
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
            hi_h_0_0_1_2_3_4_5_6_7_8: list[
                utils.ShapedArray[Shape, Device, utils.float64]
            ]
            hi_h_0_0_1_2_3_4_5_6_7_8 = [h]
            lo_l_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_1_2_3_4_5 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6_7_8, lo_l_0_1_2_3_4_5, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3_4_5_6_7_8, lo_l_0_1_2_3_4_5, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3_4_5_6_7_8=hi_h_0_0_1_2_3_4_5_6_7_8,
                lo_l_0_1_2_3_4_5=lo_l_0_1_2_3_4_5,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6_7_8: hi_h_0_0_1_2_3_4_5_6_7_8[0],
                h,
                ...,
                hi_h_0_0_1_2_3_4_5_6_7_8=hi_h_0_0_1_2_3_4_5_6_7_8,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_1_2_3_4_5: lo_l_0_1_2_3_4_5[0],
                l,
                ...,
                lo_l_0_1_2_3_4_5=lo_l_0_1_2_3_4_5,
            )

        if True:  # scope
            hi_h_0_1_2_3_4_5_6_7_8_9_10: list[
                utils.ShapedArray[Shape, Device, utils.float64]
            ]
            hi_h_0_1_2_3_4_5_6_7_8_9_10 = [h]
            lo_t_0_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t_0_0_1_2_3 = [t]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7_8_9_10, lo_t_0_0_1_2_3, h: fast_two_sum(
                    xp,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10,
                    lo_t_0_0_1_2_3,
                    utils._index_flat(xp, utils.Constant.eval(xp, device, Q), 0),
                    h,
                ),
                0,
                ...,
                hi_h_0_1_2_3_4_5_6_7_8_9_10=hi_h_0_1_2_3_4_5_6_7_8_9_10,
                lo_t_0_0_1_2_3=lo_t_0_0_1_2_3,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_1_2_3_4_5_6_7_8_9_10: hi_h_0_1_2_3_4_5_6_7_8_9_10[0],
                h,
                ...,
                hi_h_0_1_2_3_4_5_6_7_8_9_10=hi_h_0_1_2_3_4_5_6_7_8_9_10,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_t_0_0_1_2_3: lo_t_0_0_1_2_3[0],
                t,
                ...,
                lo_t_0_0_1_2_3=lo_t_0_0_1_2_3,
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
            hi_h_0_0_1_2_3_4_5_6_7_8_9: list[
                utils.ShapedArray[Shape, Device, utils.float64]
            ]
            hi_h_0_0_1_2_3_4_5_6_7_8_9 = [h]
            lo_l_0_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_l_0_0_1_2_3_4 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6_7_8_9, lo_l_0_0_1_2_3_4, x, h, l: s_mul(
                    xp, device, hi_h_0_0_1_2_3_4_5_6_7_8_9, lo_l_0_0_1_2_3_4, x, h, l
                ),
                0,
                ...,
                hi_h_0_0_1_2_3_4_5_6_7_8_9=hi_h_0_0_1_2_3_4_5_6_7_8_9,
                lo_l_0_0_1_2_3_4=lo_l_0_0_1_2_3_4,
                x=x,
                h=h,
                l=l,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda hi_h_0_0_1_2_3_4_5_6_7_8_9: hi_h_0_0_1_2_3_4_5_6_7_8_9[0],
                h,
                ...,
                hi_h_0_0_1_2_3_4_5_6_7_8_9=hi_h_0_0_1_2_3_4_5_6_7_8_9,
            )
            l = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_l_0_0_1_2_3_4: lo_l_0_0_1_2_3_4[0],
                l,
                ...,
                lo_l_0_0_1_2_3_4=lo_l_0_0_1_2_3_4,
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


def exp10m1_accurate[Shape: tuple[int, ...], Device: utils.Device](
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
                        xp.full((), 4589168020290535424, dtype=xp.uint64, device=device)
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
                        lambda x: exp10m1_accurate_tiny(xp, device, x),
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
            tuple[typing.Literal[81], typing.Literal[3]], Device, utils.float64
        ]
        exceptions = xp.stack(
            [
                xp.stack(
                    [
                        xp.full(
                            (), -10.198223373337672, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.9999999999366457, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000005551115123125782,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -7.308678442861864, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.9999999508728515, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000005551115123125782,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.5392362822715497, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.7110892393291035, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000000006386472229799444,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.4376987510539897, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.6349929532417526, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000020937753969168172,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.33261695918795026, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.5350748489817068, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000355558615313158,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.24611464978912448, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.4326052014252973, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000011029608768227501,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.22039948306237964, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.3979944197530243, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000028125335772671595,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.1882409792285576, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.3517253777650251, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000008730859630346629,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.18564875989665647, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.3478443816416121, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000423561201663941,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.15344918309539277, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2976544794492409, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000007977566077567309,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.11781235516726395, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.23759164872874153, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000028904890293651966,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.11720854305544463, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.23653091325061976, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000003233846275576754,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.11203348053484125, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.22737897993029066, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000851064677384757,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.11152114864288024, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.22646699053097943, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005431459352422928,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.10395724288069548, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.21287672033271143, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000002904617696547826,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.09945511999965387, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.20467454976541014, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000011472058674127519,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.09803692951267862, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.2020731660049452, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000011139680144881891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.0920488201239397, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.19099504819408097, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000023508912753474506,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.0770529916470598, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.16257290509948155, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000003925923631809804,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.07385598011856892, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.15638553084686505, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000006990586906306632,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.07271131516472992, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.154159093117299, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000002283294275100854,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.07017830560098677, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.14921133655571386, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000007573132413539989,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.06778046402407699, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1689083581633845, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000486346872310464,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.06982040731802401, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.17441180301318168, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000044045830097958243,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.07558043473650357, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.19009172304992675, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000011665521256606049,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.0781067892399873, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.19703483558866433, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004528428187001591,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.08352242304937484, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.2120552667597312, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000013073039185498202,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.08485610605738732, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.21578311086173133, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000047110772655109254,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.08898127220697925, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.2273863022514095, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000004924743483108072,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.08956800744315549, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.22904563136052208, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005455631077620209,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.09080915277687673, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.23256307425507555, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000016724367078903856,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.09448314362392263, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.24303438871591204, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000003466419205130425,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.09564733752983344, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.24637100589045477, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000004804521403548177,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.10798398868175792, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.2822833073038508, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.11480709484331975, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.3025880656673615, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000020676866084387734,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.1378284754956274, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.37349940460592035, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004133052750729516,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.1647326128852041, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.46127721596936294, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000005261725078604153,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.23480125221491333, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.7171223942702198, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000006405120735028172,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.2684332529078538, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.8553816323220359, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000001572599438491908,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.3842592262306184, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 1.4224745672296175, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000043937970863966044,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 0.40087646018736, dtype=xp.float64, device=device),
                        xp.full(
                            (), 1.5169608488891477, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000004953138227870099,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4164353618779751, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 1.6087674188032957, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000006980631678283157,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.4414850852827455, dtype=xp.float64, device=device
                        ),
                        xp.full((), 1.76366300670465, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.00000000000000000000000000000004535805580978577,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.46076371772845026, dtype=xp.float64, device=device
                        ),
                        xp.full((), 1.889107606708965, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000000006386472229799444,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.5623012489460103, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 2.6500704675824736, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000020937753969168173,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.6604966849318432, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 3.5761124182273485, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000001561814710572663,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.9395095500761126, dtype=xp.float64, device=device
                        ),
                        xp.full((), 7.69980563608242, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000018252536628569079,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1, dtype=xp.float64, device=device),
                        xp.full((), 9, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1.083178781897253, dtype=xp.float64, device=device),
                        xp.full((), 11.11096591612303, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.00000000000000000000000000000013143890950198264,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1.1159604077800511, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 12.060518172016973, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000020137067724953803,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1.4607637177284503, dtype=xp.float64, device=device
                        ),
                        xp.full((), 27.89107606708965, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000000006386472229799444,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1.6397630472104643, dtype=xp.float64, device=device
                        ),
                        xp.full((), 42.62777324330933, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.00000000000000000000000000000069131192671439945,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1.797618453838866, dtype=xp.float64, device=device),
                        xp.full((), 61.75068251591416, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.0000000000000000000000000000002144476202137901,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1.865867168724591, dtype=xp.float64, device=device),
                        xp.full((), 72.4289247539318, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.0000000000000000000000000000019292794635314664,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 2, dtype=xp.float64, device=device),
                        xp.full((), 99, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 3, dtype=xp.float64, device=device),
                        xp.full((), 999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 3.863966482921384, dtype=xp.float64, device=device),
                        xp.full((), 7309.826593252415, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.000000000000000000000000000011602081555055959,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 4, dtype=xp.float64, device=device),
                        xp.full((), 9999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 4.708287458043986, dtype=xp.float64, device=device),
                        xp.full((), 51083.3013355332, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            -0.0000000000036379788070917125,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 5, dtype=xp.float64, device=device),
                        xp.full((), 99999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 5.502345267820843, dtype=xp.float64, device=device),
                        xp.full(
                            (), 317939.07168776484, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000011742058855885023,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 6, dtype=xp.float64, device=device),
                        xp.full((), 999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 7, dtype=xp.float64, device=device),
                        xp.full((), 9999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 8, dtype=xp.float64, device=device),
                        xp.full((), 99999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 9, dtype=xp.float64, device=device),
                        xp.full((), 999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 10, dtype=xp.float64, device=device),
                        xp.full((), 9999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 11, dtype=xp.float64, device=device),
                        xp.full((), 99999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 12, dtype=xp.float64, device=device),
                        xp.full((), 999999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 13, dtype=xp.float64, device=device),
                        xp.full((), 9999999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 14, dtype=xp.float64, device=device),
                        xp.full((), 99999999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 15, dtype=xp.float64, device=device),
                        xp.full((), 999999999999999, dtype=xp.float64, device=device),
                        xp.full((), 0, dtype=xp.float64, device=device),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 18.833700480884875, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 6818682690461511000, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000003497083537467931,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 28.76092590541167, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            57666807018178730000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (), 0.0005567486706843126, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 29.659649213623798, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            456719141471105700000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (), 0.001836498850214031, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 102.94369860480049, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            8784126972985115000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            207167499795675830000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 125.42365441037042, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            265249400109714580000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            11373989664950355000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 126.42365441037042, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            2652494001097145800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            113739896649503560000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 163.14943911689107, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            14107144565965284000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            379951445507874740000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 172.3777112815648, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            23862243964599272000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            1716199415032652200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 229.94426408279878, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            87955718933505690000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            938949037551171400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 230.94426408279878, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            879557189335057000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            -86182066610968540000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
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
            a = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 0, dtype=xp.int32, device=device), a, ...
            )
            b = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 81, dtype=xp.int32, device=device), b, ...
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


def exp10m1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded exp10m1 function for binary64 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp10m1_impl(xp, device, x)
    return out


def exp10m1_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                            (), 13848640804731916016, dtype=xp.uint64, device=device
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
                                > (
                                    xp.full(
                                        (),
                                        4644130490496809470,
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
                                                    4363988038922010624,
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
                                                            lambda x: utils._cast_bool(
                                                                xp,
                                                                (xp.abs(x))
                                                                == (
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000073215621538231,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            cond_0_1_2_3_4_5_0,
                                                            ...,
                                                            x=x,
                                                        )
                                                        if xp.any(cond_0_1_2_3_4_5_0):
                                                            if True:  # scope
                                                                out = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0,
                                                                    lambda x: (
                                                                        utils.mul_add_float64(
                                                                            xp,
                                                                            -(
                                                                                xp.copysign(
                                                                                    xp.full(
                                                                                        (),
                                                                                        0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002223301415195401,
                                                                                        dtype=xp.float64,
                                                                                        device=device,
                                                                                    ),
                                                                                    x,
                                                                                )
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000011113793747425387,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.copysign(
                                                                                xp.full(
                                                                                    (),
                                                                                    0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001685851987282245,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                ),
                                                                                x,
                                                                            ),
                                                                        )
                                                                    ),
                                                                    out,
                                                                    ...,
                                                                    x=x,
                                                                )
                                                                if True:  # scope
                                                                    r_return = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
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

                                                                    cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            False,
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        ),
                                                                        cond_0_1_2_3_4_5_0,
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

                                                    if True:  # scope
                                                        cond_0_1_2_3_4_5_0_1: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda x: utils._cast_bool(
                                                                xp,
                                                                (xp.abs(x))
                                                                == (
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000170836450255872,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            ),
                                                            cond_0_1_2_3_4_5_0_1,
                                                            ...,
                                                            x=x,
                                                        )
                                                        if xp.any(cond_0_1_2_3_4_5_0_1):
                                                            if True:  # scope
                                                                out = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1,
                                                                    lambda x: (
                                                                        utils.mul_add_float64(
                                                                            xp,
                                                                            xp.copysign(
                                                                                xp.full(
                                                                                    (),
                                                                                    0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002222216083774754,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                ),
                                                                                x,
                                                                            ),
                                                                            xp.full(
                                                                                (),
                                                                                0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000011113793747425387,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            ),
                                                                            xp.copysign(
                                                                                xp.full(
                                                                                    (),
                                                                                    0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003933654636991897,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                ),
                                                                                x,
                                                                            ),
                                                                        )
                                                                    ),
                                                                    out,
                                                                    ...,
                                                                    x=x,
                                                                )
                                                                if True:  # scope
                                                                    r_return = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1,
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

                                                                    cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            False,
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        ),
                                                                        cond_0_1_2_3_4_5_0_1,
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

                                                    sx: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    sx = utils._apply_where_with_out(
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
                                                        sx,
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
                                                            lambda hi_h, lo_l, sx: (
                                                                a_mul(
                                                                    xp,
                                                                    device,
                                                                    hi_h,
                                                                    lo_l,
                                                                    xp.full(
                                                                        (),
                                                                        2.302585092994046,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    sx,
                                                                )
                                                            ),
                                                            0,
                                                            ...,
                                                            hi_h=hi_h,
                                                            lo_l=lo_l,
                                                            sx=sx,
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
                                                        lambda sx, l: (
                                                            utils.mul_add_float64(
                                                                xp,
                                                                xp.full(
                                                                    (),
                                                                    -0.00000000000000021707562233822494,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                sx,
                                                                l,
                                                            )
                                                        ),
                                                        l,
                                                        ...,
                                                        sx=sx,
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
                                                    if True:  # scope
                                                        out = utils._apply_where_with_out(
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
                                                            out,
                                                            ...,
                                                            h=h,
                                                            h2=h2,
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
                                                            typing.Literal[74],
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
                                                                        -0.00000000000000002749489348601285,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000006330933187435228,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000007634382978440934,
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
                                                                        -0.000000000000000004883786564574005,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000011245334140952705,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000077037197775489426,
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
                                                                        -0.000000000000000003668511918987101,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000008447060858130678,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000077037197775489426,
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
                                                                        -0.000000000000000003241509357160206,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000007463851124597802,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000011425876157886775,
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
                                                                        -0.0000000000000000014660775207085065,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000033757682443570764,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000002563984234563279,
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
                                                                        -0.0000000000000000013136513527872175,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000003024794022319309,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000051519619972764127,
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
                                                                        -0.0000000000000000005998159254894914,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000013811272085725302,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000021049297391299074,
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
                                                                        -0.00000000000000000011008375229389392,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000002534772070127692,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000018230852281246,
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
                                                                        -0.00000000000000000007128426391201714,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000016413808344886409,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000001738163654148842,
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
                                                                        -0.000000000000000000009458763156549282,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000002177960704243168,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000015046327690525278,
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
                                                                        -0.00000000000000000000648288612816432,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000001492739695828905,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000015046327690525278,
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
                                                                        -0.000000000000000000004937360516251494,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000011368692723458075,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000007523163845262639,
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
                                                                        -0.000000000000000000001470069776058238,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000033849607520127938,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000011872678643810297,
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
                                                                        -0.0000000000000000000010850970069927764,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000024985281927540227,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000022182130871409653,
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
                                                                        -0.0000000000000000000005726604022617692,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000013185993055959234,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000016272004445608675,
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
                                                                        -0.0000000000000000000003303837161307113,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000007607366197305522,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000013792243004751428,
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
                                                                        -0.00000000000000000000017629864209868415,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000004059426252115226,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000023509887016445745,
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
                                                                        -0.00000000000000000000003052750060326786,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000007029216781545131,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000011879673935284141,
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
                                                                        -0.00000000000000000000002548498343607875,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000586813429551151,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000008375101982358027,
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
                                                                        -0.000000000000000000000011637888831643216,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000002679722933766356,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000014018835437048908,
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
                                                                        -0.0000000000000000000000006252307246474239,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000001439646946255023,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000918354961579912,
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
                                                                        -0.00000000000000000000000025510404580741313,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000005873987730386196,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000000010062615704301466,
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
                                                                        -0.00000000000000000000000014177490922610086,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000032644879254460384,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000020809763089167658,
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
                                                                        -0.00000000000000000000000001472126566898724,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000033896966879415036,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000000013068332083508398,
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
                                                                        -0.0000000000000000000000000010931872721904775,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000025171567167966177,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000000000000000002675896569480291,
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
                                                                        -0.0000000000000000000000000005420216272388604,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000012480509189605754,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000000000000014312935139080626,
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
                                                                        -0.0000000000000000000000000003112774127762528,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000007167427304443539,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000004484155085839414,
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
                                                                        -0.00000000000000000000000000030544974430291835,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000007033240278907427,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000004484155085839414,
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
                                                                        -0.0000000000000000000000000002613473434302854,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000006017744970761705,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        -0.000000000000000000000000000067650901109582,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000015577195642253785,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        -0.000000000000000000000000000040835761861884726,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000009402781652423055,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        -0.000000000000000000000000000003981416651192178,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000009167550630033384,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        -0.0000000000000000000000000000030377612627580707,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000006994703799701501,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000070064923216240846,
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
                                                                        -0.000000000000000000000000000001609569340749276,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000003706170370149536,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        0.00000000000000000000000000000004975151907240091,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000011455710616991928,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000000005479648829487155,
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
                                                                        0.0000000000000000000000000000000508330738348444,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000011704747804317838,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000010947644252537632,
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
                                                                        0.0000000000000000000000000000000519146285972879,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000001195378499164375,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000000000027409574385515515,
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
                                                                        0.000000000000000000000000000000603480575664303,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000013895653774360893,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        0.0000000000000000000000000000008435587511475907,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000001942365805457116,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000000017516230804060213,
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
                                                                        0.000000000000000000000000000001440469052899726,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000033168025681261606,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        0.000000000000000000000000000001643747384680766,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000003784868224613881,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        0.0000000000000000000000000000028546570101507816,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000006573090677184142,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000000012446030555722283,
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
                                                                        0.000000000000000000000000000010616128108444183,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000002444453832781865,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000000061614949797034685,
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
                                                                        0.00000000000000000000000000026139835679200557,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000006018919596824109,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000000000003733809166716685,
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
                                                                        0.0000000000000000000000000003835150090642412,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000883075942810798,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000003609348861159462,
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
                                                                        0.0000000000000000000000000004468321417686318,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000010288690287070536,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000000000016179839722438968,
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
                                                                        0.0000000000000000000000000006623394214134559,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000015250928782489247,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000000000000008968310171678828,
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
                                                                        0.0000000000000000000000000007754718607743205,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000017855899466553044,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000000000001493523666686674,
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
                                                                        0.0000000000000000000000000025811975327040583,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000059434269608773754,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000000000063474755834183645,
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
                                                                        0.0000000000000000000000000029966887166828962,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000006900130767377494,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000002675896569480291,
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
                                                                        0.000000000000000000000000028211748400630845,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000006495995131459119,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000000010106176811246494,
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
                                                                        0.00000000000000000000000009224746110032317,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000021240762879615222,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000229588740394978,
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
                                                                        0.00000000000000000000000018387401255109585,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000004233855602891533,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000000459177480789956,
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
                                                                        0.0000000000000000000000008664610080900342,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000019951002008887058,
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
                                                                        0.000000000000000000000004801416170275569,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000011055669298937085,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000000007346839692639296,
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
                                                                        0.0000000000000000000000472175208882681,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000001087223597254611,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000000016513542693698994,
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
                                                                        0.0000000000000000000002132105438573753,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000004909354199551456,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000003504532125628336,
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
                                                                        0.000000000000000000000856326938258118,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000001971765642762375,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000001697145704990513,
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
                                                                        0.0000000000000000000033139867763063113,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000007630736549502305,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000006201260612132184,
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
                                                                        0.000000000000000000009621624747371146,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000022154609713679402,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000017933250446683346,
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
                                                                        0.000000000000000000016643634019896708,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000038323383587462724,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000000008139461036925926,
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
                                                                        0.000000000000000000016814926688312207,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000038717799532295424,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000000734166873585985,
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
                                                                        0.000000000000000000017111965915519498,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000394017576288974,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000030092655381050557,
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
                                                                        0.000000000000000000024351419713799805,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000005607121602623676,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000006585473645239322,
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
                                                                        0.00000000000000000002932777379665636,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000006752969475488231,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000006018531076210112,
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
                                                                        0.00000000000000000003977136886442021,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000915769610751815,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000000000000000000000060185310762101114,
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
                                                                        0.000000000000000000040744698221096326,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000009381813474243741,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.0000000000000000000000000000000000000000000000000006894332074332565,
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
                                                                        0.00000000000000000036445095484664396,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000008391793357573284,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000004814824860968089,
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
                                                                        0.00000000000000000041037346659536477,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000009449198267427769,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.000000000000000000000000000000000000000000000000007612478360135484,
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
                                                                        0.0000000000000000010887138930867879,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000002506856380757151,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000019259299443872356,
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
                                                                        0.0000000000000000014664216094378341,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.0000000000000000033765605379358932,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000000000000000000019259299443872356,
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
                                                                        0.0000000000000000016508499439192276,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.00000000000000000380122247163847,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000002088859596418271,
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
                                                                        0.0000000000000000025164122188375045,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000005794253262923308,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        -0.00000000000000000000000000000000000000000000000002309707815718257,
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
                                                                        0.00000000000000002250916880404462,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000051829276543879755,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    ),
                                                                    xp.full(
                                                                        (),
                                                                        0.000000000000000000000000000000000000000000000000014287463222384002,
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
                                                                74,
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
                                                                        cond_0_1_2_3_4_5_0_1_2,
                                                                        ...,
                                                                        a=a,
                                                                        b=b,
                                                                    )
                                                                    if xp.any(
                                                                        cond_0_1_2_3_4_5_0_1_2
                                                                    ):
                                                                        if (
                                                                            True
                                                                        ):  # scope
                                                                            r_break = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_0_1_2,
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

                                                                            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_0_1_2,
                                                                                lambda: (
                                                                                    xp.full(
                                                                                        (),
                                                                                        False,
                                                                                        dtype=xp.bool,
                                                                                        device=device,
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_0_1_2,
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
                                                                                    cond_0_1_2_0_0
                                                                                ),
                                                                                cond_0_1_2_3_4_5_0_1_2_3,
                                                                                ...,
                                                                                cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                                            )
                                                                            if xp.any(
                                                                                cond_0_1_2_3_4_5_0_1_2_3
                                                                            ):
                                                                                a = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_0_1_2_3,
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
                                                                            cond_0_1_2_3_4_5_0_1_2_3_4: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.bool,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.bool,
                                                                                device=device,
                                                                            )
                                                                            cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_0,
                                                                                lambda cond_0_1_2_0_0: (
                                                                                    ~(
                                                                                        cond_0_1_2_0_0
                                                                                    )
                                                                                ),
                                                                                cond_0_1_2_3_4_5_0_1_2_3_4,
                                                                                ...,
                                                                                cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                                            )
                                                                            if xp.any(
                                                                                cond_0_1_2_3_4_5_0_1_2_3_4
                                                                            ):
                                                                                b = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_0_1_2_3_4,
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
                                                        cond_0_1_2_3_4_5_0_1_2_3_4_5: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_3_4_5_0_1_2_3_4_5 = utils._apply_where_with_out(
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
                                                            cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                                            ...,
                                                            x=x,
                                                            exceptions=exceptions,
                                                            a=a,
                                                        )
                                                        if xp.any(
                                                            cond_0_1_2_3_4_5_0_1_2_3_4_5
                                                        ):
                                                            if True:  # scope
                                                                out = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1_2_3_4_5,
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
                                                                        cond_0_1_2_3_4_5_0_1_2_3_4_5,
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

                                                                    cond_0_1_2_3_4_5_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            False,
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        ),
                                                                        cond_0_1_2_3_4_5_0_1_2_3_4_5,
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
                                                            2.650949055239199,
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
                                                                        2.302585092994046,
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
                                                                    -0.00000000000000021707562233822494,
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
                                                        lambda C2, x, l: (
                                                            utils.mul_add_float64(
                                                                xp, (C2) * (x), x, l
                                                            )
                                                        ),
                                                        l,
                                                        ...,
                                                        C2=C2,
                                                        x=x,
                                                        l=l,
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
                    ((ux) << (xp.full((), 15, dtype=xp.uint64, device=device)))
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
                                        (xp.full((), 1, dtype=xp.int32, device=device))
                                        <= (i),
                                    )
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (i)
                                    <= (xp.full((), 15, dtype=xp.int32, device=device)),
                                )
                            )
                        ),
                        cond_0_1_0_1,
                        ...,
                        x=x,
                        i=i,
                    )
                    if xp.any(cond_0_1_0_1):
                        T: utils.ShapedArray[
                            tuple[typing.Literal[16]], Device, utils.float64
                        ]
                        T = xp.stack(
                            [
                                xp.full((), 0, dtype=xp.float64, device=device),
                                xp.full((), 9, dtype=xp.float64, device=device),
                                xp.full((), 99, dtype=xp.float64, device=device),
                                xp.full((), 999, dtype=xp.float64, device=device),
                                xp.full((), 9999, dtype=xp.float64, device=device),
                                xp.full((), 99999, dtype=xp.float64, device=device),
                                xp.full((), 999999, dtype=xp.float64, device=device),
                                xp.full((), 9999999, dtype=xp.float64, device=device),
                                xp.full((), 99999999, dtype=xp.float64, device=device),
                                xp.full((), 999999999, dtype=xp.float64, device=device),
                                xp.full(
                                    (), 9999999999, dtype=xp.float64, device=device
                                ),
                                xp.full(
                                    (), 99999999999, dtype=xp.float64, device=device
                                ),
                                xp.full(
                                    (), 999999999999, dtype=xp.float64, device=device
                                ),
                                xp.full(
                                    (), 9999999999999, dtype=xp.float64, device=device
                                ),
                                xp.full(
                                    (), 99999999999999, dtype=xp.float64, device=device
                                ),
                                xp.full(
                                    (), 999999999999999, dtype=xp.float64, device=device
                                ),
                            ],
                            axis=0,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda T, i: utils._index_flat(
                                    xp, T, xp.astype(i, xp.uint64)
                                ),
                                out,
                                ...,
                                T=T,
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
                    lambda h_h, l_l, x, ax: exp10m1_fast(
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
                                        4589168020290535424,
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
                xp, cond, lambda x: exp10m1_accurate(xp, device, x), tmp_0, ..., x=x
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
