# Correctly-rounded cosine function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary64/cos/cos.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

PS: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[4]], utils.Device, utils.uint128]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xC90FDAA22168C234, dtype=xp.uint64, device=device),
                xp.full((), 0xC4C6628B80DBED80, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x14ABBCE625BE52BE, dtype=xp.uint64, device=device),
                xp.full((), 0xABB8E5506CA45B03, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xA335E33BAD570E, dtype=xp.uint64, device=device),
                xp.full((), 0x44C54995BB97635, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x0265A5999D06C4, dtype=xp.uint64, device=device),
            ),
        ],
        axis=0,
    )
)
PC: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[5]], utils.Device, utils.uint128]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x4EF4F326F9177969, dtype=xp.uint64, device=device),
                xp.full((), 0x2B71366CBCF0B096, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x40F07C206D6B0EC, dtype=xp.uint64, device=device),
                xp.full((), 0xD4C9076E3DB78FED, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x155D3C7E3CBEF9, dtype=xp.uint64, device=device),
                xp.full((), 0xEEC6962368FB7C41, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x003C3E845B5510, dtype=xp.uint64, device=device),
            ),
        ],
        axis=0,
    )
)
U1: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[128], typing.Literal[4]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.024541228522912288, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009186849012577878,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9996988186962042, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002985148640379975,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.049067674327418015, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000679610372051828,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9987954562051724, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012291693337075465,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.07356456359966743, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000027784941506273593,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9972904566786902, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009164769537110173,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0980171403295606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001634582362244256,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9951847266721969, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004248691367830441,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1224106751992162, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000028354501489965335,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.99247953459871, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000031093055095428906,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14673047445536175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003726947147046568,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.989176509964781, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004098730993704711,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17096188876030122, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000919199801817591,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9852776423889412, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023155637027900207,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19509032201612828, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007991079068461731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9807852804032304, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018546939997825006,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2191012401568698, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000036513812299150776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9757021300385286, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000025572556081259686,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2429801799032639, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008751431529719663,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.970031253194544, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018365300348428844,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.26671275747489837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000020941222578826688,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9637760657954398, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002646395056122003,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2902846772544624, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001892797870777425,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9569403357322088, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000405538698618757,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.31368174039889146, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014560447299968912,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9495281805930367, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000755441519280433,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.33688985339222005, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004200094003347509,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9415440651830208, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002789637954769834,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.35989503653498817, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000017601687123839282,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9329927988347388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000042041415555384355,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3826834323650898, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010050772696461588,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9238795325112867, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000017645047084336677,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.40524131400498986, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009911140194289988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9142097557035307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003631618252781442,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4275550934302821, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009411189816295473,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9039892931234433, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006609754468748431,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4496113296546066, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004883192423203524,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8932243011955153, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004116123915190891,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.47139673682599764, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006516678136069013,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.881921264348355, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019843248405890562,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.49289819222978404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000010257831676562186,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8700869911087115, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004188851086854997,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5141027441932218, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000045712707523615624,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8577286100002721, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004818344793633662,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5349976198870973, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000053683132708358134,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8448535652497071, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004363136029687964,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5555702330196022, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004709410940561677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8314696123025452, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014073856984728024,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5758081914178453, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000037909495458942734,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8175848131515837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014883149812426772,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5956993044924334, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013438641936579467,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8032075314806449, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003306060980481491,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6152315905806268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002623141776726695,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7883464276266062, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003439699315405971,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6343932841636455, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010420901929280035,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.773010453362737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003256590703364977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6531728429537768, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008569564206002624,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7572088465064846, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019909098777335502,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6715589548470184, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004048903774929669,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7409511253549591, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014708616952297345,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6895405447370669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001588932329480679,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7242470829514669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000029198471334403004,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7071067811865476, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004833646656726457,
                        dtype=xp.float64,
                        device=device,
                    ),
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
                    xp.full((), 0.7242470829514669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000029198471334403004,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6895405447370669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001588932329480679,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7409511253549591, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014708616952297345,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6715589548470184, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004048903774929669,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7572088465064846, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019909098777335502,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6531728429537768, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008569564206002624,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.773010453362737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003256590703364977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6343932841636455, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010420901929280035,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7883464276266062, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003439699315405971,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6152315905806268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002623141776726695,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8032075314806449, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003306060980481491,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5956993044924334, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013438641936579467,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8175848131515837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014883149812426772,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5758081914178453, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000037909495458942734,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8314696123025452, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014073856984728024,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5555702330196022, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004709410940561677,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8448535652497071, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004363136029687964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5349976198870973, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000053683132708358134,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8577286100002721, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004818344793633662,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5141027441932218, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000045712707523615624,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8700869911087115, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004188851086854997,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.49289819222978404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000010257831676562186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.881921264348355, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019843248405890562,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.47139673682599764, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006516678136069013,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8932243011955153, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004116123915190891,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.4496113296546066, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004883192423203524,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9039892931234433, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006609754468748431,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.4275550934302821, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009411189816295473,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9142097557035307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003631618252781442,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.40524131400498986, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009911140194289988,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9238795325112867, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000017645047084336677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.3826834323650898, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010050772696461588,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9329927988347388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000042041415555384355,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.35989503653498817, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000017601687123839282,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9415440651830208, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002789637954769834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.33688985339222005, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004200094003347509,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9495281805930367, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000755441519280433,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.31368174039889146, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014560447299968912,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9569403357322088, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000405538698618757,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2902846772544624, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001892797870777425,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9637760657954398, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002646395056122003,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.26671275747489837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000020941222578826688,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.970031253194544, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018365300348428844,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2429801799032639, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008751431529719663,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9757021300385286, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000025572556081259686,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2191012401568698, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000036513812299150776,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9807852804032304, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018546939997825006,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.19509032201612828, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007991079068461731,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9852776423889412, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023155637027900207,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.17096188876030122, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000919199801817591,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.989176509964781, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004098730993704711,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.14673047445536175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003726947147046568,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.99247953459871, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000031093055095428906,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1224106751992162, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000028354501489965335,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9951847266721969, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004248691367830441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0980171403295606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001634582362244256,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9972904566786902, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009164769537110173,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.07356456359966743, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000027784941506273593,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9987954562051724, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012291693337075465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.049067674327418015, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000679610372051828,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9996988186962042, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002985148640379975,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.024541228522912288, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009186849012577878,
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
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9996988186962042, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002985148640379975,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.024541228522912288, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000009186849012577878,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9987954562051724, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012291693337075465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.049067674327418015, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000679610372051828,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9972904566786902, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009164769537110173,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.07356456359966743, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000027784941506273593,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9951847266721969, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004248691367830441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.0980171403295606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001634582362244256,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.99247953459871, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000031093055095428906,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1224106751992162, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000028354501489965335,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.989176509964781, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004098730993704711,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.14673047445536175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000003726947147046568,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9852776423889412, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023155637027900207,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.17096188876030122, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000919199801817591,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9807852804032304, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018546939997825006,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.19509032201612828, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000007991079068461731,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9757021300385286, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000025572556081259686,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2191012401568698, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000036513812299150776,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.970031253194544, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018365300348428844,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2429801799032639, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008751431529719663,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9637760657954398, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002646395056122003,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.26671275747489837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000020941222578826688,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9569403357322088, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000405538698618757,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2902846772544624, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001892797870777425,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9495281805930367, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000755441519280433,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.31368174039889146, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014560447299968912,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9415440651830208, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002789637954769834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.33688985339222005, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004200094003347509,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9329927988347388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000042041415555384355,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.35989503653498817, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000017601687123839282,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9238795325112867, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000017645047084336677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3826834323650898, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010050772696461588,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9142097557035307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003631618252781442,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.40524131400498986, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009911140194289988,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9039892931234433, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006609754468748431,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4275550934302821, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009411189816295473,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8932243011955153, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004116123915190891,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4496113296546066, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004883192423203524,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.881921264348355, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019843248405890562,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.47139673682599764, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006516678136069013,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8700869911087115, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004188851086854997,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.49289819222978404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010257831676562186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8577286100002721, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004818344793633662,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.5141027441932218, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000045712707523615624,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8448535652497071, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004363136029687964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.5349976198870973, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000053683132708358134,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8314696123025452, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014073856984728024,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.5555702330196022, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004709410940561677,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8175848131515837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014883149812426772,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.5758081914178453, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000037909495458942734,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8032075314806449, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003306060980481491,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.5956993044924334, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013438641936579467,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7883464276266062, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003439699315405971,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.6152315905806268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002623141776726695,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.773010453362737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003256590703364977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.6343932841636455, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010420901929280035,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7572088465064846, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019909098777335502,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.6531728429537768, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008569564206002624,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7409511253549591, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014708616952297345,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.6715589548470184, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004048903774929669,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7242470829514669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000029198471334403004,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.6895405447370669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001588932329480679,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7071067811865476, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004833646656726457,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.7071067811865476, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004833646656726457,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6895405447370669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001588932329480679,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.7242470829514669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000029198471334403004,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6715589548470184, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004048903774929669,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.7409511253549591, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014708616952297345,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6531728429537768, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008569564206002624,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.7572088465064846, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000019909098777335502,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6343932841636455, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010420901929280035,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.773010453362737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003256590703364977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6152315905806268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002623141776726695,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.7883464276266062, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003439699315405971,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5956993044924334, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013438641936579467,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8032075314806449, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003306060980481491,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5758081914178453, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000037909495458942734,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8175848131515837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014883149812426772,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5555702330196022, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004709410940561677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8314696123025452, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000014073856984728024,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5349976198870973, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000053683132708358134,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8448535652497071, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004363136029687964,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5141027441932218, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000045712707523615624,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8577286100002721, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004818344793633662,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.49289819222978404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000010257831676562186,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8700869911087115, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004188851086854997,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.47139673682599764, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006516678136069013,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.881921264348355, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000019843248405890562,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4496113296546066, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004883192423203524,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.8932243011955153, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004116123915190891,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4275550934302821, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009411189816295473,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9039892931234433, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006609754468748431,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.40524131400498986, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009911140194289988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9142097557035307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003631618252781442,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3826834323650898, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010050772696461588,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9238795325112867, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000017645047084336677,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.35989503653498817, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000017601687123839282,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9329927988347388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000042041415555384355,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.33688985339222005, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004200094003347509,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9415440651830208, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002789637954769834,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.31368174039889146, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014560447299968912,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9495281805930367, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000755441519280433,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2902846772544624, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001892797870777425,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9569403357322088, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000405538698618757,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.26671275747489837, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000020941222578826688,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9637760657954398, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002646395056122003,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2429801799032639, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008751431529719663,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.970031253194544, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018365300348428844,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2191012401568698, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000036513812299150776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9757021300385286, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000025572556081259686,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19509032201612828, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007991079068461731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9807852804032304, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018546939997825006,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17096188876030122, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000919199801817591,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9852776423889412, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000023155637027900207,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14673047445536175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003726947147046568,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.989176509964781, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004098730993704711,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1224106751992162, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000028354501489965335,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.99247953459871, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000031093055095428906,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0980171403295606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001634582362244256,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9951847266721969, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004248691367830441,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.07356456359966743, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000027784941506273593,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9972904566786902, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009164769537110173,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.049067674327418015, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000679610372051828,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9987954562051724, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012291693337075465,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.024541228522912288, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009186849012577878,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.9996988186962042, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002985148640379975,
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
U2: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[128], typing.Literal[4]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00019174759731070332, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000001119359730219912,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999999816164293, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004044406916806987,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00038349518757139556, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000025865284466133177,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999999264657179, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000040976445165762006,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005752427637320661, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000015042992273952864,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999998345478677, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002773543428760111,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0007669903187427045, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000004143899556056848,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999997058628822, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007465514769641597,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0009587378455533015, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000443274997686292,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999995404107661, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003288536551445325,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0011504853371138485, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000017247398167388522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999993381915255, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014740486071056625,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0013422327863743383, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000047514692846504566,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999990992051678, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004565129956122113,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0015339801862847657, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000010467712971596958,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999988234517019, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003067881716126108,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0017257275297951264, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000179979138332162,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999985109311378, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005460192883119103,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.001917474809855419, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000973116831274047,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999998161643487, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002518604834205904,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0021092220194156444, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000014014237950993854,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999977755887623, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000053577747821761324,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0023009691514258054, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000017520084659445056,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999973527669782, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003711307390064785,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.002492716198835908, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009065494103337795,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999968931781499, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002201582358206929,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0026844631545959617, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000010544033375962113,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999963968222944, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010224664131394512,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0028762100116559793, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000001283875351473137,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999958636994299, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000948558719061876,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003067956762965976, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000012690279085455925,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999952938095762, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001966806428532219,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003259703401475973, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000040627301618018584,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999946871527541, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000050317089809394365,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0034514499201359944, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000010633053909313758,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999940437289858, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008559878039818628,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003643196311896068, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000003664505562947611,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999933635382952, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026795188825298042,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003834942569706228, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000015193311694351685,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999926465807072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000049736606561458984,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.004026688686516512, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000016195621844578252,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999991892856248, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003978857355189512,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.004218434655276964, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000037607806432777145,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999911023649456, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000030044281937901997,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0044101804689376314, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000015453768612871683,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999902751068289, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000831507742379806,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0046019261204485705, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000026965454565249836,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999894110819284, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000295937535626251,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.004793671602759841, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000011009691462753513,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999885102902757, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000042687289625719894,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0049854169088215106, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000003385483602385284,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999875727319041, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000038001543996690333,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005177162031583651, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000033062020958888796,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999986598406848, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010776477520898826,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005368906963996343, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002807511905936385,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999855873151432, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003497781679400427,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005560651699009674, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000001924503135859936,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999984539456827, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001793637500303546,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005752396229573737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000005500377527213146,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999834548319377, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003492785507060668,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005944140548638634, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000014693828947872935,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999823334405153, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005553475103367759,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.006135884649154475, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000009054525748247493,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999811752826011, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000033568103522895585,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.006327628524071378, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000028930908641286304,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999799803582377, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000012923057759356727,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.006519372166339468, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000010161361649987945,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999787486674688, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018884175886587334,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.006711115568908879, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000034981933321126623,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999774802103399, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003055823728296546,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.006902858724729756, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000035188172334166856,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999761749868976, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002813889038443065,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00709460162675225, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000004410456055913498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999748329971898, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000016074079715076766,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007286344267926522, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002204462340246159,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999734542412659, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000038281436353859365,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007478086641202745, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000003771474296505765,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999720387191767, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005795020367155283,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007669828739531098, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000040534590657969605,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999705864309741, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000029892014955437535,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007861570555861773, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004954730981135466,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999690973767116, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003925131498676209,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008053312083144972, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000010691055028568329,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999675715564438, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019599391878833586,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008245053314330907, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000006971384600449217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999660089702269, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000048171736291137565,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0084367942423698, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000035319791516383735,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999644096181183, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000039351986624151286,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008628534860211886, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004908103008979821,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999627735001769, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001728798989242421,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008820275160807411, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005665514453569473,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999611006164628, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014755276547944313,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009012015137106633, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000013840089531991405,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999593909670375, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000047746645486440834,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00920375478205982, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000012136591693535934,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999576445519639, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003152783686664729,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009395494088617251, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000425195900572951,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999558613713061, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009265035041397317,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009587233049729225, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000012711920470013776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999540414251298, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000007377611041521339,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009778971658346043, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000620709696019498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999521847135018, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000041602236378036795,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009970709907418029, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006807079200365669,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999502912364905, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011820418385973025,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010162447789895515, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008587277976588204,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999483609941654, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003511465746349404,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010354185298728844, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000010418623725400424,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999463939865975, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000020392268763107976,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010545922426868378, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002411104063386565,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999443902138591, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000022110076199625822,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010737659167264492, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008662615695318155,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999423496760239, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008479953148742818,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010929395512867571, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005367518754229206,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999940272373167, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009120333854516053,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011121131456628021, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000018305109349461893,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999381583053646, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013332737758794198,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011312866991496258, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000003887446862337419,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999360074726946, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003952492016786769,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011504602110422715, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000005782191652775988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999933819875236, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000024581425486372508,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011696336806357838, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004347571255197199,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999315955130692, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000013009494358694794,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011888071072252093, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004189518973940274,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999293343862761, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009682068961630918,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.012079804901055957, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000001517843871695532,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999270364949396, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000040761528804220867,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.012271538285719925, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006919790764028317,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999247018391445, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003793108251266801,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.012463271219194511, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004638883111973758,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999223304189765, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000020655764370180044,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.012655003694430242, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000029379918448963504,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999199222345228, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000034578811996864666,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.012846735704377662, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000010677317419704059,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999174772858718, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009141730016981581,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013038467241987333, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005246394490673735,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999149955731135, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004222560466074131,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013230198300209836, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000006153376561797304,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999124770963392, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000063478073380217856,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013421928871995767, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000025984933351350486,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999099218556415, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003924821328737653,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01361365895029574, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000019143660996829865,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999073298511143, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000032447420282797203,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01380538852806039, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000013568556842981468,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999047010828529, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005350624947347424,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013997117598240369, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000026081207045615827,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9999020355509539, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003953343506780932,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014188846153786345, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000010371362086254954,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998993332555154, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019233782887023024,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014380574187649008, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000038037316687668803,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998965941966367, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000018894712291347778,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014572301692779066, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000831725776227412,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998938183744185, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000022636296106754623,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014764028662127246, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006071518942146785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999891005788963, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000027126715363987616,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014955755088644298, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000032050091266595937,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998881564403733, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008807384156569313,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.015147480965280987, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000005616037941837151,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998852703287545, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000023234705680488246,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.015339206284988102, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000844625788654017,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998823474542126, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003547781487240854,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.015530931040716449, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000006649927734112778,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998793878168549, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003176911196348676,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.015722655225416857, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001347375420286018,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998763914167904, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000034402472093316454,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01591437883204018, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000009098143232793742,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998733582541293, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000059311838509919055,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016106101853537287, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000016940827414223089,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999870288328983, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005554587978146216,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016297824282859065, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000008564146101261611,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998671816414644, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000032739589565602276,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016489546112956437, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000005092858145965481,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998640381916877, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000056062003639559056,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016681267336780332, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000231098512690526,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998608579797685, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009392291958669977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016872987947281714, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000016577009703648142,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998576410058239, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002902309985295473,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01706470793741156, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000015858123281399114,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998543872699719, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000040997508124621864,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01725642730012088, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000163342605650194,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998510967723322, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023529288546825147,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.017448146028360693, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005129691244134192,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998477695130259, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000021417337013710923,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.017639864115082057, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002758214393724215,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998444054921752, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005092505637997117,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01783158155323604, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000008778417443834747,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999841004709904, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000007615530286472155,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.018023298335773742, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014725441179642308,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998375671663371, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002844116920136577,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01821501445564629, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000011741210398871885,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999834092861601, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000047649903315396874,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01840672990580482, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000007419553381283316,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998305817958234, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001882514051755112,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01859844467920051, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014844356446204249,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998270339691334, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000025903372213604593,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.018790158768784558, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000006170643476276119,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998234493816616, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004989748039979909,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.018981872167508178, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000561635846526506,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998198280335394, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000025028649944818147,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.019173584868322623, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000016182368312980211,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998161699249004, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005150728884102675,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.019365296864179156, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014563291545426533,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998124750558788, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007271338997172686,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.019557008148029086, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000007851780073497625,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998087434266105, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000051877998082925415,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01974871871282373, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000032628362156532133,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998049750372329, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003635471201616073,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.019940428551514438, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000017334468251694271,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9998011698878843, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002380489848661066,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.020132137657052594, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000006797652205048171,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997973279787047, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005182196962548756,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.020323846022389597, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001420740382027274,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997934493098353, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026265744501269525,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.020515553640476875, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000009931913419085461,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997895338814188, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000043344087891641635,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.020707260504265895, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000008244665862044622,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997855816935992, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000037402954814982855,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02089896660670814, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000007477688653044579,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997815927465217, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011476248840257783,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02109067194075512, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000011620466560424503,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997775670403329, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011821635763382099,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021282376499358387, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000015272555545571069,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999773504575181, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005347024161362458,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021474080275469508, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004540796020768857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997694053512153, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004268117703228901,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02166578326204008, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000011000255111606816,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997652693685865, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003893722923779755,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021857485452021735, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010754774749655017,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997610966274466, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009942217996185247,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.022049186838366135, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000013171301084507434,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997568871279491, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005366000943097804,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02224088741402496, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000022491947884128646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997526408702488, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004578033463301238,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.022432587171949934, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014869404295141763,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997483578545018, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000040934129929003316,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.022624286105092806, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001569017727539126,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997440380808654, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000017970728266525288,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02281598420640535, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008939410779418586,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997396815494987, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003522660544415558,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.023007681468839372, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000007345144017741901,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997352882605617, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003137684269225239,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02319937788534672, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000015683525850811149,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.999730858214216, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001852668695970532,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02339107344887926, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010296851750135518,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997263914106245, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006961062173096628,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.023582768152388894, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000020725672705782766,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997218878499513, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026431756966230512,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.023774461988827558, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000015912493488143557,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997173475323622, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002233774791537826,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.023966154951147213, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004775130940234958,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997127704580239, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003965310689208705,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.024157847032299864, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000017070630703102177,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997081566271049, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000033511367028085517,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.024349538225237534, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000012148277290519903,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9997035060397746, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000024490873565944873,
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
pih: typing.Final[
    utils.Constant[utils.ShapedArray[tuple[()], utils.Device, utils.float64]]
] = utils.Constant(
    lambda xp, device: xp.full(
        (), -0.00019174759848570515, dtype=xp.float64, device=device
    )
)
pil: typing.Final[
    utils.Constant[utils.ShapedArray[tuple[()], utils.Device, utils.float64]]
] = utils.Constant(
    lambda xp, device: xp.full(
        (), -0.000000000000000000007474650873702107, dtype=xp.float64, device=device
    )
)
_T: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[20]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0, dtype=xp.uint64, device=device),
            xp.full((), 2935890503282001226, dtype=xp.uint64, device=device),
            xp.full((), 9154082963658192752, dtype=xp.uint64, device=device),
            xp.full((), 3952090531849364496, dtype=xp.uint64, device=device),
            xp.full((), 9193070505571053912, dtype=xp.uint64, device=device),
            xp.full((), 7910884519577875640, dtype=xp.uint64, device=device),
            xp.full((), 113236205062349959, dtype=xp.uint64, device=device),
            xp.full((), 4577762542105553359, dtype=xp.uint64, device=device),
            xp.full((), 13411875259589513505, dtype=xp.uint64, device=device),
            xp.full((), 4208363204685324176, dtype=xp.uint64, device=device),
            xp.full((), 5648769086999809661, dtype=xp.uint64, device=device),
            xp.full((), 2819561105158720014, dtype=xp.uint64, device=device),
            xp.full((), 14410997638931506691, dtype=xp.uint64, device=device),
            xp.full((), 18143811452576897863, dtype=xp.uint64, device=device),
            xp.full((), 15802462262049030765, dtype=xp.uint64, device=device),
            xp.full((), 15263138777117751947, dtype=xp.uint64, device=device),
            xp.full((), 6722166367014452318, dtype=xp.uint64, device=device),
            xp.full((), 14934444879404901562, dtype=xp.uint64, device=device),
            xp.full((), 11168601535743743810, dtype=xp.uint64, device=device),
            xp.full((), 1549462648408431338, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
)
S1u: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[33]], utils.Device, utils.uint128]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xC8FB2F886EC09F3, dtype=xp.uint64, device=device),
                xp.full((), 0x76A17954B2B7C517, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x1917A6BC29B42BE1, dtype=xp.uint64, device=device),
                xp.full((), 0xD8E72D912977EE71, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x259020DD1CC27444, dtype=xp.uint64, device=device),
                xp.full((), 0xC002A2684781F080, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x31F17078D34C156C, dtype=xp.uint64, device=device),
                xp.full((), 0x9732300393F33614, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x3E33F2F642BE355E, dtype=xp.uint64, device=device),
                xp.full((), 0x90887712E9DC9663, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x4A5018BB567C16A2, dtype=xp.uint64, device=device),
                xp.full((), 0xD725D3B9ED35FBAA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x563E69D6AC7F73F8, dtype=xp.uint64, device=device),
                xp.full((), 0x408FCA9CC277FC1F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x61F78A9ABAA58B46, dtype=xp.uint64, device=device),
                xp.full((), 0x98916152CF7EEE1C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x6D744027857300AD, dtype=xp.uint64, device=device),
                xp.full((), 0x9B165CBA0C171818, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x78AD74E01BD8EC78, dtype=xp.uint64, device=device),
                xp.full((), 0x362474F1A105878F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x839C3CC917FF6CB4, dtype=xp.uint64, device=device),
                xp.full((), 0xBFD79717F2880ABF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x8E39D9CD73464364, dtype=xp.uint64, device=device),
                xp.full((), 0xBBA4CFECBFF54867, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x987FBFE70B81A708, dtype=xp.uint64, device=device),
                xp.full((), 0x19CEC845AC87A5C6, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xA267992848EEB0C0, dtype=xp.uint64, device=device),
                xp.full((), 0x3B5167EE359A234E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xABEB49A46764FD15, dtype=xp.uint64, device=device),
                xp.full((), 0x1BECDA8089C1A94C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xB504F333F9DE6484, dtype=xp.uint64, device=device),
                xp.full((), 0x597D89B3754ABE9F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xBDAEF913557D76F0, dtype=xp.uint64, device=device),
                xp.full((), 0xAC85320F528D6D5D, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xC5E40358A8BA05A7, dtype=xp.uint64, device=device),
                xp.full((), 0x43DA25D99267326B, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xCD9F023F9C3A059E, dtype=xp.uint64, device=device),
                xp.full((), 0x23AF31DB7179A4AA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xD4DB3148750D1819, dtype=xp.uint64, device=device),
                xp.full((), 0xF630E8B6DAC83E69, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xDB941A28CB71EC87, dtype=xp.uint64, device=device),
                xp.full((), 0x2C19B63253DA43FC, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xE1C5978C05ED8691, dtype=xp.uint64, device=device),
                xp.full((), 0xF4E8A8372F8C5810, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xE76BD7A1E63B9786, dtype=xp.uint64, device=device),
                xp.full((), 0x125129529D48A92F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xEC835E79946A3145, dtype=xp.uint64, device=device),
                xp.full((), 0x7E610231AC1D6181, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xF1090827B43725FD, dtype=xp.uint64, device=device),
                xp.full((), 0x67127DB35B287316, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xF4FA0AB6316ED2EC, dtype=xp.uint64, device=device),
                xp.full((), 0x163C5C7F03B718C5, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xF853F7DC9186B952, dtype=xp.uint64, device=device),
                xp.full((), 0xC7ADC6B4988891BB, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFB14BE7FBAE58156, dtype=xp.uint64, device=device),
                xp.full((), 0x2172A361FD2A722F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFD3AABF84528B50B, dtype=xp.uint64, device=device),
                xp.full((), 0xEAE6BD951C1DABBE, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFEC46D1E89292CF0, dtype=xp.uint64, device=device),
                xp.full((), 0x41390EFDC726E9EF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFB10F1BCB6BEF1D, dtype=xp.uint64, device=device),
                xp.full((), 0x421E8EDAAF59453E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
            ),
        ],
        axis=0,
    )
)
S2u: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.uint128]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x3243F655D966C0, dtype=xp.uint64, device=device),
                xp.full((), 0xC3B0ABF2B35A62F8, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x6487EABB991CB6, dtype=xp.uint64, device=device),
                xp.full((), 0x11AD1D7B5620834A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x96CBDB41258434, dtype=xp.uint64, device=device),
                xp.full((), 0xC4A32C4560D01E70, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xC90FC5F66525D2, dtype=xp.uint64, device=device),
                xp.full((), 0x57480F7956B64707, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFB53A8EB3EC385, dtype=xp.uint64, device=device),
                xp.full((), 0x328421CF8014D698, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x12D97822F996BC4, dtype=xp.uint64, device=device),
                xp.full((), 0xF96857B5AA8F6208, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x15FDB4FD35C8CAA, dtype=xp.uint64, device=device),
                xp.full((), 0xD230A30592F25049, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x1921F0FE6700711, dtype=xp.uint64, device=device),
                xp.full((), 0xAB967FE6B7A9B037, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x1C462C078BC41B6, dtype=xp.uint64, device=device),
                xp.full((), 0x7DB6E69AB68F0D10, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x1F6A65F9A2A3C58, dtype=xp.uint64, device=device),
                xp.full((), 0x85CEDE1F0314607B, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x228E9EB5AA3A2D9, dtype=xp.uint64, device=device),
                xp.full((), 0x7C11EBC1B33CAFB5, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x25B2D61CA12E05D, dtype=xp.uint64, device=device),
                xp.full((), 0xC2DD9C015A46E767, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x28D70C0F863326C, dtype=xp.uint64, device=device),
                xp.full((), 0x8E8D6151676AE94D, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x2BFB406F580BC10, dtype=xp.uint64, device=device),
                xp.full((), 0x53205A54588F0AB, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x2F1F731D15898F5, dtype=xp.uint64, device=device),
                xp.full((), 0x556FEBF4862DA970, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x3243A3F9BD8F08C, dtype=xp.uint64, device=device),
                xp.full((), 0xC3C75F41B6CE7AA8, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x3567D2E64F10929, dtype=xp.uint64, device=device),
                xp.full((), 0xAD8A2D0C1A9E3A8C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x388BFFC3C915B22, dtype=xp.uint64, device=device),
                xp.full((), 0x80C1C97A65CF2291, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x3BB02A732ABA3F0, dtype=xp.uint64, device=device),
                xp.full((), 0xA8493BF9C07F7765, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x3ED452D5732F950, dtype=xp.uint64, device=device),
                xp.full((), 0x6B5E1380C7E6BDDB, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x41F878CBA1BDC60, dtype=xp.uint64, device=device),
                xp.full((), 0xBFEBA221FB9D05BE, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x451C9C36B5C4CC3, dtype=xp.uint64, device=device),
                xp.full((), 0xED3C01C030008BB, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x4840BCF7AEBDBBA, dtype=xp.uint64, device=device),
                xp.full((), 0xE97857207BC589DA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x4B64DAEF8C3BF4D, dtype=xp.uint64, device=device),
                xp.full((), 0xAFC8F71B8EB233EE, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x4E88F5FF4DEE562, dtype=xp.uint64, device=device),
                xp.full((), 0x2617B65F5A2A8F5A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x51AD0E07F3A06DF, dtype=xp.uint64, device=device),
                xp.full((), 0xF9F89FB65BE2A455, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x54D122EA7D3BACF, dtype=xp.uint64, device=device),
                xp.full((), 0x356EF187634A531D, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x57F53487EAC8977, dtype=xp.uint64, device=device),
                xp.full((), 0x9FAB71E43D71E2B7, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x5B1942C13C6FF80, dtype=xp.uint64, device=device),
                xp.full((), 0xA9F1C1238FD05D5, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x5E3D4D77727C10D, dtype=xp.uint64, device=device),
                xp.full((), 0x8CA56CD8D54B97F0, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x6161548B8D59CE2, dtype=xp.uint64, device=device),
                xp.full((), 0xA58993A76B3F4FFE, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x648557DE8D99F7E, dtype=xp.uint64, device=device),
                xp.full((), 0x4E29CF6E5FED0679, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x67A9575173F263A, dtype=xp.uint64, device=device),
                xp.full((), 0xF1FC3EDB7A0F1757, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x6ACD52C5413F26D, dtype=xp.uint64, device=device),
                xp.full((), 0x51B86C83422CBAB4, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x6DF14A1AF683C83, dtype=xp.uint64, device=device),
                xp.full((), 0x4E68E062EB177E2D, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x71153D3394EC722, dtype=xp.uint64, device=device),
                xp.full((), 0x9C28010F1C93A252, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x74392BF01DCF247, dtype=xp.uint64, device=device),
                xp.full((), 0x5BCB8FD41CB1096F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x775D163192ACE62, dtype=xp.uint64, device=device),
                xp.full((), 0x9AC20C033D7F5CC3, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x7A80FBD8F532F78, dtype=xp.uint64, device=device),
                xp.full((), 0xB8654AA824578975, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x7DA4DCC7473C03F, dtype=xp.uint64, device=device),
                xp.full((), 0xB00590E675E4E556, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x80C8B8DD8AD153D, dtype=xp.uint64, device=device),
                xp.full((), 0x46F0804DAE5F13BA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x83EC8FFCC22BFE5, dtype=xp.uint64, device=device),
                xp.full((), 0x1DB725856FF8C284, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x87106205EFB61B6, dtype=xp.uint64, device=device),
                xp.full((), 0xA3F67AD05A5BE69E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x8A342EDA160BF5A, dtype=xp.uint64, device=device),
                xp.full((), 0xEDE5B1068D174BEA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x8D57F65A37FD3C2, dtype=xp.uint64, device=device),
                xp.full((), 0x6AED92D34C17DF54, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x907BB867588E342, dtype=xp.uint64, device=device),
                xp.full((), 0x7C8C5732D89E910B, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x939F74E27AF8EB2, dtype=xp.uint64, device=device),
                xp.full((), 0xECC93966728E412D, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x96C32BACA2AE68B, dtype=xp.uint64, device=device),
                xp.full((), 0x437B2DD49D5FCA3C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x99E6DCA6D357DFF, dtype=xp.uint64, device=device),
                xp.full((), 0xF9A60C93317892C4, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x9D0A87B210D7E1F, dtype=xp.uint64, device=device),
                xp.full((), 0x8A318BA775FD7B04, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xA02E2CAF5F4B8EF, dtype=xp.uint64, device=device),
                xp.full((), 0x5F3D645E787B94F2, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xA351CB7FC30BC88, dtype=xp.uint64, device=device),
                xp.full((), 0x9B56007D16D4AD5A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xA675640440AE634, dtype=xp.uint64, device=device),
                xp.full((), 0xBDCD0D6BB4B9CD3E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xA998F61DDD0758A, dtype=xp.uint64, device=device),
                xp.full((), 0x217954ED6093C44C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xACBC81AD9D29F88, dtype=xp.uint64, device=device),
                xp.full((), 0x55213C653BFB79B7, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xAFE00694866A1B4, dtype=xp.uint64, device=device),
                xp.full((), 0x4CD34D2751C2E1DA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xB30384B39E5D534, dtype=xp.uint64, device=device),
                xp.full((), 0x6B7029D39EFD7682, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xB626FBEBEADC1EC, dtype=xp.uint64, device=device),
                xp.full((), 0x63A95642F565102F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xB94A6C1E7203198, dtype=xp.uint64, device=device),
                xp.full((), 0xEFB8391D83D6DA18, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xBC6DD52C3A342EB, dtype=xp.uint64, device=device),
                xp.full((), 0x5F10BFCA3D646401, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xBF9136F64A17CA4, dtype=xp.uint64, device=device),
                xp.full((), 0xF9530F050886D756, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xC2B4915DA89E0B2, dtype=xp.uint64, device=device),
                xp.full((), 0x35BFAC0F965612E2, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xC5D7E4435CFFF45, dtype=xp.uint64, device=device),
                xp.full((), 0xC6718C1DFD2AA612, dtype=xp.uint64, device=device),
            ),
        ],
        axis=0,
    )
)
C2u: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.uint128]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFFB10B0D19F76, dtype=xp.uint64, device=device),
                xp.full((), 0x491A703231E0A12E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFEC42C3773235, dtype=xp.uint64, device=device),
                xp.full((), 0xEC9E2E75CB525F2C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFD3963882D553, dtype=xp.uint64, device=device),
                xp.full((), 0x6276B75B91DE105E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFFB10B10E80E95, dtype=xp.uint64, device=device),
                xp.full((), 0x3031437D7ECCB9DF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFF84A14DFBCC6A, dtype=xp.uint64, device=device),
                xp.full((), 0x858425D8B397DEE6, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFF4E58F17465DE, dtype=xp.uint64, device=device),
                xp.full((), 0x177338053FD93920, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFF0E31FD699A85, dtype=xp.uint64, device=device),
                xp.full((), 0x3A11D60588D8B96E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFEC42C7454926B, dtype=xp.uint64, device=device),
                xp.full((), 0x38E310779EDFEC68, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFE7048590FDDF8, dtype=xp.uint64, device=device),
                xp.full((), 0xEDD8E1034213F22B, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFE1285AED775D8, dtype=xp.uint64, device=device),
                xp.full((), 0x96F351EFC65556CF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFDAAE47948BAD5, dtype=xp.uint64, device=device),
                xp.full((), 0xEA80AEDD6A19710F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFD3964BC6275BA, dtype=xp.uint64, device=device),
                xp.full((), 0x69FFF9AE0DEDB047, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFCBE067C84D725, dtype=xp.uint64, device=device),
                xp.full((), 0xF3A703B987ECA44A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFC38C9BE717763, dtype=xp.uint64, device=device),
                xp.full((), 0x928DB07A0E70BA36, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFBA9AE874B563A, dtype=xp.uint64, device=device),
                xp.full((), 0x8D800BED6653DCBA, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFB10B4DC96DABB, dtype=xp.uint64, device=device),
                xp.full((), 0xB47903F7A19F8EE2, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFFA6DDCC439D30A, dtype=xp.uint64, device=device),
                xp.full((), 0xECC7B9244A48EB19, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF9C126447B7424, dtype=xp.uint64, device=device),
                xp.full((), 0xFBE18032D0016082, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF90A91640459A1, dtype=xp.uint64, device=device),
                xp.full((), 0x90E2D2EAF6DA4D1E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF84A1E29DE8571, dtype=xp.uint64, device=device),
                xp.full((), 0x8CC193C5D508E13F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF77FCC9D755F99, dtype=xp.uint64, device=device),
                xp.full((), 0x89332D07A713477E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF6AB9CC695B5E8, dtype=xp.uint64, device=device),
                xp.full((), 0x9E4938F661AA140C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF5CD8EAD6DBBAB, dtype=xp.uint64, device=device),
                xp.full((), 0x66C785E86DFBB75F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF4E5A25A8D095B, dtype=xp.uint64, device=device),
                xp.full((), 0x43366DF666FD54FF, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF3F3D7D6E49C49, dtype=xp.uint64, device=device),
                xp.full((), 0xDBB49F29FA872A83, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF2F82F2BC6D648, dtype=xp.uint64, device=device),
                xp.full((), 0xE08B96133ECCE0BD, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF1F2A862E77D4E, dtype=xp.uint64, device=device),
                xp.full((), 0x98A31BCDA3DEF20, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFF0E343865BBB13, dtype=xp.uint64, device=device),
                xp.full((), 0x5428ED0647C9E5D1, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFEFCA00A09A1CB3, dtype=xp.uint64, device=device),
                xp.full((), 0x807B6E7A4A723DAE, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFEEA6DFBC7A9242, dtype=xp.uint64, device=device),
                xp.full((), 0xCCF344C647917821, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFED79E0E5366E63, dtype=xp.uint64, device=device),
                xp.full((), 0xF0F7CB05BDE024F1, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFEC4304266865D9, dtype=xp.uint64, device=device),
                xp.full((), 0x5657552366961732, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFEB02498C0C8F12, dtype=xp.uint64, device=device),
                xp.full((), 0x9195E99FBCA2F10A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE9B7B1228061B6, dtype=xp.uint64, device=device),
                xp.full((), 0x191DF31AAA6F7F45, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE8633AF682B627, dtype=xp.uint64, device=device),
                xp.full((), 0x3B57790BF77B6B2D, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE704E71533C508, dtype=xp.uint64, device=device),
                xp.full((), 0x53AA9423BB0ADC21, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE59CB58C1526B9, dtype=xp.uint64, device=device),
                xp.full((), 0x3E71F7D99688082A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE42AA66909D2D2, dtype=xp.uint64, device=device),
                xp.full((), 0xBE28FBEC7CFB8A6, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE2AEB9BA561F99, dtype=xp.uint64, device=device),
                xp.full((), 0xF1ED54343FE7BE24, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFE128EF8E9FC17A, dtype=xp.uint64, device=device),
                xp.full((), 0x7D209F32D42D864E, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFDF9947F4EDCA6F, dtype=xp.uint64, device=device),
                xp.full((), 0x8E6EE05573D420, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFDDFFC2FCA8A970, dtype=xp.uint64, device=device),
                xp.full((), 0x44BD28B8D85B530A, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFDC5C60B59A29DC, dtype=xp.uint64, device=device),
                xp.full((), 0x75A8951FC304B914, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFDAAF212FED72DB, dtype=xp.uint64, device=device),
                xp.full((), 0x4FD8F038449EC436, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFD8F8047C2F06BE, dtype=xp.uint64, device=device),
                xp.full((), 0x8C9611F0B1D8F023, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFD7370AAB4CC25E, dtype=xp.uint64, device=device),
                xp.full((), 0x8D3CD437DC7FA9D2, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFD56C33CE95DC73, dtype=xp.uint64, device=device),
                xp.full((), 0x45BD035EDB0A65F5, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFD3977FF7BAE4E9, dtype=xp.uint64, device=device),
                xp.full((), 0x664649B4D541B9C5, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFD1B8EF38CDC433, dtype=xp.uint64, device=device),
                xp.full((), 0xC42AAC754BEDCFDE, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFCFD081A441BA99, dtype=xp.uint64, device=device),
                xp.full((), 0x1FD552BF146B4A6, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFCDDE374CEB5F7D, dtype=xp.uint64, device=device),
                xp.full((), 0x76F487BB853A6989, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFCBE2104600A0A9, dtype=xp.uint64, device=device),
                xp.full((), 0x5595CA3F421AE09C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFC9DC0CA318C18B, dtype=xp.uint64, device=device),
                xp.full((), 0x11B369083A7A62E5, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFC7CC2C782C5A76, dtype=xp.uint64, device=device),
                xp.full((), 0x5C2A6019679E41F, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFC5B26FD99557DD, dtype=xp.uint64, device=device),
                xp.full((), 0x579207CFE424DCB7, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFC38ED6DC0EF98B, dtype=xp.uint64, device=device),
                xp.full((), 0x1C676208AA3BE545, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFC1616194B5D1D3, dtype=xp.uint64, device=device),
                xp.full((), 0xBC8D54E81D94F831, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFBF2A101907C4C5, dtype=xp.uint64, device=device),
                xp.full((), 0x965827F33D906C7C, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFBCE8E27EE40754, dtype=xp.uint64, device=device),
                xp.full((), 0xE0AA07FCB29EEF39, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFBA9DD8DC8B1E83, dtype=xp.uint64, device=device),
                xp.full((), 0xCCFED60A91097C48, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFB848F3489EDE86, dtype=xp.uint64, device=device),
                xp.full((), 0xE907D9A298AB1FEB, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFB5EA31DA2269E5, dtype=xp.uint64, device=device),
                xp.full((), 0xBFDFCE09AEA7AC02, dtype=xp.uint64, device=device),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0xFFB38194A87A3097, dtype=xp.uint64, device=device),
                xp.full((), 0xBADFE70A1EF51116, dtype=xp.uint64, device=device),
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


def mhUU[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    a: utils.ShapedArray[Shape, Device, utils.uint128],
    b: utils.ShapedArray[Shape, Device, utils.uint128],
) -> utils.ShapedArray[Shape, Device, utils.uint128]:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    ah: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ah = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            a,
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    al: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    al = utils.uint128_as_uint64(xp, a)
    bh: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    bh = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            b,
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    bl: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    bl = utils.uint128_as_uint64(xp, b)
    ahbh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    ahbh = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, ah), utils.uint128_from_uint64(xp, bh)
    )
    ahbl: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    ahbl = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, ah), utils.uint128_from_uint64(xp, bl)
    )
    albh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    albh = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, al), utils.uint128_from_uint64(xp, bh)
    )
    ahbh = utils.uint128_add(
        xp,
        ahbh,
        utils.uint128_add(
            xp,
            utils.uint128_shift_right(
                xp,
                ahbl,
                utils.uint128_from_high_low(
                    xp,
                    xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
                ),
            ),
            utils.uint128_shift_right(
                xp,
                albh,
                utils.uint128_from_high_low(
                    xp,
                    xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
                ),
            ),
        ),
    )
    if True:  # scope
        out = ahbh
        return out

    return out


def evalPS[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    u: utils.ShapedArray[Shape, Device, utils.uint128],
    u2: utils.ShapedArray[Shape, Device, utils.uint128],
    u2h: utils.ShapedArray[Shape, Device, utils.uint128],
    u4: utils.ShapedArray[Shape, Device, utils.uint128],
) -> utils.ShapedArray[Shape, Device, utils.uint128]:
    u = xp.asarray(u, copy=True)
    u2 = xp.asarray(u2, copy=True)
    u2h = xp.asarray(u2h, copy=True)
    u4 = xp.asarray(u4, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    s: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    sh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    sh = utils.uint128_subtract(
        xp,
        utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PS), 2),
        utils.uint128_multiply(
            xp,
            utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PS), 3),
            u2h,
        ),
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp = mhUU(xp, device, sh, u4)
        sh = tmp

    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0 = mhUU(
            xp,
            device,
            utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PS), 1),
            u2,
        )
        s = tmp_0

    s = utils.uint128_subtract(
        xp, utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PS), 0), s
    )
    s = utils.uint128_add(xp, s, sh)
    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_1 = mhUU(xp, device, s, u)
        if True:  # scope
            out = tmp_0_1
            return out

    return out


def evalPC[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    u2: utils.ShapedArray[Shape, Device, utils.uint128],
    u2h: utils.ShapedArray[Shape, Device, utils.uint128],
    u4: utils.ShapedArray[Shape, Device, utils.uint128],
) -> utils.ShapedArray[Shape, Device, utils.uint128]:
    u2 = xp.asarray(u2, copy=True)
    u2h = xp.asarray(u2h, copy=True)
    u4 = xp.asarray(u4, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    sh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    sh = utils.uint128_subtract(
        xp,
        utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PC), 3),
        utils.uint128_multiply(
            xp,
            u2h,
            utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PC), 4),
        ),
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp = utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PC), 2)
        tmp_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0 = mhUU(xp, device, sh, u2)
        sh = utils.uint128_subtract(xp, tmp, tmp_0)

    s: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_1 = mhUU(
            xp,
            device,
            utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PC), 1),
            u2,
        )
        s = tmp_0_1

    s = utils.uint128_subtract(
        xp, utils._index_flat_uint128(xp, utils.Constant.eval(xp, device, PC), 0), s
    )
    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_0 = s
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_1_2 = mhUU(xp, device, sh, u4)
        if True:  # scope
            out = utils.uint128_add(xp, tmp_0_0, tmp_0_1_2)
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
    ahhh = (xh) * (ch)
    l[0] = (((xh) * (cl)) + ((xl) * (ch))) + (
        utils.mul_add_float64(xp, xh, ch, -(ahhh))
    )
    if True:  # scope
        out = ahhh
        return out

    return out


def reduce_large_acc[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    r: list[utils.ShapedArray[Shape, Device, utils.uint128]],
    neg: list[utils.ShapedArray[Shape, Device, utils.int32]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.uint64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (utils._view_float64_as_uint64(xp, t))
        >> (xp.full((), 52, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m = (xp.full((), 4503599627370496, dtype=xp.uint64, device=device)) | (
        (utils._view_float64_as_uint64(xp, t))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = (xp.full((), -1, dtype=xp.int32, device=device)) + (
        ((e) - (xp.full((), 947, dtype=xp.int32, device=device)))
        // (xp.full((), 64, dtype=xp.int32, device=device))
    )
    f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    f = ((e) - (xp.full((), 1011, dtype=xp.int32, device=device))) & (
        xp.full((), 63, dtype=xp.int32, device=device)
    )
    V0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    V0 = xp.where(
        utils._cast_bool(xp, (i) >= (xp.full((), 0, dtype=xp.int32, device=device))),
        utils._index_flat(
            xp, utils.Constant.eval(xp, device, _T), xp.astype(i, xp.uint64)
        ),
        xp.full((), 0, dtype=xp.uint64, device=device),
    )
    V1: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    V1 = utils._index_flat(
        xp,
        utils.Constant.eval(xp, device, _T),
        xp.astype((i) + (xp.full((), 1, dtype=xp.int32, device=device)), xp.uint64),
    )
    V2: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    V2 = utils._index_flat(
        xp,
        utils.Constant.eval(xp, device, _T),
        xp.astype((i) + (xp.full((), 2, dtype=xp.int32, device=device)), xp.uint64),
    )
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (f) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            V0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda V0, f, V1: (
                    ((V0) << (xp.astype(f, xp.uint64)))
                    | (
                        (V1)
                        >> (
                            xp.astype(
                                (xp.full((), 64, dtype=xp.int32, device=device)) - (f),
                                xp.uint64,
                            )
                        )
                    )
                ),
                V0,
                ...,
                V0=V0,
                f=f,
                V1=V1,
            )
            V1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda V1, f, V2: (
                    ((V1) << (xp.astype(f, xp.uint64)))
                    | (
                        (V2)
                        >> (
                            xp.astype(
                                (xp.full((), 64, dtype=xp.int32, device=device)) - (f),
                                xp.uint64,
                            )
                        )
                    )
                ),
                V1,
                ...,
                V1=V1,
                f=f,
                V2=V2,
            )
            V2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda V2, f, i: (
                    ((V2) << (xp.astype(f, xp.uint64)))
                    | (
                        (
                            utils._index_flat(
                                xp,
                                utils.Constant.eval(xp, device, _T),
                                xp.astype(
                                    (i)
                                    + (xp.full((), 3, dtype=xp.int32, device=device)),
                                    xp.uint64,
                                ),
                            )
                        )
                        >> (
                            xp.astype(
                                (xp.full((), 64, dtype=xp.int32, device=device)) - (f),
                                xp.uint64,
                            )
                        )
                    )
                ),
                V2,
                ...,
                V2=V2,
                f=f,
                i=i,
            )

    u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    u = utils.uint128_bitwise_or(
        xp,
        utils.uint128_from_uint64(xp, V1),
        utils.uint128_shift_left(
            xp,
            utils.uint128_from_uint64(xp, V0),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    u = utils.uint128_multiply(xp, utils.uint128_from_uint64(xp, m), u)
    v: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    v = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, m), utils.uint128_from_uint64(xp, V2)
    )
    u = utils.uint128_add(
        xp,
        u,
        utils.uint128_shift_right(
            xp,
            v,
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    k: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    k = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            u,
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000073, dtype=xp.uint64, device=device),
            ),
        ),
    )
    mask: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    mask = utils.uint128_from_high_low(
        xp,
        xp.full((), 0x07FFFFFFFFFFFF, dtype=xp.uint64, device=device),
        xp.full((), 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
    )
    u = utils.uint128_bitwise_and(xp, u, mask)
    neg[0] = utils.uint128_as_int32(
        xp,
        utils.uint128_shift_right(
            xp,
            u,
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000072, dtype=xp.uint64, device=device),
            ),
        ),
    )
    if True:  # scope
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._cast_bool(
            xp, (neg[0]) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond_0):
            k = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda k: (
                    ((k) + (xp.full((), 1, dtype=xp.uint64, device=device)))
                    & (xp.full((), 8191, dtype=xp.uint64, device=device))
                ),
                k,
                ...,
                k=k,
            )
            u = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda mask, u: utils.uint128_subtract(
                    xp,
                    utils.uint128_add(
                        xp,
                        mask,
                        utils.uint128_from_high_low(
                            xp,
                            xp.full(
                                (), 0x00000000000000, dtype=xp.uint64, device=device
                            ),
                            xp.full(
                                (), 0x00000000000001, dtype=xp.uint64, device=device
                            ),
                        ),
                    ),
                    u,
                ),
                u,
                ...,
                mask=mask,
                u=u,
            )

    r[0] = u
    if True:  # scope
        out = k
        return out

    return out


def u128_tod[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    r: utils.ShapedArray[Shape, Device, utils.uint128],
    s: utils.ShapedArray[Shape, Device, utils.int32],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    r = xp.asarray(r, copy=True)
    s = xp.asarray(s, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    sh = xp.astype(
        xp.astype(
            utils.count_leading_zeros_uint64(
                xp,
                utils.uint128_as_uint64(
                    xp,
                    utils.uint128_shift_right(
                        xp,
                        r,
                        utils.uint128_from_high_low(
                            xp,
                            xp.full(
                                (), 0x00000000000000, dtype=xp.uint64, device=device
                            ),
                            xp.full(
                                (), 0x00000000000040, dtype=xp.uint64, device=device
                            ),
                        ),
                    ),
                ),
            ),
            xp.int32,
        ),
        xp.uint64,
    )
    h: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    h = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            r,
            utils.uint128_from_uint64(
                xp, (xp.full((), 75, dtype=xp.uint64, device=device)) - (sh)
            ),
        ),
    )
    rbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    rbit = utils.uint128_as_int32(
        xp,
        utils.uint128_bitwise_and(
            xp,
            utils.uint128_shift_right(
                xp,
                r,
                utils.uint128_from_uint64(
                    xp, (xp.full((), 74, dtype=xp.uint64, device=device)) - (sh)
                ),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000001, dtype=xp.uint64, device=device),
            ),
        ),
    )
    Sgn: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    Sgn = xp.stack(
        [
            xp.full(
                (), 0.00000000000000011102230246251565, dtype=xp.float64, device=device
            ),
            xp.full(
                (), -0.00000000000000011102230246251565, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = utils._index_flat(xp, Sgn, xp.astype(s, xp.uint64))
    v = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, v))
        - ((sh) << (xp.full((), 52, dtype=xp.uint64, device=device))),
    )
    Low: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    Low = xp.stack(
        [
            xp.full((), 0.375, dtype=xp.float64, device=device),
            xp.full((), 0.75, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    a = (xp.astype(h, xp.float64)) * (v)
    b: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    b = (utils._index_flat(xp, Low, xp.astype(rbit, xp.uint64))) * (v)
    if True:  # scope
        out = (a) + (b)
        return out

    return out


def exceptions[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    ret: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    ret = xp.asarray(ret, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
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
                    == (
                        xp.full(
                            (),
                            0.0000001788139343261721,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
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
                        lambda: xp.full(
                            (), 0.999999999999984, dtype=xp.float64, device=device
                        ),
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
                    == (
                        xp.full(
                            (),
                            0.00000035762786865234566,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda: xp.full(
                            (), 0.999999999999936, dtype=xp.float64, device=device
                        ),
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
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    == (
                        xp.full(
                            (),
                            0.0000007152557373047027,
                            dtype=xp.float64,
                            device=device,
                        )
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
                        lambda: xp.full(
                            (), 0.9999999999997442, dtype=xp.float64, device=device
                        ),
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

        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    == (
                        xp.full(
                            (),
                            0.0000010728836059570827,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda: xp.full(
                            (), 0.9999999999994245, dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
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


def cos_large_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    neg: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        if True:  # scope
            r_r: list[utils.ShapedArray[Shape, Device, utils.uint128]]
            r_r = [r]
            neg_neg: list[utils.ShapedArray[Shape, Device, utils.int32]]
            neg_neg = [neg]
            tmp = reduce_large_acc(xp, device, r_r, neg_neg, x)
            r = r_r[0]
            neg = neg_neg[0]

        k = tmp

    r = utils.uint128_shift_left(
        xp,
        r,
        utils.uint128_from_high_low(
            xp,
            xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
            xp.full((), 0x00000000000003, dtype=xp.uint64, device=device),
        ),
    )
    u2: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0 = mhUU(xp, device, r, r)
        u2 = tmp_0

    u4: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_1 = mhUU(xp, device, u2, u2)
        u4 = tmp_0_1

    u2h: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    u2h = utils.uint128_shift_right(
        xp,
        u2,
        utils.uint128_from_high_low(
            xp,
            xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
            xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
        ),
    )
    sbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    sbit = xp.astype(
        ((k) >> (xp.full((), 12, dtype=xp.uint64, device=device)))
        & (xp.full((), 1, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i1 = xp.astype(
        ((k) >> (xp.full((), 6, dtype=xp.uint64, device=device)))
        & (xp.full((), 63, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i2 = xp.astype((k) & (xp.full((), 63, dtype=xp.uint64, device=device)), xp.int32)
    s1u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    c1u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    t: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    s1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    s1 = utils.uint128_where(
        xp,
        utils._cast_bool(xp, (i1) <= (xp.full((), 32, dtype=xp.int32, device=device))),
        utils._index_flat_uint128(
            xp, utils.Constant.eval(xp, device, S1u), xp.astype(i1, xp.uint64)
        ),
        utils._index_flat_uint128(
            xp,
            utils.Constant.eval(xp, device, S1u),
            xp.astype(
                (xp.full((), 64, dtype=xp.int32, device=device)) - (i1), xp.uint64
            ),
        ),
    )
    c1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    c1 = utils.uint128_where(
        xp,
        utils._cast_bool(xp, (i1) <= (xp.full((), 32, dtype=xp.int32, device=device))),
        utils._index_flat_uint128(
            xp,
            utils.Constant.eval(xp, device, S1u),
            xp.astype(
                (xp.full((), 32, dtype=xp.int32, device=device)) - (i1), xp.uint64
            ),
        ),
        utils._index_flat_uint128(
            xp,
            utils.Constant.eval(xp, device, S1u),
            xp.astype(
                (i1) - (xp.full((), 32, dtype=xp.int32, device=device)), xp.uint64
            ),
        ),
    )
    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_0 = mhUU(
            xp,
            device,
            s1,
            utils._index_flat_uint128(
                xp, utils.Constant.eval(xp, device, C2u), xp.astype(i2, xp.uint64)
            ),
        )
        s1u = tmp_0_0

    if True:  # scope
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_1_2 = mhUU(
            xp,
            device,
            c1,
            utils._index_flat_uint128(
                xp, utils.Constant.eval(xp, device, S2u), xp.astype(i2, xp.uint64)
            ),
        )
        t = tmp_0_1_2

    s1u = utils.uint128_where(
        xp,
        utils._cast_bool(xp, (i1) < (xp.full((), 32, dtype=xp.int32, device=device))),
        utils.uint128_add(xp, s1u, t),
        utils.uint128_subtract(xp, s1u, t),
    )
    if True:  # scope
        tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
            xp, device
        )
        tmp_0_0_1 = mhUU(
            xp,
            device,
            c1,
            utils._index_flat_uint128(
                xp, utils.Constant.eval(xp, device, C2u), xp.astype(i2, xp.uint64)
            ),
        )
        c1u = tmp_0_0_1

    if True:  # scope
        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.uint128] = (
            utils.uint128_zero(xp, device)
        )
        tmp_0_1_2_3 = mhUU(
            xp,
            device,
            s1,
            utils._index_flat_uint128(
                xp, utils.Constant.eval(xp, device, S2u), xp.astype(i2, xp.uint64)
            ),
        )
        t = tmp_0_1_2_3

    c1u = utils.uint128_where(
        xp,
        utils._cast_bool(xp, (i1) < (xp.full((), 32, dtype=xp.int32, device=device))),
        utils.uint128_subtract(xp, c1u, t),
        utils.uint128_add(xp, c1u, t),
    )
    Sr: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    if True:  # scope
        tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.uint128] = (
            utils.uint128_zero(xp, device)
        )
        tmp_0_0_1_2 = evalPS(xp, device, r, u2, u2h, u4)
        Sr = tmp_0_0_1_2

    Cr: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    if True:  # scope
        tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.uint128] = (
            utils.uint128_zero(xp, device)
        )
        tmp_0_1_2_3_4 = evalPC(xp, device, u2, u2h, u4)
        Cr = tmp_0_1_2_3_4

    if True:  # scope
        tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.uint128] = (
            utils.uint128_zero(xp, device)
        )
        tmp_0_0_1_2_3 = mhUU(xp, device, c1u, Cr)
        c1u = tmp_0_0_1_2_3

    if True:  # scope
        tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.uint128] = (
            utils.uint128_zero(xp, device)
        )
        tmp_0_1_2_3_4_5 = mhUU(xp, device, s1u, Sr)
        s1u = tmp_0_1_2_3_4_5

    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (
                (
                    xp.astype(
                        utils._cast_bool(
                            xp, (i1) >= (xp.full((), 32, dtype=xp.int32, device=device))
                        ),
                        xp.uint32,
                    )
                )
                ^ (neg)
            )
            != (xp.full((), 0, dtype=xp.int32, device=device)),
        )
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = cond
            if xp.any(cond_0):
                c1u = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda c1u, s1u: utils.uint128_add(xp, c1u, s1u),
                    c1u,
                    ...,
                    c1u=c1u,
                    s1u=s1u,
                )

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = ~(cond)
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda c1u, s1u: utils.uint128_less_equal(xp, c1u, s1u),
                        cond_0_0_0,
                        ...,
                        c1u=c1u,
                        s1u=s1u,
                    )
                    if True:  # scope
                        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_0_0: cond_0_0_0,
                            cond_0_1,
                            ...,
                            cond_0_0_0=cond_0_0_0,
                        )
                        if xp.any(cond_0_1):
                            c1u = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda s1u, c1u: utils.uint128_subtract(xp, s1u, c1u),
                                c1u,
                                ...,
                                s1u=s1u,
                                c1u=c1u,
                            )
                            sbit = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda sbit: (
                                    (sbit)
                                    ^ (xp.full((), 1, dtype=xp.int32, device=device))
                                ),
                                sbit,
                                ...,
                                sbit=sbit,
                            )

                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_0_0: ~(cond_0_0_0),
                            cond_0_1_0,
                            ...,
                            cond_0_0_0=cond_0_0_0,
                        )
                        if xp.any(cond_0_1_0):
                            c1u = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda c1u, s1u: utils.uint128_subtract(xp, c1u, s1u),
                                c1u,
                                ...,
                                c1u=c1u,
                                s1u=s1u,
                            )

    ret: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp_0_0_1_2_3_4 = u128_tod(
            xp,
            device,
            c1u,
            (sbit)
            ^ (
                xp.astype(
                    utils._cast_bool(
                        xp, (i1) >= (xp.full((), 32, dtype=xp.int32, device=device))
                    ),
                    xp.uint32,
                )
            ),
        )
        ret = tmp_0_0_1_2_3_4

    d: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    d = (utils.uint128_as_uint64(xp, c1u)) + (
        xp.full((), 5, dtype=xp.uint64, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_1_2 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0_1_2):
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda d: utils._cast_bool(
                    xp, (d) <= (xp.full((), 3, dtype=xp.uint64, device=device))
                ),
                cond_0_0_1,
                ...,
                d=d,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    tmp_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda x, ret: exceptions(xp, device, x, ret),
                        tmp_0_1_2_3_4_5_6,
                        ...,
                        x=x,
                        ret=ret,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                            out,
                            ...,
                            tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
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

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda cond_0_1_2, r_return: (cond_0_1_2) & (~(r_return)),
                cond_0_1_2,
                ...,
                cond_0_1_2=cond_0_1_2,
                r_return=r_return,
            )

        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond_0_1_2, lambda ret: ret, out, ..., ret=ret
            )
            if True:  # scope
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                )

        if True:  # scope
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2,
                ...,
            )


def cr_cos_moderate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    invpi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    invpi = xp.full((), 5215.189175235227, dtype=xp.float64, device=device)
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    k = xp.round((invpi) * (x))
    rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    rh = utils.mul_add_float64(xp, k, utils.Constant.eval(xp, device, pih), x)
    rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    rl = (k) * (utils.Constant.eval(xp, device, pil))
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = (rh) + (rl)
    r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r2 = (r) * (r)
    j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    j = xp.astype(k, xp.int64)
    sbit = xp.astype(
        ((j) >> (xp.full((), 14, dtype=xp.int64, device=device)))
        & (xp.full((), 1, dtype=xp.int64, device=device)),
        xp.int32,
    )
    i1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i1 = xp.astype(
        ((j) >> (xp.full((), 7, dtype=xp.int64, device=device)))
        & (xp.full((), 127, dtype=xp.int64, device=device)),
        xp.int32,
    )
    i2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i2 = xp.astype((j) & (xp.full((), 127, dtype=xp.int64, device=device)), xp.int32)
    c1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_c1l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_c1l = [c1l]
            tmp = muldd(
                xp,
                device,
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    2,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    3,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    2,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    3,
                ),
                l_c1l,
            )
            c1l = l_c1l[0]

        c1h = tmp

    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_c2l = [c2l]
            tmp_0 = muldd(
                xp,
                device,
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    0,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    1,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    0,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    1,
                ),
                l_c2l,
            )
            c2l = l_c2l[0]

        c2h = tmp_0

    Ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_Cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_Cl = [Cl]
            tmp_0_1 = fastsum(xp, device, c1h, c1l, -(c2h), -(c2l), e_Cl)
            Cl = e_Cl[0]

        Ch = tmp_0_1

    Sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Sh = (
        (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U1), xp.astype(i1, xp.uint64)
                ),
                0,
            )
        )
        * (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U2), xp.astype(i2, xp.uint64)
                ),
                2,
            )
        )
    ) + (
        (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U1), xp.astype(i1, xp.uint64)
                ),
                2,
            )
        )
        * (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U2), xp.astype(i2, xp.uint64)
                ),
                0,
            )
        )
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sh = (r) * (
        (xp.full((), 1, dtype=xp.float64, device=device))
        - ((xp.full((), 0.16666666659950335, dtype=xp.float64, device=device)) * (r2))
    )
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch = (r2) * (
        (xp.full((), -0.5, dtype=xp.float64, device=device))
        + ((xp.full((), 0.041666666655141404, dtype=xp.float64, device=device)) * (r2))
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fh = Ch
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fl = ((Cl) + ((Ch) * (ch))) - ((Sh) * (sh))
    Sgn: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    Sgn = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), -1, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    fh = (utils._index_flat(xp, Sgn, xp.astype(sbit, xp.uint64))) * (fh)
    fl = (utils._index_flat(xp, Sgn, xp.astype(sbit, xp.uint64))) * (fl)
    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    eps = xp.full(
        (), 0.00000000000000000010122043719688889, dtype=xp.float64, device=device
    )
    lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    lb = (fh) + ((fl) - (eps))
    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ub = (fh) + ((fl) + (eps))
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
                lambda ub, lb: utils._cast_bool(xp, (ub) == (lb)),
                cond_0,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda lb: lb, out, ..., lb=lb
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
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_0 = utils._apply_where_with_out(
                xp, cond, lambda x: cos_large_accurate(xp, device, x), tmp_0_0, ..., x=x
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp, cond, lambda tmp_0_0: tmp_0_0, out, ..., tmp_0_0=tmp_0_0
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


def reduce_large[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    r: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.uint64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, t))
            >> (xp.full((), 52, dtype=xp.uint64, device=device))
        )
        & (xp.full((), 2047, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    m = (xp.full((), 4503599627370496, dtype=xp.uint64, device=device)) | (
        (utils._view_float64_as_uint64(xp, t))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = ((e) - (xp.full((), 1011, dtype=xp.int32, device=device))) // (
        xp.full((), 64, dtype=xp.int32, device=device)
    )
    f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    f = ((e) - (xp.full((), 1011, dtype=xp.int32, device=device))) & (
        xp.full((), 63, dtype=xp.int32, device=device)
    )
    V0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    V1: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (f) == (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = cond
            if xp.any(cond_0):
                V0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda i: utils._index_flat(
                        xp, utils.Constant.eval(xp, device, _T), xp.astype(i, xp.uint64)
                    ),
                    V0,
                    ...,
                    i=i,
                )
                V1 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda i: utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, _T),
                        xp.astype(
                            (i) + (xp.full((), 1, dtype=xp.int32, device=device)),
                            xp.uint64,
                        ),
                    ),
                    V1,
                    ...,
                    i=i,
                )

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = ~(cond)
            if xp.any(cond_0_0):
                V0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda i, f: (
                        (
                            (
                                utils._index_flat(
                                    xp,
                                    utils.Constant.eval(xp, device, _T),
                                    xp.astype(i, xp.uint64),
                                )
                            )
                            << (xp.astype(f, xp.uint64))
                        )
                        | (
                            (
                                utils._index_flat(
                                    xp,
                                    utils.Constant.eval(xp, device, _T),
                                    xp.astype(
                                        (i)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                            >> (
                                xp.astype(
                                    (xp.full((), 64, dtype=xp.int32, device=device))
                                    - (f),
                                    xp.uint64,
                                )
                            )
                        )
                    ),
                    V0,
                    ...,
                    i=i,
                    f=f,
                )
                V1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda i, f: (
                        (
                            (
                                utils._index_flat(
                                    xp,
                                    utils.Constant.eval(xp, device, _T),
                                    xp.astype(
                                        (i)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                            << (xp.astype(f, xp.uint64))
                        )
                        | (
                            (
                                utils._index_flat(
                                    xp,
                                    utils.Constant.eval(xp, device, _T),
                                    xp.astype(
                                        (i)
                                        + (
                                            xp.full(
                                                (), 2, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                            >> (
                                xp.astype(
                                    (xp.full((), 64, dtype=xp.int32, device=device))
                                    - (f),
                                    xp.uint64,
                                )
                            )
                        )
                    ),
                    V1,
                    ...,
                    i=i,
                    f=f,
                )

    u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(xp, device)
    u = utils.uint128_bitwise_or(
        xp,
        utils.uint128_from_uint64(xp, V1),
        utils.uint128_shift_left(
            xp,
            utils.uint128_from_uint64(xp, V0),
            utils.uint128_from_high_low(
                xp,
                xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full((), 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    u = utils.uint128_multiply(xp, utils.uint128_from_uint64(xp, m), u)
    magic: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, device
    )
    magic = utils.uint128_from_high_low(
        xp,
        xp.full((), 0x01000000000000, dtype=xp.uint64, device=device),
        xp.full((), 0x810000000000000, dtype=xp.uint64, device=device),
    )
    u = utils.uint128_add(xp, u, magic)
    t = xp.astype(
        utils.uint128_as_uint64(
            xp,
            utils.uint128_shift_right(
                xp,
                utils.uint128_shift_left(
                    xp,
                    u,
                    utils.uint128_from_high_low(
                        xp,
                        xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                        xp.full((), 0x0000000000000F, dtype=xp.uint64, device=device),
                    ),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full((), 0x0000000000004B, dtype=xp.uint64, device=device),
                ),
            ),
        ),
        xp.float64,
    )
    r[0] = (
        (t)
        * (
            xp.full(
                (),
                0.0000000000000000000033881317890172014,
                dtype=xp.float64,
                device=device,
            )
        )
    ) - (xp.full((), 0.0000152587890625, dtype=xp.float64, device=device))
    if True:  # scope
        out = utils.uint128_as_uint64(
            xp,
            utils.uint128_shift_right(
                xp,
                u,
                utils.uint128_from_high_low(
                    xp,
                    xp.full((), 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full((), 0x00000000000071, dtype=xp.uint64, device=device),
                ),
            ),
        )
        return out

    return out


def cr_cos_large[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    j: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        if True:  # scope
            r_r: list[utils.ShapedArray[Shape, Device, utils.float64]]
            r_r = [r]
            tmp = reduce_large(xp, device, r_r, x)
            r = r_r[0]

        j = tmp

    r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r2 = (r) * (r)
    sbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    sbit = xp.astype((j) >> (xp.full((), 14, dtype=xp.uint64, device=device)), xp.int32)
    i1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i1 = xp.astype(
        ((j) >> (xp.full((), 7, dtype=xp.uint64, device=device)))
        & (xp.full((), 127, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i2 = xp.astype((j) & (xp.full((), 127, dtype=xp.uint64, device=device)), xp.int32)
    c1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_c1l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_c1l = [c1l]
            tmp_0 = muldd(
                xp,
                device,
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    2,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    3,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    2,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    3,
                ),
                l_c1l,
            )
            c1l = l_c1l[0]

        c1h = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_c2l = [c2l]
            tmp_0_1 = muldd(
                xp,
                device,
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    0,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U2),
                        xp.astype(i2, xp.uint64),
                    ),
                    1,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    0,
                ),
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp,
                        utils.Constant.eval(xp, device, U1),
                        xp.astype(i1, xp.uint64),
                    ),
                    1,
                ),
                l_c2l,
            )
            c2l = l_c2l[0]

        c2h = tmp_0_1

    Ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_Cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_Cl = [Cl]
            tmp_0_0 = fastsum(xp, device, c1h, c1l, -(c2h), -(c2l), e_Cl)
            Cl = e_Cl[0]

        Ch = tmp_0_0

    Sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    Sh = (
        (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U1), xp.astype(i1, xp.uint64)
                ),
                0,
            )
        )
        * (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U2), xp.astype(i2, xp.uint64)
                ),
                2,
            )
        )
    ) + (
        (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U1), xp.astype(i1, xp.uint64)
                ),
                2,
            )
        )
        * (
            utils._index_flat(
                xp,
                utils._index_flat(
                    xp, utils.Constant.eval(xp, device, U2), xp.astype(i2, xp.uint64)
                ),
                0,
            )
        )
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sh = (r) * (
        (xp.full((), 6.283185307179586, dtype=xp.float64, device=device))
        - ((xp.full((), 41.341700961418276, dtype=xp.float64, device=device)) * (r2))
    )
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch = (r2) * (
        (xp.full((), -19.739208802178716, dtype=xp.float64, device=device))
        + ((xp.full((), 64.93938786554104, dtype=xp.float64, device=device)) * (r2))
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fh = Ch
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fl = ((Cl) + ((Ch) * (ch))) - ((Sh) * (sh))
    Sgn: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float64]
    Sgn = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), -1, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    fh = (utils._index_flat(xp, Sgn, xp.astype(sbit, xp.uint64))) * (fh)
    fl = (utils._index_flat(xp, Sgn, xp.astype(sbit, xp.uint64))) * (fl)
    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    eps = xp.full(
        (), 0.0000000000000000001088437337221776, dtype=xp.float64, device=device
    )
    lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    lb = (fh) + ((fl) - (eps))
    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ub = (fh) + ((fl) + (eps))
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
                lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                cond_0,
                ...,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda lb: lb, out, ..., lb=lb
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
            tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: cos_large_accurate(xp, device, x),
                tmp_0_1_2,
                ...,
                x=x,
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp, cond, lambda tmp_0_1_2: tmp_0_1_2, out, ..., tmp_0_1_2=tmp_0_1_2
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


def cos[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded cosine function for binary64 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = cos_impl(xp, device, x)
    return out


def cos_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.abs(x)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = z
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (utils._view_float64_as_uint64(xp, t))
        >> (xp.full((), 52, dtype=xp.uint64, device=device)),
        xp.int32,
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
                lambda e: utils._cast_bool(
                    xp, (e) < (xp.full((), 996, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                e=e,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: utils.mul_add_float64(
                            xp, x, -(x), xp.full((), 1, dtype=xp.float64, device=device)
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
                lambda e: utils._cast_bool(
                    xp, (e) < (xp.full((), 1054, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                e=e,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda z: cr_cos_moderate(xp, device, z),
                        tmp,
                        ...,
                        z=z,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_0, lambda tmp: tmp, out, ..., tmp=tmp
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

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda e: utils._cast_bool(
                    xp, (e) == (xp.full((), 2047, dtype=xp.int32, device=device))
                ),
                cond_0_0_1,
                ...,
                e=e,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda t: utils._cast_bool(
                            xp,
                            (utils._view_float64_as_uint64(xp, t))
                            < (
                                xp.full(
                                    (),
                                    9221120237041090560,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1):
                        pass

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                t = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda x: x, t, ..., x=x
                )
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        | (
                            xp.full(
                                (), 2251799813685248, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    t,
                    ...,
                    t=t,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda t: t, out, ..., t=t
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
            tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0 = utils._apply_where_with_out(
                xp, cond, lambda z: cr_cos_large(xp, device, z), tmp_0, ..., z=z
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
