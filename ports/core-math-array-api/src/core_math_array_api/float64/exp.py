# Correctly rounded exponential function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/exp/exp.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

db: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[21], typing.Literal[3]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), -24.96896403739838, dtype=xp.float64, device=device),
                    xp.full((), 1.9689130580912089, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000013533717516041823,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -7.421123488171717, dtype=xp.float64, device=device),
                    xp.full((), 1.2256796396039498, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000028836527279112737,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.25769183680034063, dtype=xp.float64, device=device),
                    xp.full((), 1.5456667084280928, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251563,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.11595781086814885, dtype=xp.float64, device=device),
                    xp.full((), 1.7810255849331564, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000003594938872459226,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.1037516737020303, dtype=xp.float64, device=device),
                    xp.full((), 1.8028982463054148, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251564,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.019571676994419418, dtype=xp.float64, device=device),
                    xp.full((), 1.9612372097506556, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251562,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.0001997928992905134, dtype=xp.float64, device=device
                    ),
                    xp.full((), 1.9996004541159633, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000580132046194103,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00008542005785074093, dtype=xp.float64, device=device
                    ),
                    xp.full((), 1.9998291671806772, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011102230246251564,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.00000000378359350122444, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.9999999962164065, dtype=xp.float64, device=device),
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
                        (),
                        -0.0000000018593351875450545,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999999981406648, dtype=xp.float64, device=device),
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
                        (),
                        -0.0000000014184426421272212,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999999985815574, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005551115123125782,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), -0.000000000603594674424366, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.9999999993964054, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005551115123125782,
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
                        0.00000000000000011102230246251565,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0000000000000002, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011102230246251564,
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
                        0.000000000029103719434007728,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0000000000291036, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251564,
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
                        0.00000000009023326530003611,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0000000000902334, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011102230246251564,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000005843446835809514, dtype=xp.float64, device=device
                    ),
                    xp.full((), 1.0000000005843448, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011102230246251564,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000018367444215357543, dtype=xp.float64, device=device
                    ),
                    xp.full((), 1.0000000018367443, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251564,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000011033070105112662, dtype=xp.float64, device=device
                    ),
                    xp.full((), 1.0000011033076193, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011102230246251564,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000001809480788007787, dtype=xp.float64, device=device
                    ),
                    xp.full((), 1.000001809482425, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251563,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005528277479060492, dtype=xp.float64, device=device),
                    xp.full((), 1.0055435866030302, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000011102230246251563,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6744336219614115, dtype=xp.float64, device=device),
                    xp.full((), 1.3339430572217077, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000011102230246251564,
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
                        -0.000000000000000015234778603368574,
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
                        0.000000000000000007600838874027085,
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
                        0.00000000000000008551889705537965,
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
                        0.0000000000000000017593257387720928,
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
                        0.000000000000000051658567587954574,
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
                        0.000000000000000038292048369240935,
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
                        -0.00000000000000007712630692681486,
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
                        -0.000000000000000018987816313025275,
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
                        0.000000000000000046580275918369356,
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
                        -0.00000000000000007181536135519454,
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
                        -0.0000000000000000285873121003886,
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
                        -0.00000000000000006770511658794786,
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
                        0.00000000000000007949834809697623,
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
                        0.000000000000000037812070533575294,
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
                        -0.00000000000000010125679913674775,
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
                        -0.00000000000000001851380418263111,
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
                        0.00000000000000006429731796556572,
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
                        0.00000000000000001822745842791208,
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
                        0.00000000000000009761887490727595,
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
                        0.00000000000000010332385960676327,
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
                        0.0000000000000000896076779103667,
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
                        0.00000000000000004038875310927817,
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
                        0.00000000000000009336185335478464,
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
                        0.00000000000000006962424022020571,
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
                        -0.00000000000000007173276349900319,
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
                        0.000000000000000025726925943221133,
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
                        -0.00000000000000003929937785484514,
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
                        -0.000000000000000041948832416399384,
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
                        0.000000000000000023028539278028117,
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
                        -0.0000000000000000868093131444458,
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
                        0.00000000000000006745278477310456,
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
                        0.00000000000000003020578887843696,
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
                        -0.00000000000000003252058756084309,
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
                        -0.00000000000000009917232268060917,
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
                        -0.000000000000000017268683712243214,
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
                        0.000000000000000015668188013134103,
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
                        -0.00000000000000011043695780393691,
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
                        -0.00000000000000005767317427160399,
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
                        0.000000000000000004835484978440381,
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
                        0.00000000000000007015121289715443,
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
                        0.0000000000000001050465913408405,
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
    l[0] = (((ch) * (xl)) + ((cl) * (xh))) + (
        utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    if True:  # scope
        out = ahhh
        return out

    return out


def FastFMA_DW[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    ah: utils.ShapedArray[Shape, Device, utils.float64],
    al: utils.ShapedArray[Shape, Device, utils.float64],
    bh: utils.ShapedArray[Shape, Device, utils.float64],
    bl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    ah = xp.asarray(ah, copy=True)
    al = xp.asarray(al, copy=True)
    bh = xp.asarray(bh, copy=True)
    bl = xp.asarray(bl, copy=True)
    ch = xp.asarray(ch, copy=True)
    cl = xp.asarray(cl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dh = utils.mul_add_float64(xp, ah, bh, ch)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = (ch) - (dh)
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e = utils.mul_add_float64(xp, ah, bh, t)
    f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    f = (e) + (cl)
    g: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    g = ((ah) * (bl)) + (f)
    l[0] = ((al) * (bh)) + (g)
    if True:  # scope
        out = dh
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
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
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
                    tmp_0 = FastFMA_DW(
                        xp,
                        device,
                        xh,
                        xl,
                        ch,
                        cl,
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 0
                        ),
                        utils._index_flat(
                            xp, utils._index_flat(xp, c, xp.astype(i, xp.uint64)), 1
                        ),
                        l_cl,
                    )
                    cl = l_cl[0]

                ch = tmp_0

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


def as_exp_database[Shape: tuple[int, ...], Device: utils.Device](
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
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 21, dtype=xp.int32, device=device)
    if True:  # scope
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        r_break = xp.full((), False, dtype=xp.bool, device=device)
        while True:
            if True:  # scope
                cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond = utils._cast_bool(
                    xp, ((a) + (xp.full((), 1, dtype=xp.int32, device=device))) >= (b)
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
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond,
                            ...,
                        )

            m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._cast_bool(
                    xp,
                    (x)
                    < (
                        utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, db),
                                xp.astype(m, xp.uint64),
                            ),
                            0,
                        )
                    ),
                )
                if True:  # scope
                    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0 = cond_0
                    if xp.any(cond_0_0):
                        b = utils._apply_where_with_out(
                            xp, cond_0_0, lambda m: m, b, ..., m=m
                        )

                if True:  # scope
                    cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0_1 = ~(cond_0)
                    if xp.any(cond_0_0_1):
                        a = utils._apply_where_with_out(
                            xp, cond_0_0_1, lambda m: m, a, ..., m=m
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
                lambda x, a: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        utils._index_flat(
                            xp,
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, db),
                                xp.astype(a, xp.uint64),
                            ),
                            0,
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                x=x,
                a=a,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda a: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp,
                                        utils.Constant.eval(xp, device, db),
                                        xp.astype(a, xp.uint64),
                                    ),
                                    1,
                                )
                            )
                            + (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp,
                                        utils.Constant.eval(xp, device, db),
                                        xp.astype(a, xp.uint64),
                                    ),
                                    2,
                                )
                            )
                        ),
                        out,
                        ...,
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

        if True:  # scope
            out = utils._apply_where_with_out(xp, cond_0_1, lambda f: f, out, ..., f=f)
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


def as_exp_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch: utils.ShapedArray[
        tuple[typing.Literal[7], typing.Literal[2]], Device, utils.float64
    ]
    ch = xp.stack(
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
                    xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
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
                    xp.full((), 0.041666666666666664, dtype=xp.float64, device=device),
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
                    xp.full((), 0.008333333333333333, dtype=xp.float64, device=device),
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
                    xp.full((), 0.0013888888892440137, dtype=xp.float64, device=device),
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
                    xp.full((), 0.0001984126983733902, dtype=xp.float64, device=device),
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
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = xp.full((), 5909.278887481194, dtype=xp.float64, device=device)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = xp.round((x) * (s))
    jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    jt = xp.astype(t, xp.int64)
    i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i0 = ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device))) & (
        xp.full((), 63, dtype=xp.int64, device=device)
    )
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i1 = (jt) & (xp.full((), 63, dtype=xp.int64, device=device))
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

    l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2h = xp.full((), 0.00016922538588914904, dtype=xp.float64, device=device)
    l2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2l = xp.full((), 0.000000000000010256140314162804, dtype=xp.float64, device=device)
    l2ll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l2ll = xp.full(
        (),
        0.00000000000000000000000000000032042720746546034,
        dtype=xp.float64,
        device=device,
    )
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx = (x) - ((l2h) * (t))
    dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxl = (l2l) * (t)
    dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxll = ((l2ll) * (t)) + (utils.mul_add_float64(xp, l2l, t, -(dxl)))
    dxh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_dxl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_dxl = [dxl]
            tmp_0 = fasttwosum(xp, device, dx, dxl, e_dxl)
            dxl = e_dxl[0]

        dxh = tmp_0

    dxl = (dxl) + (dxll)
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl = [fl]
            tmp_0_1 = opolydd(
                xp,
                device,
                dxh,
                dxl,
                xp.full((), 7, dtype=xp.int32, device=device),
                ch,
                l_fl,
            )
            fl = l_fl[0]

        fh = tmp_0_1

    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0 = [fl]
            tmp_0_0 = muldd(xp, device, dxh, dxl, fh, fl, l_fl_0)
            fl = l_fl_0[0]

        fh = tmp_0_0

    if True:  # scope
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1 = [fl]
            tmp_0_1_2 = muldd(xp, device, fh, fl, th, tl, l_fl_0_1)
            fl = l_fl_0_1[0]

        fh = tmp_0_1_2

    if True:  # scope
        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl = [fl]
            tmp_0_0_1 = fastsum(xp, device, th, tl, fh, fl, e_fl)
            fl = e_fl[0]

        fh = tmp_0_0_1

    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (utils._view_float64_as_uint64(xp, ix))
            > (xp.full((), 13872814373467765970, dtype=xp.uint64, device=device)),
        )
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = cond
            if xp.any(cond_0):
                ix = utils._apply_where_with_out(
                    xp,
                    cond_0,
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
                e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    if True:  # scope
                        e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        e_e = [e]
                        tmp_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda ix, fh, e_e: fasttwosum(xp, device, ix, fh, e_e),
                            tmp_0_1_2_3,
                            ...,
                            ix=ix,
                            fh=fh,
                            e_e=e_e,
                        )
                        e = utils._apply_where_with_out(
                            xp, cond_0, lambda e_e: e_e[0], e, ..., e_e=e_e
                        )

                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda tmp_0_1_2_3: tmp_0_1_2_3,
                        fh,
                        ...,
                        tmp_0_1_2_3=tmp_0_1_2_3,
                    )

                fl = utils._apply_where_with_out(
                    xp, cond_0, lambda fl, e: (fl) + (e), fl, ..., fl=fl, e=e
                )
                if True:  # scope
                    tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    tmp_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda fh, fl: as_todenormal(xp, device, (fh) + (fl)),
                        tmp_0_1_0,
                        ...,
                        fh=fh,
                        fl=fl,
                    )
                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda tmp_0_1_0: tmp_0_1_0,
                        fh,
                        ...,
                        tmp_0_1_0=tmp_0_1_0,
                    )

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = ~(cond)
            if xp.any(cond_0_0):
                if True:  # scope
                    tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    if True:  # scope
                        e_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        e_fl_0 = [fl]
                        tmp_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda fh, fl, e_fl_0: fasttwosum(
                                xp, device, fh, fl, e_fl_0
                            ),
                            tmp_0_1_2_3_4,
                            ...,
                            fh=fh,
                            fl=fl,
                            e_fl_0=e_fl_0,
                        )
                        fl = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda e_fl_0: e_fl_0[0],
                            fl,
                            ...,
                            e_fl_0=e_fl_0,
                        )

                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                        fh,
                        ...,
                        tmp_0_1_2_3_4=tmp_0_1_2_3_4,
                    )

                ix = utils._apply_where_with_out(
                    xp, cond_0_0, lambda fl: fl, ix, ..., fl=fl
                )
                d: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                d = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda ix: (
                        (
                            (utils._view_float64_as_uint64(xp, ix))
                            + (xp.full((), 4, dtype=xp.uint64, device=device))
                        )
                        & (
                            xp.full(
                                (), 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    ),
                    d,
                    ...,
                    ix=ix,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda d: utils._cast_bool(
                            xp, (d) <= (xp.full((), 4, dtype=xp.uint64, device=device))
                        ),
                        cond_0_1,
                        ...,
                        d=d,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            tmp_0_1_0_1: utils.ShapedArray[
                                Shape, Device, utils.float64
                            ] = xp.zeros((), dtype=xp.float64, device=device)
                            tmp_0_1_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x, fh: as_exp_database(xp, device, x, fh),
                                tmp_0_1_0_1,
                                ...,
                                x=x,
                                fh=fh,
                            )
                            fh = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda tmp_0_1_0_1: tmp_0_1_0_1,
                                fh,
                                ...,
                                tmp_0_1_0_1=tmp_0_1_0_1,
                            )

                if True:  # scope
                    tmp_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros((), dtype=xp.float64, device=device)
                    )
                    tmp_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda fh, ie: as_ldexp(xp, device, fh, ie),
                        tmp_0_1_0_1_2,
                        ...,
                        fh=fh,
                        ie=ie,
                    )
                    fh = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda tmp_0_1_0_1_2: tmp_0_1_0_1_2,
                        fh,
                        ...,
                        tmp_0_1_0_1_2=tmp_0_1_0_1_2,
                    )

    if True:  # scope
        out = fh
        return out

    return out


def exp[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded exponential function for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp_impl(xp, device, x)
    return out


def exp_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                    <= (
                        xp.full((), 4363988038922010624, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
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
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    >= (
                        xp.full((), 4649454530587146736, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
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
                            == (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        ix=ix,
                    )
                    if xp.any(cond_0_1_0_1):
                        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        z = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda: xp.full(
                                (),
                                89884656743115800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z,
                            ...,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1, lambda z: (z) * (z), out, ..., z=z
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
                        lambda aix: utils._cast_bool(
                            xp,
                            (aix)
                            >= (
                                xp.full(
                                    (),
                                    4649765476928139346,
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
                        z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        z_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda: xp.full(
                                (),
                                0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022250738585072014,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z_0,
                            ...,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda z_0: (z_0) * (z_0),
                                out,
                                ...,
                                z_0=z_0,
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full((), 5909.278887481194, dtype=xp.float64, device=device),
            s,
            ...,
        )
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(
            xp, cond, lambda x, s: xp.round((x) * (s)), t, ..., x=x, s=s
        )
        jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jt = utils._apply_where_with_out(
            xp, cond, lambda t: xp.astype(t, xp.int64), jt, ..., t=t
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

        l2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l2h = utils._apply_where_with_out(
            xp,
            cond,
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
            cond,
            lambda: xp.full(
                (), 0.000000000000010256140314162804, dtype=xp.float64, device=device
            ),
            l2l,
            ...,
        )
        dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx = utils._apply_where_with_out(
            xp,
            cond,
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
            xp, cond, lambda dx: (dx) * (dx), dx2, ..., dx=dx
        )
        ch: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
        ch = xp.stack(
            [
                xp.full((), 1, dtype=xp.float64, device=device),
                xp.full((), 0.5, dtype=xp.float64, device=device),
                xp.full((), 0.16666666674124284, dtype=xp.float64, device=device),
                xp.full((), 0.04166666665427057, dtype=xp.float64, device=device),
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
        tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tx = utils._apply_where_with_out(
            xp, cond, lambda th, dx: (th) * (dx), tx, ..., th=th, dx=dx
        )
        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp, cond, lambda tl, tx, p: (tl) + ((tx) * (p)), fl, ..., tl=tl, tx=tx, p=p
        )
        eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        eps = utils._apply_where_with_out(
            xp,
            cond,
            lambda: xp.full(
                (),
                0.0000000000000000002498747194400186,
                dtype=xp.float64,
                device=device,
            ),
            eps,
            ...,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ix: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, ix))
                    > (
                        xp.full(
                            (), 13872814373467765970, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1,
                ...,
                ix=ix,
            )
            if True:  # scope
                cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0_1_2_3,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3):
                    ix = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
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
                    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_e = [e]
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda ix, fh, e_e: fasttwosum(xp, device, ix, fh, e_e),
                                tmp_0,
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
                            lambda tmp_0: tmp_0,
                            fh,
                            ...,
                            tmp_0=tmp_0,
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
                    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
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
                        cond_0_1_0_1_2_3,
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
                            cond_0_1_0_1_2_3,
                            lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                            cond_0_1_2_0,
                            ...,
                            ub=ub,
                            lb=lb,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                tmp_0_1: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: as_exp_accurate(xp, device, x),
                                    tmp_0_1,
                                    ...,
                                    x=x,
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
                            lambda lb: as_todenormal(xp, device, lb),
                            tmp_0_1_0,
                            ...,
                            lb=lb,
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
                cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3_4):
                    ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ub_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda fh, fl, eps: (fh) + ((fl) + (eps)),
                        ub_0,
                        ...,
                        fh=fh,
                        fl=fl,
                        eps=eps,
                    )
                    lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    lb_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda fh, fl, eps: (fh) + ((fl) - (eps)),
                        lb_0,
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
                            lambda ub_0, lb_0: utils._cast_bool(xp, (ub_0) != (lb_0)),
                            cond_0_1_2_0_1,
                            ...,
                            ub_0=ub_0,
                            lb_0=lb_0,
                        )
                        if xp.any(cond_0_1_2_0_1):
                            if True:  # scope
                                tmp_0_0: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                tmp_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x: as_exp_accurate(xp, device, x),
                                    tmp_0_0,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda tmp_0_0: tmp_0_0,
                                        out,
                                        ...,
                                        tmp_0_0=tmp_0_0,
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
                        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda lb_0, ie: as_ldexp(xp, device, lb_0, ie),
                            tmp_0_0_1,
                            ...,
                            lb_0=lb_0,
                            ie=ie,
                        )
                        fh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda tmp_0_0_1: tmp_0_0_1,
                            fh,
                            ...,
                            tmp_0_0_1=tmp_0_0_1,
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
