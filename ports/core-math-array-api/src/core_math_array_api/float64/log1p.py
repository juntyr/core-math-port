# Correctly rounded log(1+x) for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary64/log1p/log1p.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

rt: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[4], typing.Literal[16]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1.4142135679721832, dtype=xp.float64, device=device),
                    xp.full((), 1.3542555570602417, dtype=xp.float64, device=device),
                    xp.full((), 1.296839565038681, dtype=xp.float64, device=device),
                    xp.full((), 1.2418578267097473, dtype=xp.float64, device=device),
                    xp.full((), 1.1892071068286896, dtype=xp.float64, device=device),
                    xp.full((), 1.138788640499115, dtype=xp.float64, device=device),
                    xp.full((), 1.0905077457427979, dtype=xp.float64, device=device),
                    xp.full((), 1.0442737936973572, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0.9576032757759094, dtype=xp.float64, device=device),
                    xp.full((), 0.9170040488243103, dtype=xp.float64, device=device),
                    xp.full((), 0.8781260848045349, dtype=xp.float64, device=device),
                    xp.full((), 0.840896412730217, dtype=xp.float64, device=device),
                    xp.full((), 0.8052451610565186, dtype=xp.float64, device=device),
                    xp.full((), 0.7711054086685181, dtype=xp.float64, device=device),
                    xp.full((), 0.7384130656719208, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0218971371650696, dtype=xp.float64, device=device),
                    xp.full((), 1.019133985042572, dtype=xp.float64, device=device),
                    xp.full((), 1.0163783133029938, dtype=xp.float64, device=device),
                    xp.full((), 1.0136300921440125, dtype=xp.float64, device=device),
                    xp.full((), 1.0108892917633057, dtype=xp.float64, device=device),
                    xp.full((), 1.0081559121608734, dtype=xp.float64, device=device),
                    xp.full((), 1.005429893732071, dtype=xp.float64, device=device),
                    xp.full((), 1.0027112662792206, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0.9972960501909256, dtype=xp.float64, device=device),
                    xp.full((), 0.9945994168519974, dtype=xp.float64, device=device),
                    xp.full((), 0.9919100850820541, dtype=xp.float64, device=device),
                    xp.full((), 0.9892280101776123, dtype=xp.float64, device=device),
                    xp.full((), 0.9865531921386719, dtype=xp.float64, device=device),
                    xp.full((), 0.9838856160640717, dtype=xp.float64, device=device),
                    xp.full((), 0.9812252372503281, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0013547241687775, dtype=xp.float64, device=device),
                    xp.full((), 1.001185268163681, dtype=xp.float64, device=device),
                    xp.full((), 1.0010158717632294, dtype=xp.float64, device=device),
                    xp.full((), 1.0008464753627777, dtype=xp.float64, device=device),
                    xp.full((), 1.0006771385669708, dtype=xp.float64, device=device),
                    xp.full((), 1.000507801771164, dtype=xp.float64, device=device),
                    xp.full((), 1.0003384947776794, dtype=xp.float64, device=device),
                    xp.full((), 1.0001692473888397, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0.9998307824134827, dtype=xp.float64, device=device),
                    xp.full((), 0.9996616095304489, dtype=xp.float64, device=device),
                    xp.full((), 0.9994924515485764, dtype=xp.float64, device=device),
                    xp.full((), 0.9993233233690262, dtype=xp.float64, device=device),
                    xp.full((), 0.9991542249917984, dtype=xp.float64, device=device),
                    xp.full((), 0.998985156416893, dtype=xp.float64, device=device),
                    xp.full((), 0.99881611764431, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0000846087932587, dtype=xp.float64, device=device),
                    xp.full((), 1.000074028968811, dtype=xp.float64, device=device),
                    xp.full((), 1.0000634491443634, dtype=xp.float64, device=device),
                    xp.full((), 1.0000528991222382, dtype=xp.float64, device=device),
                    xp.full((), 1.0000423192977905, dtype=xp.float64, device=device),
                    xp.full((), 1.000031739473343, dtype=xp.float64, device=device),
                    xp.full((), 1.0000211596488953, dtype=xp.float64, device=device),
                    xp.full((), 1.0000105798244476, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0.9999894201755524, dtype=xp.float64, device=device),
                    xp.full((), 0.9999788403511047, dtype=xp.float64, device=device),
                    xp.full((), 0.9999682754278183, dtype=xp.float64, device=device),
                    xp.full((), 0.9999576956033707, dtype=xp.float64, device=device),
                    xp.full((), 0.999947115778923, dtype=xp.float64, device=device),
                    xp.full((), 0.9999365359544754, dtype=xp.float64, device=device),
                    xp.full((), 0.999925971031189, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)
ln: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[4], typing.Literal[16], typing.Literal[3]],
            utils.Device,
            utils.float64,
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.stack(
                        [
                            xp.full(
                                (),
                                0.00000000000000000000000000003490488883071821,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000003657776900127222,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), -0.3465735942390893, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.0000000000000000000000000001272877066394603,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000001128688558916184,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.30325189897030214,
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
                                0.00000000000000000000000000002650191937567658,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000022227775419296888,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.25993020072019135,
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
                                -0.00000000000000000000000000016022661538905634,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000015289396211038625,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), -0.2166085057106102, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                0.000000000000000000000000000030321091170169657,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000005069297698582655,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.17328678826652322,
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
                                -0.000000000000000000000000000027991976676364525,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000026770221006250374,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.12996510139782913,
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
                                -0.000000000000000000000000000004635994551634659,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000023415355238480876,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.08664340956238448,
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
                                -0.000000000000000000000000000019173852981559953,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000001734359053957514,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), -0.0433217095769578, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full((), 0, dtype=xp.float64, device=device),
                            xp.full((), 0, dtype=xp.float64, device=device),
                            xp.full((), 0, dtype=xp.float64, device=device),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.000000000000000000000000000013799658208253054,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000024805886252056986,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.043321703925357724,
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
                                -0.00000000000000000000000000003790535294855601,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000012128199025240673,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.08664339144161204, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.00000000000000000000000000013913370763532092,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000021196719565490138,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.12996509109598264, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.00000000000000000000000000008550365205465717,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000004039406366217252,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.1732867981409072, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.00000000000000000000000000017933681318627213,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000006025273770489546,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.21660850003263477, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.00000000000000000000000000018880446316802402,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000019029947617630476,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.259930197943504, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.0000000000000000000000000001604129377092513,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000036675038976677543,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.3032519013777346, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.stack(
                        [
                            xp.full(
                                (),
                                0.00000000000000000000000000002346114658914315,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000000903614080295525,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.02166083814972808,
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
                                -0.00000000000000000000000000006232044190254348,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000022133018132246406,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.018953232390231278,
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
                                0.00000000000000000000000000019935150436737024,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000003977016158101138,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.016245635461928032,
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
                                0.00000000000000000000000000012349341255741007,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000000000000017881106211080862,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.013538037966100092,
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
                                0.00000000000000000000000000019600991825647759,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000035762821230998044,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.010830430346686626,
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
                                -0.00000000000000000000000000019878191392801914,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000003593318524471263,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.008122832450681017,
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
                                0.00000000000000000000000000009085502763279599,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000002413181416410097,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0054152050070115365,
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
                                0.00000000000000000000000000018051038340171896,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000009024391839988719,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.002707597426706343,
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
                            xp.full((), 0, dtype=xp.float64, device=device),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.0000000000000000000000000000315700554895806,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000004438879756174488,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0027076120850324514,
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
                                -0.00000000000000000000000000009937762599854552,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000018890618343455317,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.005415219015958428,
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
                                0.0000000000000000000000000001354079384383042,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000002648787547416538,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.008122815843307762,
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
                                -0.0000000000000000000000000000021122510366764825,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000007340773574192948,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.010830427745531779,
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
                                0.00000000000000000000000000008929076391630039,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000020948791037969876,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.013538034913835872,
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
                                0.00000000000000000000000000019305385687165429,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000021247264178488656,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.016245632524260145,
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
                                0.000000000000000000000000000024990170554789388,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000005657531516759797,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.018953246127239254,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ],
                        axis=0,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.000000000000000000000000000028344613129851583,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000018576854033204012,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0013538073581003118,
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
                                0.00000000000000000000000000011686217358759985,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000004034104270472757,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0011845662875202834,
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
                                0.0000000000000000000000000001404009973870391,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000040774796000332313,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0010153561142942635,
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
                                -0.00000000000000000000000000005433498024814066,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000016618415933064737,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0008461173047180637,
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
                                0.0000000000000000000000000000880108153457782,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000041280134134017224,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0006769094125047559,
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
                                -0.00000000000000000000000000014532145801396695,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000004438534624609597,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0005076728830317734,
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
                                0.00000000000000000000000000016859322229114166,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000009410162557367793,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0003384375013411045,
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
                                -0.0000000000000000000000000000011090049766742229,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000018006683696216685,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00016923306793614756,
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
                            xp.full((), 0, dtype=xp.float64, device=device),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                0.00000000000000000000000000016033889529050001,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000017342749815711204,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0001692319056019187,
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
                                0.00000000000000000000000000016510080690668139,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000002690203937922561,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00033844773679447826,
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
                                -0.000000000000000000000000000022865107345493895,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000000000000018869831490256793,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0005076772977190558,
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
                                0.00000000000000000000000000019822155314551572,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000000006526775125133817,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0006769056799384998,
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
                                -0.00000000000000000000000000004922500256052395,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000003130564265885368,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0008461328779958421,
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
                                -0.000000000000000000000000000035533487733002313,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000000000000004807077231744788,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0010153588855246198,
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
                                -0.000000000000000000000000000032767427117080355,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000002120117271892569,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0011845836979773594,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ],
                        axis=0,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.stack(
                        [
                            xp.full(
                                (),
                                0.00000000000000000000000000006318855149463929,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000000000000260414824845909,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00008460521439701552,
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
                                -0.00000000000000000000000000009712140128135025,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000002986506832639214,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00007402622850349871,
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
                                0.00000000000000000000000000003932399183726781,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000001000448588440564,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000634471316516283,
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
                                -0.00000000000000000000000000019091446271098117,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000030637457461517507,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00005289772343530785,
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
                                0.00000000000000000000000000015385934816018816,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000000000004160612369426621,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.0000423184019382461,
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
                                0.00000000000000000000000000011308489491448164,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000017363853975856337,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000031738969482830726,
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
                                -0.00000000000000000000000000016003354773735187,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000012651615762873333,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000021159425159567036,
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
                                -0.00000000000000000000000000014870885186807698,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000000000000422723578155497,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000010579768058960326,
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
                            xp.full((), 0, dtype=xp.float64, device=device),
                        ],
                        axis=0,
                    ),
                    xp.stack(
                        [
                            xp.full(
                                (),
                                -0.00000000000000000000000000017228450156377404,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000042193409271485873,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000010579880836303346,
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
                                -0.0000000000000000000000000001066603640926905,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000013283204115511192,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.000021159872630960308,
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
                                0.00000000000000000000000000007582077643761001,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000000000002843132779626563,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00003172507513227174,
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
                                -0.0000000000000000000000000001977812516276072,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000008656180116755515,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00004230529157212004,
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
                                0.0000000000000000000000000001635630552961741,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000038312875896217467,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00005288561987981666,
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
                                -0.00000000000000000000000000008368784719608391,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.00000000000030647590088119876,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000634660591458669,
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
                                0.00000000000000000000000000013231985095898426,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.000000000000028183958406165062,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                0.0000740317091185716,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ],
                        axis=0,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)
rf: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.4065934121608734, dtype=xp.float64, device=device),
            xp.full((), 1.3913043439388275, dtype=xp.float64, device=device),
            xp.full((), 1.376344084739685, dtype=xp.float64, device=device),
            xp.full((), 1.3617021143436432, dtype=xp.float64, device=device),
            xp.full((), 1.3473684191703796, dtype=xp.float64, device=device),
            xp.full((), 1.3333333432674408, dtype=xp.float64, device=device),
            xp.full((), 1.319587618112564, dtype=xp.float64, device=device),
            xp.full((), 1.3061224520206451, dtype=xp.float64, device=device),
            xp.full((), 1.2929292917251587, dtype=xp.float64, device=device),
            xp.full((), 1.280000001192093, dtype=xp.float64, device=device),
            xp.full((), 1.2673267424106598, dtype=xp.float64, device=device),
            xp.full((), 1.2549019753932953, dtype=xp.float64, device=device),
            xp.full((), 1.2427184581756592, dtype=xp.float64, device=device),
            xp.full((), 1.2307692170143127, dtype=xp.float64, device=device),
            xp.full((), 1.2190476059913635, dtype=xp.float64, device=device),
            xp.full((), 1.2075471580028534, dtype=xp.float64, device=device),
            xp.full((), 1.1962616741657257, dtype=xp.float64, device=device),
            xp.full((), 1.185185194015503, dtype=xp.float64, device=device),
            xp.full((), 1.1743119359016418, dtype=xp.float64, device=device),
            xp.full((), 1.1636363565921783, dtype=xp.float64, device=device),
            xp.full((), 1.1531531512737274, dtype=xp.float64, device=device),
            xp.full((), 1.1428571343421936, dtype=xp.float64, device=device),
            xp.full((), 1.1327433586120605, dtype=xp.float64, device=device),
            xp.full((), 1.1228070259094238, dtype=xp.float64, device=device),
            xp.full((), 1.113043487071991, dtype=xp.float64, device=device),
            xp.full((), 1.1034482717514038, dtype=xp.float64, device=device),
            xp.full((), 1.0940170884132385, dtype=xp.float64, device=device),
            xp.full((), 1.0847457647323608, dtype=xp.float64, device=device),
            xp.full((), 1.075630247592926, dtype=xp.float64, device=device),
            xp.full((), 1.0666666626930237, dtype=xp.float64, device=device),
            xp.full((), 1.0578512251377106, dtype=xp.float64, device=device),
            xp.full((), 1.0491803288459778, dtype=xp.float64, device=device),
            xp.full((), 1.0406503975391388, dtype=xp.float64, device=device),
            xp.full((), 1.0322580635547638, dtype=xp.float64, device=device),
            xp.full((), 1.0239999890327454, dtype=xp.float64, device=device),
            xp.full((), 1.0158730149269104, dtype=xp.float64, device=device),
            xp.full((), 1.0078740119934082, dtype=xp.float64, device=device),
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.9846153855323792, dtype=xp.float64, device=device),
            xp.full((), 0.969696968793869, dtype=xp.float64, device=device),
            xp.full((), 0.955223873257637, dtype=xp.float64, device=device),
            xp.full((), 0.9411764740943909, dtype=xp.float64, device=device),
            xp.full((), 0.9275362342596054, dtype=xp.float64, device=device),
            xp.full((), 0.9142857193946838, dtype=xp.float64, device=device),
            xp.full((), 0.9014084488153458, dtype=xp.float64, device=device),
            xp.full((), 0.8888888955116272, dtype=xp.float64, device=device),
            xp.full((), 0.8767123222351074, dtype=xp.float64, device=device),
            xp.full((), 0.8648648709058762, dtype=xp.float64, device=device),
            xp.full((), 0.8533333390951157, dtype=xp.float64, device=device),
            xp.full((), 0.8421052694320679, dtype=xp.float64, device=device),
            xp.full((), 0.8311688303947449, dtype=xp.float64, device=device),
            xp.full((), 0.8205128163099289, dtype=xp.float64, device=device),
            xp.full((), 0.8101265877485275, dtype=xp.float64, device=device),
            xp.full((), 0.7999999970197678, dtype=xp.float64, device=device),
            xp.full((), 0.790123462677002, dtype=xp.float64, device=device),
            xp.full((), 0.7804878056049347, dtype=xp.float64, device=device),
            xp.full((), 0.77108433842659, dtype=xp.float64, device=device),
            xp.full((), 0.7619047611951828, dtype=xp.float64, device=device),
            xp.full((), 0.7529411762952805, dtype=xp.float64, device=device),
            xp.full((), 0.7441860437393188, dtype=xp.float64, device=device),
            xp.full((), 0.7356321811676025, dtype=xp.float64, device=device),
            xp.full((), 0.7272727340459824, dtype=xp.float64, device=device),
            xp.full((), 0.7191011309623718, dtype=xp.float64, device=device),
            xp.full((), 0.7111111134290695, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lf: typing.Final[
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
                    xp.full(
                        (),
                        -0.00000000000044317381942116306,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3411707613604449, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000040013912138283334,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.33024168407700927, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000005834312866157871,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3194307698349803, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000020589937312616874,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3087354718709321, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000410542279907291,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2981533709216819, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000039179600956244317,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2876820799019697, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000002901974483200145,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.277319277267452, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000003910306005521957,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2670627875777427, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000003465251888791423,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.25691041285335814, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000036574839178152967,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.24686007886248262, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000011415887706053916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.23690975476165477, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000023822881743566464,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.22705746227711643, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000027945714282238234,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.21730128500348656, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000002708615599425364,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2076393536026444, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000010576762150473066,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.19806990305187355, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000002540192818466683,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.18859116002840892, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000015113494587817901,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.17920142270577344, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000043834330703842754,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1698990442455397, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000003792449453029353,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.16068238960633607, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000011428429246927808,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1515498920734899, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000044049225141438904,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.14250006097790902, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000019554170652836846,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.13353138517413754, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000015136391349708576,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.12464244148213766, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000002509147301913318,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.11583182297545136, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000032365244047734355,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1070981434722853, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000002612379657200911,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.09844006908770098, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000022426493126728326,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.08985632399981114, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.000000000000450032233526228,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.08134564131614752, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000008398714884436042,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.0729067666170522, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000020614111664603966,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.06453851741207473, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000013723794718518895,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.056239704586005246, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000013631357719125273,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.048009220117819495, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000004993089539480097,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03984589993251575, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000003334806483348034,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03174869738359121, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000001800157615691043,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.02371651590692636, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000014896708715749982,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.01574835603696556, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000009877715405793228,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.00784317373563681, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000000011858461261560205,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000004530194485971635,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0155041856050957, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000004529858811723982,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.030771659598030965, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000039257853815446455,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.045809543714312895, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000002795029310822492,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.060624618091424054, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000016407972428595914,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.07522341867661453, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000038120527306180076,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0896121531013705, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000015138510210342702,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.10379679577727075, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000004651953004204541,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1177830282058494, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000010198511967129953,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1315763652391979, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000007715560696105245,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.14518200285965577, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000002044955059142679,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1586050234245704, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000014090904680505034,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17185024947593774, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000027685839756515255,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18492233942561143, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000029340599350926274,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19782574845248746, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000004544050862071814,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2105647623548066, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000018568266035034247,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.22314355503931438, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000009306682751802988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2355660638622794, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000004417179992524854,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.24783616297281696, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000023999639248253294,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2599575230397022, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.0000000000003687038376190463,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.27193371641533304, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000009383413327312139,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2837681733635691, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000041482013779496806,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.29546421661871136, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000008403851380030668,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.30702503902011813, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000004371652995193829,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.31845372180487175, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        -0.00000000000011113422665234201,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.32975327612803085, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000001391337365710706,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.34092658371082507, dtype=xp.float64, device=device),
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


def twosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    ch = xp.asarray(ch, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = (xh) + (ch)
    d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d = (s) - (xh)
    l[0] = ((ch) - (d)) + ((xh) + ((d) - (s)))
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


def sum[Shape: tuple[int, ...], Device: utils.Device](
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
            l_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_sl = [sl]
            tmp = twosum(xp, device, xh, ch, l_sl)
            sl = l_sl[0]

        sh = tmp

    l[0] = ((xl) + (cl)) + (sl)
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
    x: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    ch = xp.asarray(ch, copy=True)
    cl = xp.asarray(cl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (x)
    l[0] = ((cl) * (x)) + (utils.mul_add_float64(xp, ch, x, -(ahhh)))
    if True:  # scope
        out = ahhh
        return out

    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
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
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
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
                    tmp_0_1 = muldd(xp, device, xh, xl, ch, cl, l_cl)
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


def polyddd[Shape: tuple[int, ...], Device: utils.Device](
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
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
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
                    tmp_0_1 = mulddd(xp, device, x, ch, cl, l_cl)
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


def as_log1p_refine[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    a: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    a = xp.asarray(a, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cz: utils.ShapedArray[
        tuple[typing.Literal[5], typing.Literal[2]], Device, utils.float64
    ]
    cz = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.3333333333333333, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018503717077085944,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.25, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000001480959314983063,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011102230271317301,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.16666666666666666, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009338820764972004,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14285714285714285, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008043908218114221,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    czl: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
    czl = xp.stack(
        [
            xp.full((), -0.12499999999979157, dtype=xp.float64, device=device),
            xp.full((), 0.1111111111108786, dtype=xp.float64, device=device),
            xp.full((), -0.10000021855066944, dtype=xp.float64, device=device),
            xp.full((), 0.09090930947431196, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    cy: utils.ShapedArray[
        tuple[typing.Literal[5], typing.Literal[2]], Device, utils.float64
    ]
    cy = xp.stack(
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
                    xp.full((), -0.5, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3333333333333333, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001850371707708594,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), -0.25, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000009244510330277069,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011102230246251552,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    cl: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
    cl = xp.stack(
        [
            xp.full((), -0.16666666666666666, dtype=xp.float64, device=device),
            xp.full((), 0.14285714285714285, dtype=xp.float64, device=device),
            xp.full((), -0.12500000001309675, dtype=xp.float64, device=device),
            xp.full((), 0.11111111112421457, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    ln22: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ln21: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ln20: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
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
                    xp,
                    (ax)
                    < (
                        xp.full((), 9124292845052624896, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                ax=ax,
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
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        (),
                                        8736983277098762240,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ax: utils._cast_bool(
                                        xp,
                                        (ax)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    ax=ax,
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

                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda x: utils.mul_add_float64(
                                        xp,
                                        xp.abs(x),
                                        xp.full(
                                            (),
                                            -0.00000000000000005551115123125783,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        x,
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

                    x2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x2h = utils._apply_where_with_out(
                        xp, cond_0_1, lambda x: (x) * (x), x2h, ..., x=x
                    )
                    x2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x2l = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x, x2h: utils.mul_add_float64(xp, x, x, -(x2h)),
                        x2l,
                        ...,
                        x=x,
                        x2h=x2h,
                    )
                    x3l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x3h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        if True:  # scope
                            l_x3l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_x3l = [x3l]
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x, x2h, x2l, l_x3l: mulddd(
                                    xp, device, x, x2h, x2l, l_x3l
                                ),
                                tmp,
                                ...,
                                x=x,
                                x2h=x2h,
                                x2l=x2l,
                                l_x3l=l_x3l,
                            )
                            x3l = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_x3l: l_x3l[0],
                                x3l,
                                ...,
                                l_x3l=l_x3l,
                            )

                        x3h = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp: tmp, x3h, ..., tmp=tmp
                        )

                    sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    sl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x, czl, x2h: (
                            (x)
                            * (
                                (
                                    (utils._index_flat(xp, czl, 0))
                                    + ((x) * (utils._index_flat(xp, czl, 1)))
                                )
                                + (
                                    (x2h)
                                    * (
                                        (utils._index_flat(xp, czl, 2))
                                        + ((x) * (utils._index_flat(xp, czl, 3)))
                                    )
                                )
                            )
                        ),
                        sl,
                        ...,
                        x=x,
                        czl=czl,
                        x2h=x2h,
                    )
                    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_sl = [sl]
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x, cz, l_sl: polyddd(
                                    xp,
                                    device,
                                    x,
                                    xp.full((), 5, dtype=xp.int32, device=device),
                                    cz,
                                    l_sl,
                                ),
                                tmp_0,
                                ...,
                                x=x,
                                cz=cz,
                                l_sl=l_sl,
                            )
                            sl = utils._apply_where_with_out(
                                xp, cond_0_1, lambda l_sl: l_sl[0], sl, ..., l_sl=l_sl
                            )

                        sh = utils._apply_where_with_out(
                            xp, cond_0_1, lambda tmp_0: tmp_0, sh, ..., tmp_0=tmp_0
                        )

                    if True:  # scope
                        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_sl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_sl_0 = [sl]
                            tmp_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda sh, sl, x3h, x3l, l_sl_0: muldd(
                                    xp, device, sh, sl, x3h, x3l, l_sl_0
                                ),
                                tmp_0_1,
                                ...,
                                sh=sh,
                                sl=sl,
                                x3h=x3h,
                                x3l=x3l,
                                l_sl_0=l_sl_0,
                            )
                            sl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda l_sl_0: l_sl_0[0],
                                sl,
                                ...,
                                l_sl_0=l_sl_0,
                            )

                        sh = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_1: tmp_0_1,
                            sh,
                            ...,
                            tmp_0_1=tmp_0_1,
                        )

                    x2h = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x2h: (
                            (x2h) * (xp.full((), -0.5, dtype=xp.float64, device=device))
                        ),
                        x2h,
                        ...,
                        x2h=x2h,
                    )
                    x2l = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x2l: (
                            (x2l) * (xp.full((), -0.5, dtype=xp.float64, device=device))
                        ),
                        x2l,
                        ...,
                        x2l=x2l,
                    )
                    ln22 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda x: x, ln22, ..., x=x
                    )
                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_ln20: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_ln20 = [ln20]
                            tmp_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x2h, x2l, sh, sl, e_ln20: fastsum(
                                    xp, device, x2h, x2l, sh, sl, e_ln20
                                ),
                                tmp_0_0,
                                ...,
                                x2h=x2h,
                                x2l=x2l,
                                sh=sh,
                                sl=sl,
                                e_ln20=e_ln20,
                            )
                            ln20 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda e_ln20: e_ln20[0],
                                ln20,
                                ...,
                                e_ln20=e_ln20,
                            )

                        ln21 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tmp_0_0: tmp_0_0,
                            ln21,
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
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0):
                    j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda a: xp.astype(
                            xp.round(
                                (a)
                                * (
                                    xp.full(
                                        (),
                                        94548.4621996991,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            ),
                            xp.int64,
                        ),
                        j,
                        ...,
                        a=a,
                    )
                    i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    i = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda j: (
                            (j) + (xp.full((), 34952, dtype=xp.int64, device=device))
                        ),
                        i,
                        ...,
                        j=j,
                    )
                    j1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    j1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i: xp.astype(
                            ((i) >> (xp.full((), 12, dtype=xp.int64, device=device)))
                            & (xp.full((), 15, dtype=xp.int64, device=device)),
                            xp.int32,
                        ),
                        j1,
                        ...,
                        i=i,
                    )
                    j2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    j2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i: xp.astype(
                            ((i) >> (xp.full((), 8, dtype=xp.int64, device=device)))
                            & (xp.full((), 15, dtype=xp.int64, device=device)),
                            xp.int32,
                        ),
                        j2,
                        ...,
                        i=i,
                    )
                    j3: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    j3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i: xp.astype(
                            ((i) >> (xp.full((), 4, dtype=xp.int64, device=device)))
                            & (xp.full((), 15, dtype=xp.int64, device=device)),
                            xp.int32,
                        ),
                        j3,
                        ...,
                        i=i,
                    )
                    j4: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    j4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i: xp.astype(
                            (i) & (xp.full((), 15, dtype=xp.int64, device=device)),
                            xp.int32,
                        ),
                        j4,
                        ...,
                        i=i,
                    )
                    je: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    je = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i: xp.astype(
                            (i) >> (xp.full((), 16, dtype=xp.int64, device=device)),
                            xp.int32,
                        ),
                        je,
                        ...,
                        i=i,
                    )
                    L: utils.ShapedArray[
                        tuple[typing.Literal[3]], Device, utils.float64
                    ]
                    L = xp.stack(
                        [
                            (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                0,
                                            ),
                                            xp.astype(j1, xp.uint64),
                                        ),
                                        0,
                                    )
                                )
                                + (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                1,
                                            ),
                                            xp.astype(j2, xp.uint64),
                                        ),
                                        0,
                                    )
                                )
                            )
                            + (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                2,
                                            ),
                                            xp.astype(j3, xp.uint64),
                                        ),
                                        0,
                                    )
                                )
                                + (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                3,
                                            ),
                                            xp.astype(j4, xp.uint64),
                                        ),
                                        0,
                                    )
                                )
                            ),
                            (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                0,
                                            ),
                                            xp.astype(j1, xp.uint64),
                                        ),
                                        1,
                                    )
                                )
                                + (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                1,
                                            ),
                                            xp.astype(j2, xp.uint64),
                                        ),
                                        1,
                                    )
                                )
                            )
                            + (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                2,
                                            ),
                                            xp.astype(j3, xp.uint64),
                                        ),
                                        1,
                                    )
                                )
                                + (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                3,
                                            ),
                                            xp.astype(j4, xp.uint64),
                                        ),
                                        1,
                                    )
                                )
                            ),
                            (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                0,
                                            ),
                                            xp.astype(j1, xp.uint64),
                                        ),
                                        2,
                                    )
                                )
                                + (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                1,
                                            ),
                                            xp.astype(j2, xp.uint64),
                                        ),
                                        2,
                                    )
                                )
                            )
                            + (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                2,
                                            ),
                                            xp.astype(j3, xp.uint64),
                                        ),
                                        2,
                                    )
                                )
                                + (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, ln),
                                                3,
                                            ),
                                            xp.astype(j4, xp.uint64),
                                        ),
                                        2,
                                    )
                                )
                            ),
                        ],
                        axis=0,
                    )
                    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda ix: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (
                                            xp.astype(
                                                utils._view_float64_as_uint64(xp, ix),
                                                xp.int64,
                                            )
                                        )
                                        < (
                                            xp.full(
                                                (),
                                                5084563979301289984,
                                                dtype=xp.int64,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, ix))
                                        < (
                                            xp.full(
                                                (),
                                                13826050856027422720,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_0,
                            ...,
                            ix=ix,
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
                                    tmp_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        l_dt: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        l_dt = [dt]
                                        tmp_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda x, l_dt: twosum(
                                                xp,
                                                device,
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                x,
                                                l_dt,
                                            ),
                                            tmp_0_1_2,
                                            ...,
                                            x=x,
                                            l_dt=l_dt,
                                        )
                                        dt = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda l_dt: l_dt[0],
                                            dt,
                                            ...,
                                            l_dt=l_dt,
                                        )

                                    t = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda tmp_0_1_2: tmp_0_1_2,
                                        t,
                                        ...,
                                        tmp_0_1_2=tmp_0_1_2,
                                    )

                                if True:  # scope
                                    cond_0_1_2_3_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda dt: utils._cast_bool(
                                            xp,
                                            (
                                                (utils._view_float64_as_uint64(xp, dt))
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
                                                    (),
                                                    0,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0,
                                        ...,
                                        dt=dt,
                                    )
                                    if xp.any(cond_0_1_2_3_0):
                                        dt = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda: xp.full(
                                                (), 0, dtype=xp.float64, device=device
                                            ),
                                            dt,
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
                                        lambda ix: utils._cast_bool(
                                            xp,
                                            (
                                                xp.astype(
                                                    utils._view_float64_as_uint64(
                                                        xp, ix
                                                    ),
                                                    xp.int64,
                                                )
                                            )
                                            >= (
                                                xp.full(
                                                    (),
                                                    5084563979301289984,
                                                    dtype=xp.int64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0,
                                        ...,
                                        ix=ix,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda cond_0_1_0_0: cond_0_1_0_0,
                                            cond_0_1_2_3_0_1,
                                            ...,
                                            cond_0_1_0_0=cond_0_1_0_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0_1):
                                            t = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda x: x,
                                                t,
                                                ...,
                                                x=x,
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
                                        cond_0_1_2_3_0_1_2 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1,
                                                lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                                cond_0_1_2_3_0_1_2,
                                                ...,
                                                cond_0_1_0_0=cond_0_1_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2):
                                            t = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda x: (
                                                    (
                                                        xp.full(
                                                            (),
                                                            1,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (x)
                                                ),
                                                t,
                                                ...,
                                                x=x,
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

                                dt = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda: xp.full(
                                        (), 0, dtype=xp.float64, device=device
                                    ),
                                    dt,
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

                    t = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda t, je: utils._view_uint64_as_float64(
                            xp,
                            (utils._view_float64_as_uint64(xp, t))
                            - (
                                (xp.astype(je, xp.uint64))
                                << (xp.full((), 52, dtype=xp.uint64, device=device))
                            ),
                        ),
                        t,
                        ...,
                        t=t,
                        je=je,
                    )
                    t12: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t12 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda j1, j2: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, utils.Constant.eval(xp, device, rt), 0
                                    ),
                                    xp.astype(j1, xp.uint64),
                                )
                            )
                            * (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, utils.Constant.eval(xp, device, rt), 1
                                    ),
                                    xp.astype(j2, xp.uint64),
                                )
                            )
                        ),
                        t12,
                        ...,
                        j1=j1,
                        j2=j2,
                    )
                    t34: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    t34 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda j3, j4: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, utils.Constant.eval(xp, device, rt), 2
                                    ),
                                    xp.astype(j3, xp.uint64),
                                )
                            )
                            * (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, utils.Constant.eval(xp, device, rt), 3
                                    ),
                                    xp.astype(j4, xp.uint64),
                                )
                            )
                        ),
                        t34,
                        ...,
                        j3=j3,
                        j4=j4,
                    )
                    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda t12, t34: (t12) * (t34),
                        th,
                        ...,
                        t12=t12,
                        t34=t34,
                    )
                    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda t12, t34, th: utils.mul_add_float64(xp, t12, t34, -(th)),
                        tl,
                        ...,
                        t12=t12,
                        t34=t34,
                        th=th,
                    )
                    dh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dh = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda th, t: (th) * (t), dh, ..., th=th, t=t
                    )
                    dl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda th, t, dh: utils.mul_add_float64(xp, th, t, -(dh)),
                        dl,
                        ...,
                        th=th,
                        t=t,
                        dh=dh,
                    )
                    sh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    sh_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda tl, t: (tl) * (t), sh_0, ..., tl=tl, t=t
                    )
                    sl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    sl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda tl, t, sh_0: utils.mul_add_float64(xp, tl, t, -(sh_0)),
                        sl_0,
                        ...,
                        tl=tl,
                        t=t,
                        sh_0=sh_0,
                    )
                    xl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    xh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_xl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_xl = [xl]
                            tmp_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda dh, dl, e_xl: fasttwosum(
                                    xp,
                                    device,
                                    (dh)
                                    - (xp.full((), 1, dtype=xp.float64, device=device)),
                                    dl,
                                    e_xl,
                                ),
                                tmp_0_1_2_3,
                                ...,
                                dh=dh,
                                dl=dl,
                                e_xl=e_xl,
                            )
                            xl = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda e_xl: e_xl[0], xl, ..., e_xl=e_xl
                            )

                        xh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3: tmp_0_1_2_3,
                            xh,
                            ...,
                            tmp_0_1_2_3=tmp_0_1_2_3,
                        )

                    if True:  # scope
                        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_xl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            e_xl_0 = [xl]
                            tmp_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda xh, xl, sh_0, sl_0, e_xl_0: fastsum(
                                    xp, device, xh, xl, sh_0, sl_0, e_xl_0
                                ),
                                tmp_0_0_1,
                                ...,
                                xh=xh,
                                xl=xl,
                                sh_0=sh_0,
                                sl_0=sl_0,
                                e_xl_0=e_xl_0,
                            )
                            xl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda e_xl_0: e_xl_0[0],
                                xl,
                                ...,
                                e_xl_0=e_xl_0,
                            )

                        xh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_0_1: tmp_0_0_1,
                            xh,
                            ...,
                            tmp_0_0_1=tmp_0_0_1,
                        )

                    if True:  # scope
                        cond_0_1_2_0_1_2: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda dt: utils._cast_bool(
                                xp,
                                (utils._view_float64_as_uint64(xp, dt))
                                != (xp.full((), 0, dtype=xp.uint64, device=device)),
                            ),
                            cond_0_1_2_0_1_2,
                            ...,
                            dt=dt,
                        )
                        if xp.any(cond_0_1_2_0_1_2):
                            dt = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda dt, je: utils._view_uint64_as_float64(
                                    xp,
                                    (utils._view_float64_as_uint64(xp, dt))
                                    - (
                                        (xp.astype(je, xp.uint64))
                                        << (
                                            xp.full(
                                                (), 52, dtype=xp.uint64, device=device
                                            )
                                        )
                                    ),
                                ),
                                dt,
                                ...,
                                dt=dt,
                                je=je,
                            )
                            ddh: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ddh = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda th, dt: (th) * (dt),
                                ddh,
                                ...,
                                th=th,
                                dt=dt,
                            )
                            ddl: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            ddl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2,
                                lambda th, dt, ddh, tl: (
                                    (utils.mul_add_float64(xp, th, dt, -(ddh)))
                                    + ((tl) * (dt))
                                ),
                                ddl,
                                ...,
                                th=th,
                                dt=dt,
                                ddh=ddh,
                                tl=tl,
                            )
                            if True:  # scope
                                tmp_0_1_2_3_4: utils.ShapedArray[
                                    Shape, Device, utils.float64
                                ] = xp.zeros((), dtype=xp.float64, device=device)
                                if True:  # scope
                                    e_xl_0_1: list[
                                        utils.ShapedArray[Shape, Device, utils.float64]
                                    ]
                                    e_xl_0_1 = [xl]
                                    tmp_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda xh, xl, ddh, ddl, e_xl_0_1: fastsum(
                                            xp, device, xh, xl, ddh, ddl, e_xl_0_1
                                        ),
                                        tmp_0_1_2_3_4,
                                        ...,
                                        xh=xh,
                                        xl=xl,
                                        ddh=ddh,
                                        ddl=ddl,
                                        e_xl_0_1=e_xl_0_1,
                                    )
                                    xl = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda e_xl_0_1: e_xl_0_1[0],
                                        xl,
                                        ...,
                                        e_xl_0_1=e_xl_0_1,
                                    )

                                xh = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2,
                                    lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                                    xh,
                                    ...,
                                    tmp_0_1_2_3_4=tmp_0_1_2_3_4,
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

                    sl_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda xh, cl: (
                            (xh)
                            * (
                                (
                                    (utils._index_flat(xp, cl, 0))
                                    + ((xh) * (utils._index_flat(xp, cl, 1)))
                                )
                                + (
                                    ((xh) * (xh))
                                    * (
                                        (utils._index_flat(xp, cl, 2))
                                        + ((xh) * (utils._index_flat(xp, cl, 3)))
                                    )
                                )
                            )
                        ),
                        sl_0,
                        ...,
                        xh=xh,
                        cl=cl,
                    )
                    if True:  # scope
                        tmp_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_sl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_sl_0_1 = [sl_0]
                            tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda xh, xl, cy, l_sl_0_1: polydd(
                                    xp,
                                    device,
                                    xh,
                                    xl,
                                    xp.full((), 5, dtype=xp.int32, device=device),
                                    cy,
                                    l_sl_0_1,
                                ),
                                tmp_0_1_2_3_4_5,
                                ...,
                                xh=xh,
                                xl=xl,
                                cy=cy,
                                l_sl_0_1=l_sl_0_1,
                            )
                            sl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_sl_0_1: l_sl_0_1[0],
                                sl_0,
                                ...,
                                l_sl_0_1=l_sl_0_1,
                            )

                        sh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                            sh_0,
                            ...,
                            tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
                        )

                    if True:  # scope
                        tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_sl_0_1_2: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_sl_0_1_2 = [sl_0]
                            tmp_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda xh, xl, sh_0, sl_0, l_sl_0_1_2: muldd(
                                    xp, device, xh, xl, sh_0, sl_0, l_sl_0_1_2
                                ),
                                tmp_0_0_1_2,
                                ...,
                                xh=xh,
                                xl=xl,
                                sh_0=sh_0,
                                sl_0=sl_0,
                                l_sl_0_1_2=l_sl_0_1_2,
                            )
                            sl_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_sl_0_1_2: l_sl_0_1_2[0],
                                sl_0,
                                ...,
                                l_sl_0_1_2=l_sl_0_1_2,
                            )

                        sh_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_0_1_2: tmp_0_0_1_2,
                            sh_0,
                            ...,
                            tmp_0_0_1_2=tmp_0_0_1_2,
                        )

                    if True:  # scope
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda je: utils._cast_bool(
                                xp,
                                (je) != (xp.full((), 0, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_0,
                            ...,
                            je=je,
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
                                ln22 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda je: (
                                        (
                                            xp.full(
                                                (),
                                                0.6931471805601177,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (xp.astype(je, xp.float64))
                                    ),
                                    ln22,
                                    ...,
                                    je=je,
                                )
                                ln21 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda je: (
                                        (
                                            xp.full(
                                                (),
                                                -0.00000000000017239444525615996,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (xp.astype(je, xp.float64))
                                    ),
                                    ln21,
                                    ...,
                                    je=je,
                                )
                                ln20 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda je: (
                                        (
                                            xp.full(
                                                (),
                                                0.000000000000000000000000011612227229362532,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (xp.astype(je, xp.float64))
                                    ),
                                    ln20,
                                    ...,
                                    je=je,
                                )
                                ln22 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3,
                                    lambda ln22, L: (
                                        (ln22) + (utils._index_flat(xp, L, 2))
                                    ),
                                    ln22,
                                    ...,
                                    ln22=ln22,
                                    L=L,
                                )
                                if True:  # scope
                                    tmp_0_1_2_3_4_5_6: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_ln20_0: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_ln20_0 = [ln20]
                                        tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda ln21, ln20, L, e_ln20_0: fastsum(
                                                xp,
                                                device,
                                                ln21,
                                                ln20,
                                                utils._index_flat(xp, L, 1),
                                                utils._index_flat(xp, L, 0),
                                                e_ln20_0,
                                            ),
                                            tmp_0_1_2_3_4_5_6,
                                            ...,
                                            ln21=ln21,
                                            ln20=ln20,
                                            L=L,
                                            e_ln20_0=e_ln20_0,
                                        )
                                        ln20 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2_3,
                                            lambda e_ln20_0: e_ln20_0[0],
                                            ln20,
                                            ...,
                                            e_ln20_0=e_ln20_0,
                                        )

                                    ln21 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                                        ln21,
                                        ...,
                                        tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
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
                                ln22 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda L: utils._index_flat(xp, L, 2),
                                    ln22,
                                    ...,
                                    L=L,
                                )
                                ln21 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda L: utils._index_flat(xp, L, 1),
                                    ln21,
                                    ...,
                                    L=L,
                                )
                                ln20 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda L: utils._index_flat(xp, L, 0),
                                    ln20,
                                    ...,
                                    L=L,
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
                        tmp_0_1_2_3_4_5_6_7: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_ln20: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_ln20 = [ln20]
                            tmp_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda ln21, ln20, sh_0, sl_0, l_ln20: sum(
                                    xp, device, ln21, ln20, sh_0, sl_0, l_ln20
                                ),
                                tmp_0_1_2_3_4_5_6_7,
                                ...,
                                ln21=ln21,
                                ln20=ln20,
                                sh_0=sh_0,
                                sl_0=sl_0,
                                l_ln20=l_ln20,
                            )
                            ln20 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda l_ln20: l_ln20[0],
                                ln20,
                                ...,
                                l_ln20=l_ln20,
                            )

                        ln21 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda tmp_0_1_2_3_4_5_6_7: tmp_0_1_2_3_4_5_6_7,
                            ln21,
                            ...,
                            tmp_0_1_2_3_4_5_6_7=tmp_0_1_2_3_4_5_6_7,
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
            tmp_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros((), dtype=xp.float64, device=device)
            )
            if True:  # scope
                e_ln21: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_ln21 = [ln21]
                tmp_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ln22, ln21, e_ln21: fasttwosum(
                        xp, device, ln22, ln21, e_ln21
                    ),
                    tmp_0_1_2_3_4_5_6_7_8,
                    ...,
                    ln22=ln22,
                    ln21=ln21,
                    e_ln21=e_ln21,
                )
                ln21 = utils._apply_where_with_out(
                    xp, cond, lambda e_ln21: e_ln21[0], ln21, ..., e_ln21=e_ln21
                )

            ln22 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_4_5_6_7_8: tmp_0_1_2_3_4_5_6_7_8,
                ln22,
                ...,
                tmp_0_1_2_3_4_5_6_7_8=tmp_0_1_2_3_4_5_6_7_8,
            )

        if True:  # scope
            tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_ln20_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_ln20_0_1 = [ln20]
                tmp_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ln21, ln20, e_ln20_0_1: fasttwosum(
                        xp, device, ln21, ln20, e_ln20_0_1
                    ),
                    tmp_0_0_1_2_3,
                    ...,
                    ln21=ln21,
                    ln20=ln20,
                    e_ln20_0_1=e_ln20_0_1,
                )
                ln20 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda e_ln20_0_1: e_ln20_0_1[0],
                    ln20,
                    ...,
                    e_ln20_0_1=e_ln20_0_1,
                )

            ln21 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                ln21,
                ...,
                tmp_0_0_1_2_3=tmp_0_0_1_2_3,
            )

        t_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t_0 = utils._apply_where_with_out(
            xp, cond, lambda ln21: ln21, t_0, ..., ln21=ln21
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t_0: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, t_0))
                        & (xp.full((), 1048575, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                t_0=t_0,
            )
            if xp.any(cond_0_0_1):
                w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                w = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda ln20: ln20, w, ..., ln20=ln20
                )
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda w, t_0: utils._cast_bool(
                            xp,
                            (
                                (
                                    (utils._view_float64_as_uint64(xp, w))
                                    ^ (utils._view_float64_as_uint64(xp, t_0))
                                )
                                >> (xp.full((), 63, dtype=xp.uint64, device=device))
                            )
                            != (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_1,
                        ...,
                        w=w,
                        t_0=t_0,
                    )
                    if True:  # scope
                        cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda cond_0_1_0_1: cond_0_1_0_1,
                            cond_0_1_2_0_1_2_3_4_5,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5):
                            t_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2_3_4_5,
                                lambda t_0: utils._view_uint64_as_float64(
                                    xp,
                                    (utils._view_float64_as_uint64(xp, t_0))
                                    - (xp.full((), 1, dtype=xp.uint64, device=device)),
                                ),
                                t_0,
                                ...,
                                t_0=t_0,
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
                        cond_0_1_2_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda cond_0_1_0_1: ~(cond_0_1_0_1),
                            cond_0_1_2_0_1_2_3_4_5_6,
                            ...,
                            cond_0_1_0_1=cond_0_1_0_1,
                        )
                        if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                            t_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0_1_2_3_4_5_6,
                                lambda t_0: utils._view_uint64_as_float64(
                                    xp,
                                    (utils._view_float64_as_uint64(xp, t_0))
                                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                                ),
                                t_0,
                                ...,
                                t_0=t_0,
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

                ln21 = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda t_0: t_0, ln21, ..., t_0=t_0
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
                lambda ln22, ln21: (ln22) + (ln21),
                out,
                ...,
                ln22=ln22,
                ln21=ln21,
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


def log1p[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded log(1+x) for binary64 values."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log1p_impl(xp, device, x)
    return out


def log1p_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ln1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ln0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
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
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full((), 9178336040581070848, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                ax=ax,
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
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        (),
                                        8736983277098762240,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda ax: utils._cast_bool(
                                        xp,
                                        (ax)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    ax=ax,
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
                                    xp.abs(x),
                                    xp.full(
                                        (),
                                        -0.00000000000000005551115123125783,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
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

                    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x2 = utils._apply_where_with_out(
                        xp, cond_0_1, lambda x: (x) * (x), x2, ..., x=x
                    )
                    if True:  # scope
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        (),
                                        9106278446543142912,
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
                                cond_0_1,
                                lambda cond_0_0: cond_0_0,
                                cond_0_1_2_0,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                ln1 = utils._apply_where_with_out(
                                    xp, cond_0_1_2_0, lambda x: x, ln1, ..., x=x
                                )
                                eps = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: (
                                        (
                                            xp.full(
                                                (),
                                                0.00000000000000000008809142651444724,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (x)
                                    ),
                                    eps,
                                    ...,
                                    x=x,
                                )
                                if True:  # scope
                                    cond_0_1_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            < (
                                                xp.full(
                                                    (),
                                                    9026117451808505856,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0,
                                        ...,
                                        ax=ax,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0: cond_0_1_0,
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_0=cond_0_1_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0):
                                            c: utils.ShapedArray[
                                                tuple[typing.Literal[2]],
                                                Device,
                                                utils.float64,
                                            ]
                                            c = xp.stack(
                                                [
                                                    xp.full(
                                                        (),
                                                        -0.5000000000000516,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.33333333333338494,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                ],
                                                axis=0,
                                            )
                                            ln0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda x2, c, x: (
                                                    (x2)
                                                    * (
                                                        (utils._index_flat(xp, c, 0))
                                                        + (
                                                            (x)
                                                            * (
                                                                utils._index_flat(
                                                                    xp, c, 1
                                                                )
                                                            )
                                                        )
                                                    )
                                                ),
                                                ln0,
                                                ...,
                                                x2=x2,
                                                c=c,
                                                x=x,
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
                                        cond_0_1_2_3_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0: ~(cond_0_1_0),
                                            cond_0_1_2_3_0_1,
                                            ...,
                                            cond_0_1_0=cond_0_1_0,
                                        )
                                        if xp.any(cond_0_1_2_3_0_1):
                                            c_0: utils.ShapedArray[
                                                tuple[typing.Literal[4]],
                                                Device,
                                                utils.float64,
                                            ]
                                            c_0 = xp.stack(
                                                [
                                                    xp.full(
                                                        (),
                                                        -0.49999999999999983,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.3333333333333331,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        -0.2500000124176421,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    xp.full(
                                                        (),
                                                        0.20000001241526807,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                ],
                                                axis=0,
                                            )
                                            ln0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1,
                                                lambda x2, c_0, x: (
                                                    (x2)
                                                    * (
                                                        (
                                                            (
                                                                utils._index_flat(
                                                                    xp, c_0, 0
                                                                )
                                                            )
                                                            + (
                                                                (x)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, c_0, 1
                                                                    )
                                                                )
                                                            )
                                                        )
                                                        + (
                                                            (x2)
                                                            * (
                                                                (
                                                                    utils._index_flat(
                                                                        xp, c_0, 2
                                                                    )
                                                                )
                                                                + (
                                                                    (x)
                                                                    * (
                                                                        utils._index_flat(
                                                                            xp, c_0, 3
                                                                        )
                                                                    )
                                                                )
                                                            )
                                                        )
                                                    )
                                                ),
                                                ln0,
                                                ...,
                                                x2=x2,
                                                c_0=c_0,
                                                x=x,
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
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_0: ~(cond_0_0),
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_0=cond_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                c_0_1: utils.ShapedArray[
                                    tuple[typing.Literal[12]], Device, utils.float64
                                ]
                                c_0_1 = xp.stack(
                                    [
                                        xp.full(
                                            (),
                                            0.3333333333333333,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (), -0.25, dtype=xp.float64, device=device
                                        ),
                                        xp.full(
                                            (),
                                            0.20000000000001175,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.16666666666668725,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.14285714283910433,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.1249999999746985,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.11111112429520291,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.10000001594045592,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.09090414682710687,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.08332796485529335,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.07784130897129093,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            -0.07234720451604476,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                    ],
                                    axis=0,
                                )
                                x3: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                x3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x2, x: (x2) * (x),
                                    x3,
                                    ...,
                                    x2=x2,
                                    x=x,
                                )
                                x4: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                x4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x2: (x2) * (x2),
                                    x4,
                                    ...,
                                    x2=x2,
                                )
                                hx: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                hx = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x: (
                                        (
                                            xp.full(
                                                (),
                                                -0.5,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (x)
                                    ),
                                    hx,
                                    ...,
                                    x=x,
                                )
                                ln1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda hx, x: utils.mul_add_float64(xp, hx, x, x),
                                    ln1,
                                    ...,
                                    hx=hx,
                                    x=x,
                                )
                                ln0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda hx, x, ln1: utils.mul_add_float64(
                                        xp, hx, x, (x) - (ln1)
                                    ),
                                    ln0,
                                    ...,
                                    hx=hx,
                                    x=x,
                                    ln1=ln1,
                                )
                                f: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                f = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda c_0_1, x, x2, x4: (
                                        (
                                            (
                                                (utils._index_flat(xp, c_0_1, 0))
                                                + (
                                                    (x)
                                                    * (utils._index_flat(xp, c_0_1, 1))
                                                )
                                            )
                                            + (
                                                (x2)
                                                * (
                                                    (utils._index_flat(xp, c_0_1, 2))
                                                    + (
                                                        (x)
                                                        * (
                                                            utils._index_flat(
                                                                xp, c_0_1, 3
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (x4)
                                            * (
                                                (
                                                    (
                                                        (
                                                            utils._index_flat(
                                                                xp, c_0_1, 4
                                                            )
                                                        )
                                                        + (
                                                            (x)
                                                            * (
                                                                utils._index_flat(
                                                                    xp, c_0_1, 5
                                                                )
                                                            )
                                                        )
                                                    )
                                                    + (
                                                        (x2)
                                                        * (
                                                            (
                                                                utils._index_flat(
                                                                    xp, c_0_1, 6
                                                                )
                                                            )
                                                            + (
                                                                (x)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, c_0_1, 7
                                                                    )
                                                                )
                                                            )
                                                        )
                                                    )
                                                )
                                                + (
                                                    (x4)
                                                    * (
                                                        (
                                                            (
                                                                utils._index_flat(
                                                                    xp, c_0_1, 8
                                                                )
                                                            )
                                                            + (
                                                                (x)
                                                                * (
                                                                    utils._index_flat(
                                                                        xp, c_0_1, 9
                                                                    )
                                                                )
                                                            )
                                                        )
                                                        + (
                                                            (x2)
                                                            * (
                                                                (
                                                                    utils._index_flat(
                                                                        xp, c_0_1, 10
                                                                    )
                                                                )
                                                                + (
                                                                    (x)
                                                                    * (
                                                                        utils._index_flat(
                                                                            xp,
                                                                            c_0_1,
                                                                            11,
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
                                    f,
                                    ...,
                                    c_0_1=c_0_1,
                                    x=x,
                                    x2=x2,
                                    x4=x4,
                                )
                                ln0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda ln0, x3, f: (ln0) + ((x3) * (f)),
                                    ln0,
                                    ...,
                                    ln0=ln0,
                                    x3=x3,
                                    f=f,
                                )
                                eps = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1,
                                    lambda x3: (
                                        (x3)
                                        * (
                                            xp.full(
                                                (),
                                                0.00000000000000037990444123892075,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    ),
                                    eps,
                                    ...,
                                    x3=x3,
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
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp, cond, lambda cond_0: ~(cond_0), cond_0_1_0_1, ..., cond_0=cond_0
                )
                if xp.any(cond_0_1_0_1):
                    c_0_1_2: utils.ShapedArray[
                        tuple[typing.Literal[6]], Device, utils.float64
                    ]
                    c_0_1_2 = xp.stack(
                        [
                            xp.full(
                                (), -0.5000000000000068, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (), 0.3333333333332143, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (), -0.2499999994364062, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (), 0.20000000456291744, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (),
                                -0.16668167978041729,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (), 0.1428137457240121, dtype=xp.float64, device=device
                            ),
                        ],
                        axis=0,
                    )
                    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda ix: (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (
                                            xp.astype(
                                                utils._view_float64_as_uint64(xp, ix),
                                                xp.int64,
                                            )
                                        )
                                        < (
                                            xp.full(
                                                (),
                                                4845873199050653696,
                                                dtype=xp.int64,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, ix))
                                        < (
                                            xp.full(
                                                (),
                                                13830554455654793216,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_0_0,
                            ...,
                            ix=ix,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_0_0: cond_0_0_0,
                                cond_0_1_2_0_1_2,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                if True:  # scope
                                    tmp: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    if True:  # scope
                                        e_dt: list[
                                            utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ]
                                        ]
                                        e_dt = [dt]
                                        tmp = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda x, e_dt: fasttwosum(
                                                xp,
                                                device,
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                x,
                                                e_dt,
                                            ),
                                            tmp,
                                            ...,
                                            x=x,
                                            e_dt=e_dt,
                                        )
                                        dt = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda e_dt: e_dt[0],
                                            dt,
                                            ...,
                                            e_dt=e_dt,
                                        )

                                    t = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda tmp: tmp,
                                        t,
                                        ...,
                                        tmp=tmp,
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
                            cond_0_1_2_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_0_0: ~(cond_0_0_0),
                                cond_0_1_2_0_1_2_3,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3):
                                if True:  # scope
                                    cond_0_1_0_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2_3,
                                        lambda ix: utils._cast_bool(
                                            xp,
                                            (utils._view_float64_as_uint64(xp, ix))
                                            < (
                                                xp.full(
                                                    (),
                                                    5084563979301289984,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0,
                                        ...,
                                        ix=ix,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda cond_0_1_0_0: cond_0_1_0_0,
                                                cond_0_1_2_3_0_1_2,
                                                ...,
                                                cond_0_1_0_0=cond_0_1_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2):
                                            t = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda x: x,
                                                t,
                                                ...,
                                                x=x,
                                            )
                                            dt = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda: xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                dt,
                                                ...,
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
                                        cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1_2_3 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_0_1_2_3,
                                                lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                                                cond_0_1_2_3_0_1_2_3,
                                                ...,
                                                cond_0_1_0_0=cond_0_1_0_0,
                                            )
                                        )
                                        if xp.any(cond_0_1_2_3_0_1_2_3):
                                            if True:  # scope
                                                cond_0_1_2_0_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_0_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda ix: utils._cast_bool(
                                                        xp,
                                                        (
                                                            utils._view_float64_as_uint64(
                                                                xp, ix
                                                            )
                                                        )
                                                        < (
                                                            xp.full(
                                                                (),
                                                                9218868437227405312,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_0_0,
                                                    ...,
                                                    ix=ix,
                                                )
                                                if True:  # scope
                                                    cond_0_1_2_3_4: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3,
                                                        lambda cond_0_1_2_0_0: (
                                                            cond_0_1_2_0_0
                                                        ),
                                                        cond_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                    )
                                                    if xp.any(cond_0_1_2_3_4):
                                                        t = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda x: x,
                                                            t,
                                                            ...,
                                                            x=x,
                                                        )
                                                        dt = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            ),
                                                            dt,
                                                            ...,
                                                        )

                                                    cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3,
                                                        lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                            (cond_0_1_2_3_0_1_2_3)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_0_1_2_3,
                                                        ...,
                                                        cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                                        r_return=r_return,
                                                    )

                                                if True:  # scope
                                                    cond_0_1_2_3_4_0: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3,
                                                        lambda cond_0_1_2_0_0: (
                                                            ~(cond_0_1_2_0_0)
                                                        ),
                                                        cond_0_1_2_3_4_0,
                                                        ...,
                                                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                    )
                                                    if xp.any(cond_0_1_2_3_4_0):
                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda ax: (
                                                                    utils._cast_bool(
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
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_4_5,
                                                                ...,
                                                                ax=ax,
                                                            )
                                                            if xp.any(cond_0_1_2_3_4_5):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5,
                                                                        lambda x: (
                                                                            (x) + (x)
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                        x=x,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5,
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

                                                                        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5,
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

                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5_0: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda ix: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            utils._view_float64_as_uint64(
                                                                                xp, ix
                                                                            )
                                                                        )
                                                                        == (
                                                                            xp.full(
                                                                                (),
                                                                                9218868437227405312,
                                                                                dtype=xp.uint64,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_4_5_0,
                                                                ...,
                                                                ix=ix,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0
                                                            ):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda x: x,
                                                                        out,
                                                                        ...,
                                                                        x=x,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0,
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

                                                                        cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0,
                                                                            lambda: (
                                                                                xp.full(
                                                                                    (),
                                                                                    False,
                                                                                    dtype=xp.bool,
                                                                                    device=device,
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_0,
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
                                                                lambda ix: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            utils._view_float64_as_uint64(
                                                                                xp, ix
                                                                            )
                                                                        )
                                                                        == (
                                                                            xp.full(
                                                                                (),
                                                                                13830554455654793216,
                                                                                dtype=xp.uint64,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_4_5_0_1,
                                                                ...,
                                                                ix=ix,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0_1
                                                            ):
                                                                if True:  # scope
                                                                    out = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1,
                                                                        lambda: xp.full(
                                                                            (),
                                                                            float(
                                                                                "-inf"
                                                                            ),
                                                                            dtype=xp.float64,
                                                                            device=device,
                                                                        ),
                                                                        out,
                                                                        ...,
                                                                    )
                                                                    if True:  # scope
                                                                        r_return = utils._apply_where_with_out(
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
                                                                            r_return,
                                                                            ...,
                                                                        )
                                                                        if xp.all(
                                                                            r_return
                                                                        ):
                                                                            return out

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
                                                            out = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0,
                                                                lambda: xp.full(
                                                                    (),
                                                                    float("nan"),
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                ),
                                                                out,
                                                                ...,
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

                                                    cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1_2_3,
                                                        lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                            (cond_0_1_2_3_0_1_2_3)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_0_1_2_3,
                                                        ...,
                                                        cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                                        r_return=r_return,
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

                    j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda t: xp.astype(
                            (utils._view_float64_as_uint64(xp, t))
                            - (
                                xp.full(
                                    (),
                                    4604543590893355008,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                            xp.int64,
                        ),
                        j,
                        ...,
                        t=t,
                    )
                    j1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    j1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda j: (
                            ((j) >> (xp.full((), 46, dtype=xp.int64, device=device)))
                            & (xp.full((), 63, dtype=xp.int64, device=device))
                        ),
                        j1,
                        ...,
                        j=j,
                    )
                    je: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    je = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda j: (
                            (j) >> (xp.full((), 52, dtype=xp.int64, device=device))
                        ),
                        je,
                        ...,
                        j=j,
                    )
                    eoff: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    eoff = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda je: xp.astype(
                            (xp.astype(je, xp.uint64))
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                            xp.int64,
                        ),
                        eoff,
                        ...,
                        je=je,
                    )
                    rs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rs = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda j1: utils._index_flat(
                            xp,
                            utils.Constant.eval(xp, device, rf),
                            xp.astype(j1, xp.uint64),
                        ),
                        rs,
                        ...,
                        j1=j1,
                    )
                    if True:  # scope
                        cond_0_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda je: utils._cast_bool(
                                xp,
                                (je)
                                < (xp.full((), 1022, dtype=xp.int64, device=device)),
                            ),
                            cond_0_0_0_1,
                            ...,
                            je=je,
                        )
                        if True:  # scope
                            cond_0_1_2_0_1_2_3_4: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_0_0_1: cond_0_0_0_1,
                                cond_0_1_2_0_1_2_3_4,
                                ...,
                                cond_0_0_0_1=cond_0_0_0_1,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4):
                                rs = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4,
                                    lambda rs, eoff: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, rs))
                                        - (xp.astype(eoff, xp.uint64)),
                                    ),
                                    rs,
                                    ...,
                                    rs=rs,
                                    eoff=eoff,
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
                            cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda cond_0_0_0_1: ~(cond_0_0_0_1),
                                cond_0_1_2_0_1_2_3_4_5,
                                ...,
                                cond_0_0_0_1=cond_0_0_0_1,
                            )
                            if xp.any(cond_0_1_2_0_1_2_3_4_5):
                                rs = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda rs: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, rs))
                                        - (
                                            xp.full(
                                                (),
                                                4598175219545276416,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    rs,
                                    ...,
                                    rs=rs,
                                )
                                sc: utils.ShapedArray[
                                    tuple[typing.Literal[3]], Device, utils.float64
                                ]
                                sc = xp.stack(
                                    [
                                        xp.full(
                                            (), 0.5, dtype=xp.float64, device=device
                                        ),
                                        xp.full(
                                            (), 0.25, dtype=xp.float64, device=device
                                        ),
                                        xp.full(
                                            (), 0.125, dtype=xp.float64, device=device
                                        ),
                                    ],
                                    axis=0,
                                )
                                t = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda t, sc, je: (
                                        (t)
                                        * (
                                            utils._index_flat(
                                                xp,
                                                sc,
                                                xp.astype(
                                                    (je)
                                                    - (
                                                        xp.full(
                                                            (),
                                                            1022,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint64,
                                                ),
                                            )
                                        )
                                    ),
                                    t,
                                    ...,
                                    t=t,
                                    sc=sc,
                                    je=je,
                                )
                                dt = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0_1_2_3_4_5,
                                    lambda dt, sc, je: (
                                        (dt)
                                        * (
                                            utils._index_flat(
                                                xp,
                                                sc,
                                                xp.astype(
                                                    (je)
                                                    - (
                                                        xp.full(
                                                            (),
                                                            1022,
                                                            dtype=xp.int64,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint64,
                                                ),
                                            )
                                        )
                                    ),
                                    dt,
                                    ...,
                                    dt=dt,
                                    sc=sc,
                                    je=je,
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

                    dh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dh = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda rs, t: (rs) * (t), dh, ..., rs=rs, t=t
                    )
                    dl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    dl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda rs, t, dh, dt: (
                            (utils.mul_add_float64(xp, rs, t, -(dh))) + ((rs) * (dt))
                        ),
                        dl,
                        ...,
                        rs=rs,
                        t=t,
                        dh=dh,
                        dt=dt,
                    )
                    xl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    xh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_xl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_xl = [xl]
                            tmp_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda dh, dl, e_xl: fasttwosum(
                                    xp,
                                    device,
                                    (dh)
                                    - (xp.full((), 1, dtype=xp.float64, device=device)),
                                    dl,
                                    e_xl,
                                ),
                                tmp_0,
                                ...,
                                dh=dh,
                                dl=dl,
                                e_xl=e_xl,
                            )
                            xl = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_xl: e_xl[0],
                                xl,
                                ...,
                                e_xl=e_xl,
                            )

                        xh = utils._apply_where_with_out(
                            xp, cond_0_1_0_1, lambda tmp_0: tmp_0, xh, ..., tmp_0=tmp_0
                        )

                    x2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    x2_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda xh: (xh) * (xh), x2_0, ..., xh=xh
                    )
                    xl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda xl, x2_0, c_0_1_2, xh: (
                            (xl)
                            + (
                                (x2_0)
                                * (
                                    (
                                        (utils._index_flat(xp, c_0_1_2, 0))
                                        + ((xh) * (utils._index_flat(xp, c_0_1_2, 1)))
                                    )
                                    + (
                                        (x2_0)
                                        * (
                                            (
                                                (utils._index_flat(xp, c_0_1_2, 2))
                                                + (
                                                    (xh)
                                                    * (
                                                        utils._index_flat(
                                                            xp, c_0_1_2, 3
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (x2_0)
                                                * (
                                                    (utils._index_flat(xp, c_0_1_2, 4))
                                                    + (
                                                        (xh)
                                                        * (
                                                            utils._index_flat(
                                                                xp, c_0_1_2, 5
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
                        xl,
                        ...,
                        xl=xl,
                        x2_0=x2_0,
                        c_0_1_2=c_0_1_2,
                        xh=xh,
                    )
                    L1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    L1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda je: (
                            (
                                xp.full(
                                    (),
                                    0.6931471805601177,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (xp.astype(je, xp.float64))
                        ),
                        L1,
                        ...,
                        je=je,
                    )
                    L0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    L0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda je: (
                            (
                                xp.full(
                                    (),
                                    -0.00000000000017239444525614835,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (xp.astype(je, xp.float64))
                        ),
                        L0,
                        ...,
                        je=je,
                    )
                    ln1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda j1, L1: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp,
                                        utils.Constant.eval(xp, device, lf),
                                        xp.astype(j1, xp.uint64),
                                    ),
                                    1,
                                )
                            )
                            + (L1)
                        ),
                        ln1,
                        ...,
                        j1=j1,
                        L1=L1,
                    )
                    ln0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda j1, L0: (
                            (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp,
                                        utils.Constant.eval(xp, device, lf),
                                        xp.astype(j1, xp.uint64),
                                    ),
                                    0,
                                )
                            )
                            + (L0)
                        ),
                        ln0,
                        ...,
                        j1=j1,
                        L0=L0,
                    )
                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            e_ln0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            e_ln0 = [ln0]
                            tmp_0_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda ln1, ln0, xh, xl, e_ln0: fastsum(
                                    xp, device, ln1, ln0, xh, xl, e_ln0
                                ),
                                tmp_0_0,
                                ...,
                                ln1=ln1,
                                ln0=ln0,
                                xh=xh,
                                xl=xl,
                                e_ln0=e_ln0,
                            )
                            ln0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda e_ln0: e_ln0[0],
                                ln0,
                                ...,
                                e_ln0=e_ln0,
                            )

                        ln1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda tmp_0_0: tmp_0_0,
                            ln1,
                            ...,
                            tmp_0_0=tmp_0_0,
                        )

                    eps = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda: xp.full(
                            (),
                            0.00000000000000000004404571325722362,
                            dtype=xp.float64,
                            device=device,
                        ),
                        eps,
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

        lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond,
            lambda ln1, ln0, eps: (ln1) + ((ln0) - (eps)),
            lb,
            ...,
            ln1=ln1,
            ln0=ln0,
            eps=eps,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ub = utils._apply_where_with_out(
            xp,
            cond,
            lambda ln1, ln0, eps: (ln1) + ((ln0) + (eps)),
            ub,
            ...,
            ln1=ln1,
            ln0=ln0,
            eps=eps,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb, ub: utils._cast_bool(xp, (lb) != (ub)),
                cond_0_0_1,
                ...,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x, lb: as_log1p_refine(xp, device, x, lb),
                        tmp_0_1,
                        ...,
                        x=x,
                        lb=lb,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda tmp_0_1: tmp_0_1,
                            out,
                            ...,
                            tmp_0_1=tmp_0_1,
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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
