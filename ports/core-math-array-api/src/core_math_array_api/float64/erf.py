# Correctly-rounded error function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary64/erf/erf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

CH: typing.Final[
    utils.Constant[utils.ShapedArray[tuple[()], utils.Device, utils.float64]]
] = utils.Constant(
    lambda xp, device: xp.full((), 1.1283791670955126, dtype=xp.float64, device=device)
)
CL: typing.Final[
    utils.Constant[utils.ShapedArray[tuple[()], utils.Device, utils.float64]]
] = utils.Constant(
    lambda xp, device: xp.full(
        (), 0.00000000000000001533545961316588, dtype=xp.float64, device=device
    )
)
C: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[94], typing.Literal[13]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.10547644378177959, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008405304569045673,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1185052269720943, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000007693826626647731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.10485986502863383, dtype=xp.float64, device=device),
                    xp.full((), -0.36628133409307506, dtype=xp.float64, device=device),
                    xp.full((), 0.052122725878444603, dtype=xp.float64, device=device),
                    xp.full((), 0.10792979800687338, dtype=xp.float64, device=device),
                    xp.full((), -0.017272199635960862, dtype=xp.float64, device=device),
                    xp.full((), -0.025234921041589035, dtype=xp.float64, device=device),
                    xp.full((), 0.004292499153893416, dtype=xp.float64, device=device),
                    xp.full((), 0.004815421064699819, dtype=xp.float64, device=device),
                    xp.full((), -0.000802776451011304, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17488488460304993, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000033575266772295672,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.1011644107259524, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012485781287116105,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.17205693917593007, dtype=xp.float64, device=device),
                    xp.full((), -0.3491322057444913, dtype=xp.float64, device=device),
                    xp.full((), 0.08462826663246542, dtype=xp.float64, device=device),
                    xp.full((), 0.09945039505804673, dtype=xp.float64, device=device),
                    xp.full((), -0.027747245929727434, dtype=xp.float64, device=device),
                    xp.full((), -0.022439947416086223, dtype=xp.float64, device=device),
                    xp.full((), 0.006822489793442894, dtype=xp.float64, device=device),
                    xp.full((), 0.004124694549881771, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0013763101363408357, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2429517099321919, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013149622626540246,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.075655964625606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013087604167919902,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.23529974226185132, dtype=xp.float64, device=device),
                    xp.full((), -0.3242374424620153, dtype=xp.float64, device=device),
                    xp.full((), 0.11389671768987208, dtype=xp.float64, device=device),
                    xp.full((), 0.087305269940288, dtype=xp.float64, device=device),
                    xp.full((), -0.03673846724550739, dtype=xp.float64, device=device),
                    xp.full((), -0.018490813713004407, dtype=xp.float64, device=device),
                    xp.full((), 0.008883667377901755, dtype=xp.float64, device=device),
                    xp.full((), 0.0031624083904720542, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0016872630802461299, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3091837275014605, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004240890444845082,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0425615097778482, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010063320426275927,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2932204246250198, dtype=xp.float64, device=device),
                    xp.full((), -0.29254167364209144, dtype=xp.float64, device=device),
                    xp.full((), 0.13887881439764327, dtype=xp.float64, device=device),
                    xp.full((), 0.07213863547259122, dtype=xp.float64, device=device),
                    xp.full((), -0.04379734771088172, dtype=xp.float64, device=device),
                    xp.full((), -0.013656435211525427, dtype=xp.float64, device=device),
                    xp.full((), 0.010345502706893635, dtype=xp.float64, device=device),
                    xp.full((), 0.0020081930243811483, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0020050044507537845, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.37312919353217766, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011003815692719111,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0026216055489192, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000037337570334640306,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.344651176907441, dtype=xp.float64, device=device),
                    xp.full((), -0.2552246404750178, dtype=xp.float64, device=device),
                    xp.full((), 0.1587504607176062, dtype=xp.float64, device=device),
                    xp.full((), 0.05473920379369878, dtype=xp.float64, device=device),
                    xp.full((), -0.04860565700484442, dtype=xp.float64, device=device),
                    xp.full((), -0.008259373726679446, dtype=xp.float64, device=device),
                    xp.full((), 0.011125695198278156, dtype=xp.float64, device=device),
                    xp.full((), 0.0007560675031769501, dtype=xp.float64, device=device),
                    xp.full((), -0.002186135410785684, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4343869111338239, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000017735746406230335,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9567082194595089, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000022226179407046214,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.38866271415542547, dtype=xp.float64, device=device),
                    xp.full((), -0.21363992140274196, dtype=xp.float64, device=device),
                    xp.full((), 0.17294984708666014, dtype=xp.float64, device=device),
                    xp.full((), 0.035987626269559266, dtype=xp.float64, device=device),
                    xp.full((), -0.050993283409143345, dtype=xp.float64, device=device),
                    xp.full((), -0.002649619856500184, dtype=xp.float64, device=device),
                    xp.full((), 0.011196013478492329, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0004949217416399684, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0018647611201069838, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.49261347321793797, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000022203857613107762,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9057931367751159, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002232981710583175,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.42459053286333553, dtype=xp.float64, device=device),
                    xp.full((), -0.16924650407191302, dtype=xp.float64, device=device),
                    xp.full((), 0.18119732701287233, dtype=xp.float64, device=device),
                    xp.full((), 0.01679945240717681, dtype=xp.float64, device=device),
                    xp.full((), -0.05094420140229822, dtype=xp.float64, device=device),
                    xp.full((), 0.0028230133524550665, dtype=xp.float64, device=device),
                    xp.full((), 0.010585534282901996, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0016504514710007903, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0016272601042202743, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5475284453995446, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004330430283753022,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8509139048933372, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000023086126937264653,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4520480119745854, dtype=xp.float64, device=device),
                    xp.full((), -0.12353763072344683, dtype=xp.float64, device=device),
                    xp.full((), 0.18349735381924148, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0019318984689562343, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.04859052099750256, dtype=xp.float64, device=device),
                    xp.full((), 0.007835321306865033, dtype=xp.float64, device=device),
                    xp.full((), 0.009371984023671507, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0026284230448727864, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0015243547332191552, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5989173865943508, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001100826496577237,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7931389715344576, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014340261309646308,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4709262643485842, dtype=xp.float64, device=device),
                    xp.full((), -0.07797134420683806, dtype=xp.float64, device=device),
                    xp.full((), 0.18012316426104055, dtype=xp.float64, device=device),
                    xp.full((), -0.019387848249252077, dtype=xp.float64, device=device),
                    xp.full((), -0.044195665777131556, dtype=xp.float64, device=device),
                    xp.full((), 0.012113631677466603, dtype=xp.float64, device=device),
                    xp.full((), 0.007672676909643772, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0033660318974570603, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0010773555039792742, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6466327080067081, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013261669817010099,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7335336365391644, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012854973739182289,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4813814489788266, dtype=xp.float64, device=device),
                    xp.full((), -0.03390682825148494, dtype=xp.float64, device=device),
                    xp.full((), 0.1715861610130418, dtype=xp.float64, device=device),
                    xp.full((), -0.03486931878971129, dtype=xp.float64, device=device),
                    xp.full((), -0.03812864632472198, dtype=xp.float64, device=device),
                    xp.full((), 0.015451338135764749, dtype=xp.float64, device=device),
                    xp.full((), 0.005635661280566494, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0038244319400700146, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0005853540983133427, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6905924687003268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004434353995733408,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.673128302498506, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000028723122299022893,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4838109674208012, dtype=xp.float64, device=device),
                    xp.full((), 0.0074499877229651235, dtype=xp.float64, device=device),
                    xp.full((), 0.1585929831358028, dtype=xp.float64, device=device),
                    xp.full((), -0.047830478967704884, dtype=xp.float64, device=device),
                    xp.full((), -0.030832076947679428, dtype=xp.float64, device=device),
                    xp.full((), 0.017719794769627532, dtype=xp.float64, device=device),
                    xp.full((), 0.003423240074711429, dtype=xp.float64, device=device),
                    xp.full((), -0.003990480006466756, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00018584670136233313, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7307772924108472, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000296576338447097,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.6128902939630436, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006866536922871515,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.47882054215862785, dtype=xp.float64, device=device),
                    xp.full((), 0.04508893438660402, dtype=xp.float64, device=device),
                    xp.full((), 0.14199398239154737, dtype=xp.float64, device=device),
                    xp.full((), -0.057899799812685546, dtype=xp.float64, device=device),
                    xp.full((), -0.022786989371327494, dtype=xp.float64, device=device),
                    xp.full((), 0.018872046633520437, dtype=xp.float64, device=device),
                    xp.full((), 0.0011972684666974227, dtype=xp.float64, device=device),
                    xp.full((), -0.003875833564094093, dtype=xp.float64, device=device),
                    xp.full((), 0.0002814969272469215, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7672256612323416, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000039827110088632406,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.553700238250772, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000021964376639250802,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.46718457602408886, dtype=xp.float64, device=device),
                    xp.full((), 0.07822457792995922, dtype=xp.float64, device=device),
                    xp.full((), 0.12272719819377279, dtype=xp.float64, device=device),
                    xp.full((), -0.06488780276885638, dtype=xp.float64, device=device),
                    xp.full((), -0.01447755818229753, dtype=xp.float64, device=device),
                    xp.full((), 0.018939601269700325, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0008928894339092019, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.003514059505772022, dtype=xp.float64, device=device),
                    xp.full((), 0.0008097146600323887, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.800027894164233, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004949749103535119,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.4963336857804945, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004010174849515614,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.44980240273857314, dtype=xp.float64, device=device),
                    xp.full((), 0.1063110563943897, dtype=xp.float64, device=device),
                    xp.full((), 0.10176193681731896, dtype=xp.float64, device=device),
                    xp.full((), -0.06878201901425998, dtype=xp.float64, device=device),
                    xp.full((), -0.00635861448933617, dtype=xp.float64, device=device),
                    xp.full((), 0.01802309739033161, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0027212475521149293, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0029556839549213453, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0011923366103326891, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8293191505933152, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005230817347646406,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.44144831841852694, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000024544001038480764,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.42765305846794793, dtype=xp.float64, device=device),
                    xp.full((), 0.12904316078770736, dtype=xp.float64, device=device),
                    xp.full((), 0.08004573848264865, dtype=xp.float64, device=device),
                    xp.full((), -0.06973067189814203, dtype=xp.float64, device=device),
                    xp.full((), 0.0011716661811227705, dtype=xp.float64, device=device),
                    xp.full((), 0.016278240050707268, dtype=xp.float64, device=device),
                    xp.full((), -0.004193790364437106, dtype=xp.float64, device=device),
                    xp.full((), -0.002261987497855684, dtype=xp.float64, device=device),
                    xp.full((), 0.0013115869272624994, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.855271810442917, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002408220487416574,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.3895767736555282, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026589654387919577,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.40175104783226345, dtype=xp.float64, device=device),
                    xp.full((), 0.1463449208328384, dtype=xp.float64, device=device),
                    xp.full((), 0.058457916139622396, dtype=xp.float64, device=device),
                    xp.full((), -0.06801736665747256, dtype=xp.float64, device=device),
                    xp.full((), 0.00779219223545537, dtype=xp.float64, device=device),
                    xp.full((), 0.013898697352542287, dtype=xp.float64, device=device),
                    xp.full((), -0.005253103720461633, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0014986911406985116, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0012774312060832883, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.87808757515181, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009742641426534761,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.3411248209397411, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019825619606459928,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.37310527290284184, dtype=xp.float64, device=device),
                    xp.full((), 0.15834765451174182, dtype=xp.float64, device=device),
                    xp.full((), 0.03777205073999801, dtype=xp.float64, device=device),
                    xp.full((), -0.0640295685523336, dtype=xp.float64, device=device),
                    xp.full((), 0.013271566264402908, dtype=xp.float64, device=device),
                    xp.full((), 0.011097771095018054, dtype=xp.float64, device=device),
                    xp.full((), -0.005878016182988869, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0007294291469307249, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.001035797536958629, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8979896092070178, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003060860044145155,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.29637438049741344, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002253685629340513,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3426828774501343, dtype=xp.float64, device=device),
                    xp.full((), 0.16535992453534076, dtype=xp.float64, device=device),
                    xp.full((), 0.018628919444740964, dtype=xp.float64, device=device),
                    xp.full((), -0.058223852604058685, dtype=xp.float64, device=device),
                    xp.full((), 0.017472731279515433, dtype=xp.float64, device=device),
                    xp.full((), 0.008090581065235367, dtype=xp.float64, device=device),
                    xp.full((), -0.006082775779563283, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000010835204079020857, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0010587812899098355, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9152150038717323, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018563628698215164,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2554906857827891, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001457627040514996,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3113792732977742, dtype=xp.float64, device=device),
                    xp.full((), 0.16783209762684523, dtype=xp.float64, device=device),
                    xp.full((), 0.0015204066079021223, dtype=xp.float64, device=device),
                    xp.full((), -0.05109082750971119, dtype=xp.float64, device=device),
                    xp.full((), 0.02035020690633064, dtype=xp.float64, device=device),
                    xp.full((), 0.005078250724814235, dtype=xp.float64, device=device),
                    xp.full((), -0.005908029996299262, dtype=xp.float64, device=device),
                    xp.full((), 0.0006118670459092145, dtype=xp.float64, device=device),
                    xp.full((), 0.000897809535437563, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9300077967861194, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000046296542870443025,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.21853276425487758, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000027544650788997773,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.27999510420156193, dtype=xp.float64, device=device),
                    xp.full((), 0.16631823008720834, dtype=xp.float64, device=device),
                    xp.full((), -0.01321591474891429, dtype=xp.float64, device=device),
                    xp.full((), -0.04312231271764647, dtype=xp.float64, device=device),
                    xp.full((), 0.02194106452379336, dtype=xp.float64, device=device),
                    xp.full((), 0.002235221218138711, dtype=xp.float64, device=device),
                    xp.full((), -0.005417124454081887, dtype=xp.float64, device=device),
                    xp.full((), 0.0011069725720653616, dtype=xp.float64, device=device),
                    xp.full((), 0.0004861926098689329, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9426127272442784, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000048224056333029016,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18546634817174812, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008905622941256261,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.24922040535578655, dtype=xp.float64, device=device),
                    xp.full((), 0.16143783040730947, dtype=xp.float64, device=device),
                    xp.full((), -0.025392573852992806, dtype=xp.float64, device=device),
                    xp.full((), -0.03478284067658706, dtype=xp.float64, device=device),
                    xp.full((), 0.022351167107478642, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00029962202628082483, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.004688910460322535, dtype=xp.float64, device=device),
                    xp.full((), 0.001457490391999359, dtype=xp.float64, device=device),
                    xp.full((), 0.0004529035103457462, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.953269851028023, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003430426300327081,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1561783235545816, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000933577008225638,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.21962576749863041, dtype=xp.float64, device=device),
                    xp.full((), 0.15383971584510553, dtype=xp.float64, device=device),
                    xp.full((), -0.03495996103730369, dtype=xp.float64, device=device),
                    xp.full((), -0.02648693667037841, dtype=xp.float64, device=device),
                    xp.full((), 0.021738407647358682, dtype=xp.float64, device=device),
                    xp.full((), -0.002427767365469422, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0038045099058584284, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0016601625181429539, dtype=xp.float64, device=device),
                    xp.full((), 0.0001292032030203523, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9622100841994912, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013548986450372004,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.13049187367280632, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012607587173690501,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1916599394569343, dtype=xp.float64, device=device),
                    xp.full((), 0.14416973282731277, dtype=xp.float64, device=device),
                    xp.full((), -0.041988001059426926, dtype=xp.float64, device=device),
                    xp.full((), -0.018582969226069095, dtype=xp.float64, device=device),
                    xp.full((), 0.020294712334774027, dtype=xp.float64, device=device),
                    xp.full((), -0.00409201387751451, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0028463686171492156, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0017239422927793457, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000014250992538435711, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9696516951398422, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000044692030216931144,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.10818156296067483, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005995816476600136,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.16565301828353335, dtype=xp.float64, device=device),
                    xp.full((), 0.13304360184421538, dtype=xp.float64, device=device),
                    xp.full((), -0.04664383490072037, dtype=xp.float64, device=device),
                    xp.full((), -0.011343731676756912, dtype=xp.float64, device=device),
                    xp.full((), 0.018228385481794316, dtype=xp.float64, device=device),
                    xp.full((), -0.005274029678852971, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0018869009775373462, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.001667059017674654, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002586111368798296, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9757977205900914, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000051573321281900887,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.08898772635666956, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005780535233273067,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.14182418888094211, dtype=xp.float64, device=device),
                    xp.full((), 0.12102562523377784, dtype=xp.float64, device=device),
                    xp.full((), -0.04916756548120446, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0049633645760527685, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.015748138273018922, dtype=xp.float64, device=device),
                    xp.full((), -0.005989273343966133, dtype=xp.float64, device=device),
                    xp.full((), -0.000988300629139287, dtype=xp.float64, device=device),
                    xp.full((), 0.0015141608817521692, dtype=xp.float64, device=device),
                    xp.full((), -0.000287361509989531, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.980834245966551, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000047678984155136993,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.07262966550325482, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000003940326385427825,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.12029288348976579, dtype=xp.float64, device=device),
                    xp.full((), 0.10861350368553148, dtype=xp.float64, device=device),
                    xp.full((), -0.049847929909705956, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00044020245937437393, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.013049752988174594, dtype=xp.float64, device=device),
                    xp.full((), -0.006280139333535114, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00019613475362730608, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0012930229943670848, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00034357916209102577, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9849294635082112, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004710631256532788,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.058817295576895814, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000025495183341043374,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.10109222677278967, dtype=xp.float64, device=device),
                    xp.full((), 0.09622907798485623, dtype=xp.float64, device=device),
                    xp.full((), -0.04899945496899889, dtype=xp.float64, device=device),
                    xp.full((), 0.004818401895694775, dtype=xp.float64, device=device),
                    xp.full((), 0.01030597863931236, dtype=xp.float64, device=device),
                    xp.full((), -0.006208210106350398, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00045909407090058294, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.001031699310771528, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00040835741667979747, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9882334039122952, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005001880596079522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.04726102471937753, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000025211450757167975,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.08418370028139123, dtype=xp.float64, device=device),
                    xp.full((), 0.0842144691776929, dtype=xp.float64, device=device),
                    xp.full((), -0.046942278184232716, dtype=xp.float64, device=device),
                    xp.full((), 0.008182032452990678, dtype=xp.float64, device=device),
                    xp.full((), 0.007659859030276094, dtype=xp.float64, device=device),
                    xp.full((), -0.005846424150487993, dtype=xp.float64, device=device),
                    xp.full((), 0.0009621409961894194, dtype=xp.float64, device=device),
                    xp.full((), 0.0007560278389360835, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00046089889023732895, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9908782275068627, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000040938513639932354,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.03767977408681665, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000001694855154827125,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.0694720834725682, dtype=xp.float64, device=device),
                    xp.full((), 0.07283284457275951, dtype=xp.float64, device=device),
                    xp.full((), -0.04398541743300685, dtype=xp.float64, device=device),
                    xp.full((), 0.010589391985076283, dtype=xp.float64, device=device),
                    xp.full((), 0.00522138086772673, dtype=xp.float64, device=device),
                    xp.full((), -0.005271832797561252, dtype=xp.float64, device=device),
                    xp.full((), 0.0013110716268969651, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00048804631937127336, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00039505451114046377, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9929789587439347, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002918167630846621,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.029807154664801726, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000015568042234373692,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.05681988857977829, dtype=xp.float64, device=device),
                    xp.full((), 0.06227289018186765, dtype=xp.float64, device=device),
                    xp.full((), -0.040413885594675104, dtype=xp.float64, device=device),
                    xp.full((), 0.012133720711465937, dtype=xp.float64, device=device),
                    xp.full((), 0.0030670678117593066, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0045594379067399465, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0015156046285621002, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00024474877128422386, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0003535437571674163, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9946345516338942, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003825385811386865,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0233959037616083, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000011956973466655806,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04606068553066634, dtype=xp.float64, device=device),
                    xp.full((), 0.052656015171796786, dtype=xp.float64, device=device),
                    xp.full((), -0.03647970309116008, dtype=xp.float64, device=device),
                    xp.full((), 0.012930961632870105, dtype=xp.float64, device=device),
                    xp.full((), 0.001241977196932724, dtype=xp.float64, device=device),
                    xp.full((), -0.003777412845163376, dtype=xp.float64, device=device),
                    xp.full((), 0.001593117420847628, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000037799100882212694, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.000321121447944452, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.995929182294753, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019340951146803594,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.01822074817020377, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000014360218356600377,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.037010894720726405, dtype=xp.float64, device=device),
                    xp.full((), 0.04404533721091573, dtype=xp.float64, device=device),
                    xp.full((), -0.03239658069794573, dtype=xp.float64, device=device),
                    xp.full((), 0.013108620653907724, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002365403351639185, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0029838225287697195, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0015658595165082016, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00012636621925991295, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00020770736788625245, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9969336766479546, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005017015444315155,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.014079902896030647, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000751352614649508,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.029479796688564167, dtype=xp.float64, device=device),
                    xp.full((), 0.03645558191244391, dtype=xp.float64, device=device),
                    xp.full((), -0.02833783841839908, dtype=xp.float64, device=device),
                    xp.full((), 0.012796265101792516, dtype=xp.float64, device=device),
                    xp.full((), -0.001373969780617074, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0022248017040025943, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0014589737667725282, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002459551591898565, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00015904373031395158, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.997706995124218, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000040190582789337367,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.01079543602048126, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000677821293574322,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.023277658919162714, dtype=xp.float64, device=device),
                    xp.full((), 0.029863156022802633, dtype=xp.float64, device=device),
                    xp.full((), -0.0244369954473712, dtype=xp.float64, device=device),
                    xp.full((), 0.012117961766609377, dtype=xp.float64, device=device),
                    xp.full((), -0.002193252880033858, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0015340287770274224, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.001296898145257135, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003229194526614703, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00008280876868854052, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9982977108714055, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007046511901490453,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0082127346369952, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000035736982226749876,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.018222004975833102, dtype=xp.float64, device=device),
                    xp.full((), 0.024215804147754715, dtype=xp.float64, device=device),
                    xp.full((), -0.02079040606779711, dtype=xp.float64, device=device),
                    xp.full((), 0.011186744140927293, dtype=xp.float64, device=device),
                    xp.full((), -0.002729421254585703, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0009332525910657416, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0011025593679461507, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00036195282565282255, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000043019259305982166, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9987454324070189, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004147814258111946,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.006199297344630792, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000042643460122139915,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.014142147067438994, dtype=xp.float64, device=device),
                    xp.full((), 0.019441416216853195, dtype=xp.float64, device=device),
                    xp.full((), -0.017461316349862623, dtype=xp.float64, device=device),
                    xp.full((), 0.010101026304261324, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0030246377405606993, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00043359074943514575, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0008954350245159138, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003694670166433461, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000003166136508973715, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999082135181434, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000017166296433587042,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.004643059175781671, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009866174496489198,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.010882169943238292, dtype=xp.float64, device=device),
                    xp.full((), 0.015455704144382599, dtype=xp.float64, device=device),
                    xp.full((), -0.01448476331311532, dtype=xp.float64, device=device),
                    xp.full((), 0.008942754362779437, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0031239233049476685, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000373144129513475, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006912859544891772, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00035267713744464147, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003859937012225796, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9993333785911928, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004372518373929843,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.003450428596225912, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000011747269200152112,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.008302593809668602, dtype=xp.float64, device=device),
                    xp.full((), 0.012168601370934739, dtype=xp.float64, device=device),
                    xp.full((), -0.011872817254511607, dtype=xp.float64, device=device),
                    xp.full((), 0.007777006196218061, dtype=xp.float64, device=device),
                    xp.full((), -0.003071722464028773, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00026014098124109214, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.000501748131901233, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00031880751790303795, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000059226636213430095, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9995193952912413, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005313457041124094,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.002544186504014999, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000003532167737331836,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.006280960431787028, dtype=xp.float64, device=device),
                    xp.full((), 0.009489351875977816, dtype=xp.float64, device=device),
                    xp.full((), -0.00961976524465012, dtype=xp.float64, device=device),
                    xp.full((), 0.006652712616308303, dtype=xp.float64, device=device),
                    xp.full((), -0.002909357352632074, dtype=xp.float64, device=device),
                    xp.full((), 0.0004681567715156792, dtype=xp.float64, device=device),
                    xp.full((), 0.0003344868066011511, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002745082864160398, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007851943525995708, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9996560480693127, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010508356077929152,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0018613666092924912, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000008860326760810848,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.004711584229771619, dtype=xp.float64, device=device),
                    xp.full((), 0.007330342851308776, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0077069370945949634, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.005604170952885841, dtype=xp.float64, device=device),
                    xp.full((), -0.002673336021797425, dtype=xp.float64, device=device),
                    xp.full((), 0.0005990683812915124, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00019376572506194835, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00022547554321977165, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007738307820068775, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999755656079938, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000021409383859497868,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0013512072527285962, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000289281860561762,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.003504693811764796, dtype=xp.float64, device=device),
                    xp.full((), 0.00560979729860043, dtype=xp.float64, device=device),
                    xp.full((), -0.006106974601035084, dtype=xp.float64, device=device),
                    xp.full((), 0.004653046958984305, dtype=xp.float64, device=device),
                    xp.full((), -0.002394420287353476, dtype=xp.float64, device=device),
                    xp.full((), 0.0006665681608999105, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00008085978422644995, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00017623877018086809, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007798533091925995, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999827697014685, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003210212232267832,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.000973238074460229, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000002560916324173374,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.002585163635284983, dtype=xp.float64, device=device),
                    xp.full((), 0.004253481245997084, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0047874335680788156, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0038106037922707083, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0020973231547328245, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006844318814606697, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0000050807753487695714, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00013011907387648706, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000706341395290104, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9998793950076307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000030072178652839734,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0006955418854785986, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000010795673242855666,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.00189100450114494, dtype=xp.float64, device=device),
                    xp.full((), 0.0031955983631656738, dtype=xp.float64, device=device),
                    xp.full((), -0.003713681691212764, dtype=xp.float64, device=device),
                    xp.full((), 0.003079949330227276, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0018008889643798714, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006655835908151922, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00006648242090632256, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.000089292732217104, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00005972227858175156, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999162059806266, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000056594327549056655,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0004932130511370392, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000015573297248431527,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0013717487984748903, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0023790465467931825, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0028511120046425275, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0024581481411088285, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0015186116382049375, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006214805662201333, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00010670610315337913, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000054936142381172984, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00004939094985242067, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999422129760188, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000016372867032754558,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0003470187222490307, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000004295332397453764,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0009868344913956811, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0017552008158546381, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0021667313295777994, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0019380966426213778, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0012593590886663254, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0005617777179100752, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00012952538372255651, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00002742275106081623, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003830525079336569, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999604440533668, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000999729564404695,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00024225811122990462, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000009718856555789717,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0007040626357619103, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0012833686530454023, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0016302075287023272, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0015101056561878732, dtype=xp.float64, device=device),
                    xp.full((), -0.001028192847552423, dtype=xp.float64, device=device),
                    xp.full((), 0.000494218344998882, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00013875263729914633, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000006523715745997859, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000028128295964655838, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999731247687527, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002210143202949384,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0001678072892336618, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000006915929814651902,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0004981778899124335, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0009300413107071396, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0012144707739431594, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0011631716508322173, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0008271964071157614, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004246942092645108, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00013794560459842132, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000008394780292055308, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000019243267097420077, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999818763079931, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002908531764396328,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00011533215079327149, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000023581015435846788,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0003496005820921042, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006680404593800386, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0008959652938837555, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0008859457810093329, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0006562503047329105, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0003574201923793585, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00013023219852055637, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000018201713147647287, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.000012027591607749, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999878691717033, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010270469089920072,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00007864969354836206, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000002464753154727219,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00024332248941524515, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00047563606990282386, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0006546420491591504, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006674287148553567, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0005137146491674222, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0002951754765356739, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0001182179824354535, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000023859780392711563, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006217162375884345, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999919410390806, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000054621965193900443,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000053217044645069545, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000016048742571070377,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00016796629716100075, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00033569006872791695, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00047377212399090176, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004974302859140952, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00039699888026326654, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00023957215056883297, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00010396618726800053, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000026322812758488905, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000018568216535628598, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999994686164009, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000518167597373645,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00003572823359048896, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000014990733521472071,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00011500025186938634, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00023486196260622924, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.000339647553779629, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00036683763670535403, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0003030135333120378, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00019132194657964138, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00008902297431158953, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000026464912173299693, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000011844442946157754, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999965224480856, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014749571628301214,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000023800134528025952, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000013957241298080445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00007809419142008516, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00016289766555542805, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00024122258541184604, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0002677353436840041, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002285095093768449, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00015048116033915775, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00007447525524811031, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000025038779467533053, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003190121582439501, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999977412324873, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004873468205257551,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000015730928349534887, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000015409839870116668,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00005260029166875728, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00011201117406176002, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0001697352510782734, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00019341754609742337, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00017031723958018115, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00011666199759415111, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00006102564569048514, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002265819888434816, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004280078958665337, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999985438768699, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004700462953739121,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000010316594683789755, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000008129982229726273,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00003514090064165885, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007636026364583712, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00011833744047461139, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00013832668355257815, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00012550177111921896, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000892051926573931, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000049070602062687156, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000019797463726960034, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004746020601359615, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999990683566102, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000063957813141701844,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000006713136195684894, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000020317132170516135,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000023286191178781976, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00005161160503570497, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00008175181375754617, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00009794716007816813, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00009145092015586512, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00006731364102313918, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000038776940462033055, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000016802467105602556, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004754824906299306, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999994084071948, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005287955197177274,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000004334326492453697, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000008805966349279842,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00001530559042647712, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000034587135298180204, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00005596604728535272, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.000068675901201763, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00006591297944065697, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00005015008159485452, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00003014889874441931, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000013908690700963471, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004466010989421296, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999996271670344, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010116770549509383,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000002776673790460922, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000019792002809949018,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000009978671434468939, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002298167571492804, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00003796897473877168, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000047685898473367166, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00004699867261543503, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000036903778271279205, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000023084595553495247, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000011261933641725842, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000039890190098314595, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999997668041688, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002823488806204772,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000017649612458161374, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000008124320148492641,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000006453139555015252, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000015141207250077471, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000025528972985712125, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003279376081750053, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000331596698596316, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000026831971821019523, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00001742046421534925, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000008939004324644611, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003435509103957514, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999855243107, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004462603909116449,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000011131471046977258, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000015565893834673894,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000004139515795594668, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000009891500541679047, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000017012170221152975, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002233815304236517, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000023153423482663297, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000019281902470502304, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000012964696973986705, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006966783979513849, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000028755194542018915, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999108201417, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005075128574426339,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000006965896584574844, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000021806685008873316,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000002633979646042363, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006407627138245818, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000011236426842899448, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000015072807459236912, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00001600163724107361, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000013698717477808558, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000009520649904349267, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000005338330083287281, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000234267319819218, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999454743899, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000031962564982714905,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000043252235464715787, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000013340600988815114,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000001662507800675013, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004116002121013875, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007356272309432422, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000010075468040172826, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000010947520809004364, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000009623801088791659, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000690197621622154, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004025878033135388, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000018665555278309598, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999669144919, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026246394968433352,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000026646929256805534, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000015107753372256815,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000010408956740939663, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000026218427204302453, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004773821338642149, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000066725430261112096, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000074151880419146845, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006687177358658533, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004941477783647922, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000029906587918173344, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000014575855317411851, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999800760249, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004556523641830476,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000016288941126971486, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000005980192875234388,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000006464673509766808, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000016561483957024756, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000030709303557301735, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004378257421511885, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004973154951453917, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000045967590738662325, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000034951720526049305, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000218993390678216, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000011161371959033597, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999880927197, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018702299092658855,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000009879742207762262, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000003741112553169418,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000039827710775041617, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000010374372530532995, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000019583254272687898, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000028465685759550403, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003302856409806982, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000031264274696414405, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000024430981431723256, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000015816515779964926, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000008405046870562026, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999929377165, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010646714865243358,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000059457335925349, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000007656688029168518,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000024340346894439743, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006444695220189138, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000012380140632345112, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000001833907172253261, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000002172382078079758, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002104265884551999, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000001688074883995102, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000011272651951327977, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000006224103128442866, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999958430827, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000051105692389235515,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000003550359688601742, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000001291107871950293,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000001475618245575099, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000039703468991605286, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000007759004401294025, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000001170824074979235, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000014151724028479614, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000014017490321921978, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000001153254083454893, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007931687404162969, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000045400418470894667, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999975717743, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004856913215653653,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000002103518500446255, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000012041171177290759,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000008874218673757637, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000002425756718645814, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000004821023289268359, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007407749786840834, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000009131541926643002, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000009243015137324498, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000007791734979961584, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000005511799762635981, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000003263984133959187, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999985923458, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006057766396269648,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000012365947332641483, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000562380342969501,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000005294171201787135, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014698248727343754, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000002969871494804146, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000004644957474356383, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000005836775663409564, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006033682018582975, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000005207188545603283, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000003784018885421441, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000023133963224640524, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999999190177, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000025596823360304443,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000072129932093973484, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000020081259781955351,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000003133143925331973, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000008832629510125586, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000001813898590886245, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000028866699173214414, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000036959511927445265, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000038996348174399145, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000034427713888648256, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000002567270488282499, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000016173687888445028, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999995376515, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009946672245108492,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000004174560202692546, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000012543421420370858,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000001839415589311403, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005264131286844631, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000010984400711561227, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000017780766874936516, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000023186327817793679, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000024956398570085795, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000022522543779961078, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000017217139951819234, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000001116192759212953, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999997380418, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000017849427279939702,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000023972482380938224, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000001821389838969259,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000010712703063981768, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000031115845132072645, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000006595356544565215, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000010855724474281958, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000014411744500876636, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000015816001880545053, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000014581212622283768, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000011416203873294695, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000007607507127640279, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999999852709, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000026069552226151958,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000013659108726823263, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000004867090411288196,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000006189283641841791, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000018241490710497117, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000003926528284369444, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000656958779745936, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000008875740691376364, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009926718865588129, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000009343169989440512, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000748589752861502, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000005120521952032898, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999178136, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000374804937014359,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000007722159902913873, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000007404923563015837,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000000354736720540106, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000001060640673643961, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000023179134737628933, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000003940973808243467, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000005416505883069016, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000617083149768262, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000005926136481395232, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000048552191182577656, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000003405536865175969, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999544906, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001947943280939843,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000043317391172146926,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000022782948134383303,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000002016966026453091, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000061166074032049394, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000013567904601769714, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000023435240115360257, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000003275533769696853, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000003799644206076212, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000037211242950823, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000031152308960305, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000022385379059403645, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999999974992, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011183070185240909,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000024109759042890555,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000007165971754354207,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000001137679254836398, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000034985834590280605, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000007875243930366698, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000013814947891215836, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000019629696734447733, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000002317574001364728, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000002313377565073227, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000001977676184969275, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000014544619327658281, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999863626, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004567551376708713,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000013314673504276346,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000006535240170756893,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000006366078269232128,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000001984805203302296, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000004532722330170868, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000008073389902285575, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000011658239199122582, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000014003735813579876, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000014240651694587181, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000012424099596222878, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000009344387934569763, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.99999999999262, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010466538552704496,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000007295839090666561,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000005336928555561432,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000003533922059541615,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000011168428680906498, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000025870564191729225,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000004677368956162913, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000006862120246463073, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000008383014596551928, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000000868085618975237, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000007724593655125848, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000005936934192430349, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999960367, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011657490856234954,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000003966678910279714,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000007267119094359454,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000019461518403559842,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000006233315680816724, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000014642385249388923,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000026865686376258555, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000004003195517993286, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004971956400399954, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000005240590122471571, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004753778903046029, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000000373106745538556, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999978879, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003653553710292894,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000021398627641375963,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000001184483117136375,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000010632443109308679,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000003450668021150744, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000008218338594738295,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000015298747568870533, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000023146993693989898,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000002921786278251705, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000031334008283890845,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000002896027048096999, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000023197188030082912,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999999998883, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009148196792145288,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000001145385999966885,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000004688921042900047,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000005762723312333389,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000018947339110109356,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000045743492178104087,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000008637457638964819, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000013265909785587057,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000001701318104413752, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000018556705573120467,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000017466689998810825, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000014269808127280432,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999994138, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018065376341639343,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000006083099127704228,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000003143940230413482,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000309857861817434,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000010319486586614502,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000025249582860901483,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000004835017917412402, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000007536135292630648,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000009816556962824758, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000010885891271768286,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000010430470317751503, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000000868633764580037, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999996947, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011858338113178907,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000320556797853678,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000013410256670952878,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000016528709889330267,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000005574891758498438,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000013821810818573476,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000026835017329424585,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000042436869795924824,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000005612921078305618, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000006326048045132622,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000006167660518532538, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000005233073943737663,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999998422, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000019944838376115,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000016760700398339795,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000003929218372593188,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000008746990520383577,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000002987354783884356,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000007503562538522275,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000014767480390556136,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000002368831273985024,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000031804837402011234,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000036419327718819073,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000036115676447490904,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000000312050043842646, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999191, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000015280825301114363,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000008695336818231108,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000004985571391287015,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000004592224757128302,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000015878613438420325,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000004039872202514024,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000000805787164063805, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000013107912272482422,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000001786032507258423, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000020772384577999934,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000020944157108231606,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000018419798236164073,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999588, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006605527457311441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000044759758010555483,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000005911871135238578,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000023918495686890573,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000008371764895069656,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002157102613946313,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000043596538999721275,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000719040614129905,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000009940174275961944,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000011738657422447427,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000001202964482335722, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000010764250133376075,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999792, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003743586317064651,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000002286104743914014,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000014073315682559187,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000012359253771785131,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000043782775554406484,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000001142305639133115,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000023388876235675108,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000003910255565381019,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000054830572038744475,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000657278674545509,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000006843756543265486,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000006228095542692432,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999896, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012589137041175947,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000001158541497248798,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000032583310322604964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000006335773813079361,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000022712994861045232,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000059993920718844395,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000012442280344102387,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002108140231193993,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000002997716691007519,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000036466986755756406,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000003856695951498228,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000035681742578819605,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999948, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000034199697582877584,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000005825512492064299,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000002029295142173101,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000032222365971730627,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000011687813702307294,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000003125003090474249,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000006563434945469471,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000011267999014942138,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000001624469597061292,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002004881113036987,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000021529850363752784,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000020242620322731056,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999974, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004769275702781805,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000290645602176912,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000023305707992840653,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000016257988371771005,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000005965992962895168,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000016144203622382294,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000034332857824002007,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000005971135347728781,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000008725679591159125,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000010922795689886128,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000011906814109639391,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000001137319799355374,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999988, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000031611082348152417,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000014388000636130277,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000012903737232991107,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000008138212859811185,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000003020824430422733,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000008271995330300625,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000017809142166650914,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000031371788017658128,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004645863563242169,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000005897292629424102,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000006523818859794091,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000632854811043166,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999994, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000053737818785805975,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000007067148467478637,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000037131231753496945,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000404152552983934,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000001517274446687032,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000042037391033392517,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000009160870899024988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000016341913040695936,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000024520278980129324,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000031554523602913135,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000035414535287507847,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000003487669558131129,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999997, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000039455392450294486,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000034442530864053937,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000010131972675268622,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000001991208815578118,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000007559642207127454,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000021188354483127837,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000004673017726946787,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000008440271786754262,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000012828852773579093,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000001673308167893441,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000001904824388948847,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000019040873751765747,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999999, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002948215620587648,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000016655319635739826,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000001212480243925439,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000009732952412135426,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000373627831175717,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000010592506445119051,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000236391004258819,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000004322232924623007,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000006653725275398313,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000008794494148692024,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000010151761847270726,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000001029485022646044,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999999, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000044301696481353265,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000007991309694390432,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000006672970741700104,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000004719867288249296,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000018318100457570162,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000005252235131800736,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000011858862541632534,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000021946539508733395,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000034211114488702377,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000004581212016237566,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000005361167082136372,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000005513181076420298,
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
C2: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[47], typing.Literal[27]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.20911767705937584, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008912959283486115,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0893988034775672, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000008838477444802629,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.20426227565204388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011183430406634974,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.33760015003601695, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000019474623506938685,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.09973743928322455, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000047017179241508805,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.09379973706456325, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005655081242106475,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03245913404206175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001665220413103222,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.02059438854883318, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000006845790589147733,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.007920890686525501, dtype=xp.float64, device=device),
                    xp.full((), 0.003674427328112334, dtype=xp.float64, device=device),
                    xp.full((), -0.00154594936907527, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0005485671070182513, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00025137747492466546, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007011075462682848, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00003502662994474065, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007804713558122051, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004267403617645804, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000765993404033365, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000035283090841450894, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.341468633501595, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000028675855696803967,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 1.0233954666001974, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000010787581806689907,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.31981108331256164, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000021799958085314142,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.27450451317661545, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000024309511514140478,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1494950246213667, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000017335678503631858,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.06366447587531379, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000003346212568820418,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04649705613604298, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006962524895118389,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.011006685672451827, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005685068951697931,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.010823552204455222, dtype=xp.float64, device=device),
                    xp.full((), 0.0013885533110006877, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0020109716405070084, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00011295806222620413, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.000310575905067944, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.0000009984493402276593, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00004099960337862615, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000015846821240219481, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000047168398808373456, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000034676093645344185, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000023104518765634326, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.463898135749933, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000020813428544234158,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.9318121761288343, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003523085840385076,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.407667827056365, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000015357127439153646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1917009424848383, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013608667885509407,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1778238568540134, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007786901999861512,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.02639110779599915, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000012819715919662955,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.051268398381320114, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000027418908912853424,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00012495270337950195, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000005464986688928502,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.010972418665493606, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0010910592848023372, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.001855184519779132, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00032610846976827645, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0002573098212107984, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00006330858623903027, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000029974226161118734, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000009586690046236576, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000029789626490634996, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000012084721236774505, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000005969350030615486, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5736744566155919, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000043932481677630634,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.8223213592243077, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002747621433537287,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4625557645636731, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000015455370563634107,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.1006487080300585, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000012629551190331816,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.18249270398801165, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003495541473723288,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.010866245988285072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000471494528237921,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04662729994066633, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000031893335157359403,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.010080874630532106, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000085391956254343,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.00857394127808135, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0030319127268080785, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.001183166045448785, dtype=xp.float64, device=device),
                    xp.full((), 0.0006171367917623725, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00012141100852358147, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00009753883356038345, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000817232921842211, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000012689154154180821, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000006519430721488966, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000014019473453794282, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000014808619368430419, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6690846628860813, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000021626326156388984,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.7033687321576001, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006446253503471607,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.48356600335835004, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000023323776331966633,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.012821825846622918, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000004607313290893072,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1655961704208933, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008204018979971081,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04169239911175879, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000015250332168196682,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03460447064912683, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001958914520751776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.016724068427925814, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000001844869471747078,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.004540794449477428, dtype=xp.float64, device=device),
                    xp.full((), -0.003945634679655738, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002647275781211199, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006787402584816064, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000037662082157978574, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00009173629058827225, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00001397623679139005, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000100766680709524, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0000024955698459700938, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000009086412795989783, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000002694557303698708, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.749464025586362, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000019451069995767674,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.5831131597762814, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000020137548873885585,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.47377944231822866, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023300652363920425,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.06225947799694671, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000012827411365320867,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.13263356783648328, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000018970397330638145,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.06178375294594108, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010013601638013357,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.018635851666869832, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000002634171306747865,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.01903659721931885, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000013732969892180109,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00012658797558368014, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.003724416732681274, dtype=xp.float64, device=device),
                    xp.full((), 0.0005827131900679309, dtype=xp.float64, device=device),
                    xp.full((), 0.0005233673804515168, dtype=xp.float64, device=device),
                    xp.full((), -0.000159162543338002, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000053912902425511327, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000027246203692188784, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000037232630029868068, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000035554407778375545, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000007123580171611295, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000030121641410247183, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8151024010343998, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011420613234291202,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.46854458689539813, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012950676961661305,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.4392605502144357, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000015614315964080858,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.11835631491888964, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006740841913668833,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0909406607865824, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000004790444707491474,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.06960964227063529, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003471724774827517,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0024978296668484454, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000019068899179593104,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.01724278586805709, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010526009491564172,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0035060287235012142, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0026223412680594594, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0011149829830502931, dtype=xp.float64, device=device),
                    xp.full((), 0.0002390564717534499, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00020628938934601318, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003959814884836448, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000027733334631332864, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000029763953530539793, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000028876189260546865, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006453288401557487, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000002857477053371512, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8670582694349528, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003319524979800146,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.36490289117800395, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004969973813452852,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.3877093218766292, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005127743679057427,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.15299313926994437, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005288809710523541,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.04795883538838512, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000019677940020323182,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.06628044682104699, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002905035461368836,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.010685302145551441, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005612230803180715,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.012537306329873547, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006938393937706861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.005619929596490827, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0011108817427484111, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0012351609652658587, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0000568299922038201, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0001770819564012205, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003696057506629523, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00001774139443553409, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007089423502448649, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000011303717715534261, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000009214490394789493, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000013173552006139262, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9069217197816865, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003640648704844757,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.2754431531414426, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012428707516403356,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.32708874435546303, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009527038487926566,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.16713087156759407, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013757469672569993,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.009795626458562044, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000006847439226101968,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.05479218403809519, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002420931933335403,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.019076405792796132, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000013500195621415343,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.006573406138895404, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000028524085278543993,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.006039281188798031, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00031553689781426265, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0009987099758890514, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002672638735273531, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00009842371846937663, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000055672315298987126, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000035345713156822624, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007452392114554713, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006898337600138279, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007241301967214591, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005623521175743042, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9365685747113888, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005454829038530475,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.20151851572462268, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000027595923751592413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.26449305188856725, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000050516523874778865,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.16425858182762212, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003027095329464866,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.019630343694854602, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001142955625595819,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.038971644108487975, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000002741892175812787,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.02228485261609138, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001531654805226843,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0009221431519390587, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000004482150212083874,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.005077903782321014, dtype=xp.float64, device=device),
                    xp.full((), 0.00130174965696659, dtype=xp.float64, device=device),
                    xp.full((), 0.0005610291652369256, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003468955401169263, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000009121019683951495, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00005076291025335742, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000008315246418656617, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004829759385821619, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000017587840879095592, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000002606237728209554, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000012796689795199814, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.95794060605646, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000032564962193065506,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.14289802537593801, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011548062758652168,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.2054159114779109, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000987828931808509,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.1492242400410186, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000028797267266712497,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03878295203684516, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000020180404470171594,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.02246707459111962, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000040432164765624955,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.02110759378473686, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000016851821004203393,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0033198868303693963, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000004781939294679268,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.003329971481351039, dtype=xp.float64, device=device),
                    xp.full((), 0.0017092744402256313, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00010057852845275635, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.000305987023791715, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000058070220276359745, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000030309563655422633, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000013881929855896287, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000010919196384056116, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000001820077859891479, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000018598838377020814, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000039708884060470465, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9728746138209335, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005190525791665283,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.09821228080128248, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000616199678405586,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.15345668875200388, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000007026034761102116,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.12711329051624323, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009769482843670272,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04815502863181372, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000010116820091594937,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.008037094259989391, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000003035415855916537,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.017027327562228134, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000040785043479944754,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.0056878916474258, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000029557101855860014,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.001426880374273183, dtype=xp.float64, device=device),
                    xp.full((), 0.0016014235058443163, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00024677722348320395, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00019194395337594818, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000873758928784392, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.0000060651986860232575, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000012875922315455361, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000001931549067241092, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000011233414079232247, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000041886669572077143, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000041179963994431967, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.982989716601978, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004892216560995362,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.06542348334839115, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000043961179461789815,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.11040212815041006, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000029898918216735418,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.10239456638641427, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000048290009481038376,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04959470600506702, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000002644158121306252,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0027580566374959575, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009757438524957824,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.011673848076093063, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000004763688428394072,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.006285142617043907, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000018104335893682434,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00015000566811688472, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0011658589388813725, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0004201450662042802, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00006186877195886975, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000810589354484692, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000012319063460158412, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007719309269329318, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000003262058147770815, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000021160882364794107, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000004013501541520475, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000010105887169513732, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9896306257947752, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000046662088208165306,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.042240575617668474, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003286324031273604,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.07656104330702411, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000059564623067035655,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.07843106879009798, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000008977801822207313,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.04555780832201826, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000011718742241276597,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.009500090396433842, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000009536362313754382,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.006409110938026089, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000005945376677137861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.005580930163485854, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000001267536047077312,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0011554780650382228, dtype=xp.float64, device=device),
                    xp.full((), 0.0006197799778151874, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0004300885646315529, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00004031518970197249, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00005298638717718364, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00002046052573099886, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000016894080249633399, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000029414794281180718, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000046850816903346863, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000022427873636330325, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005211081648156019, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9938568063952132, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003254802273021928,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.02643347677803051, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008017209501511224,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.05121486125743411, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000003982295695071489,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.057341370198175555, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004924995980679862,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03847783196033787, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000026191199095440083,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.012617908709809179, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000059798955521382685,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.002111689147671669, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000003620368262557004,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0041732347567013835, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000004956517039421784,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0015689057679190172, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00013596121928235853, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.000331601553434919, dtype=xp.float64, device=device),
                    xp.full((), 0.0000945659840776163, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000019705727102446582, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000019210051079427608, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000027185459969368395, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000016761075624526843, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000007277169286994964, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000020309522585305568, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000033158472578221465, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9964637508747902, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001068842421162785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.01603271410867742, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000013304219921159291,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.03306747284914718, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000001809653765692749,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.04012353713135156, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000014861450285630003,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.030354906716990575, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000001455875597821553,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.013005736902111754, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006949357719163098,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0008468023290043447, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000003467733444874842,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0025975955090061908, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000003124151490175394,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0015208428262608194, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00019196494639611635, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00019118651761343625, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001031073898790057, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000006475511124269651, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000012486056282822075, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004532849963617212, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000029936400276303323, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000006072211496599795, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000011368403769081085, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000010447906616345105, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9980225088163892, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005888411957796996,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.009425146402332227, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000005277070813275877,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.02061750775510175, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006887844528247329,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.026925483342079306, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000006989040781671626,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.022577244820365324, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000015361222663391815,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.011677444215195868, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000005135515665257373,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0024942044548162336, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000054140053889717245,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.001221466076500775, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000032838001743673516,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0012024616437612684, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00034702267306435485, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00006194853942516802, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00008142415195467204, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000020299746425796616, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004651247808735335, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004130411926553033, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000006288308886643379, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000003109241208874671, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014888121814398043, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005178376220027119, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9989259267092776, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000144485056626703,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0053702865406233535, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000029738890802775398,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.012418787625191505, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000687711849772228,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.01735553540862912, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000031057149562823413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.015927741941163583, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000023828141196520885,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.009526500672987579, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000021397486477489272,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0030959464177843033, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000028740148649390474,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00022267841991336604, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000004420496407889336,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.000792153051037623, dtype=xp.float64, device=device),
                    xp.full((), -0.000363780069577846, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00002742107310613032, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000047998332920283115, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00002265406542102718, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000012906237947717483, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002560958028117427, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000009494270959788154, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000021216098429023817, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000011124918970256132, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000019368229134140708, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9994334567454198, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000028334248938079584,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0029657539001367375, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000008485652112637832,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.007229025131583297, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000002268430987493522,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.010758581205443946, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000036203597822810243,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.01070234580027371, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000004807056454719074,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.007207212793633683, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000016033982527993237,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0030019015147543784, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000004524439853243974,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00037460693738639847, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000001086781876401801,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0004149885078346731, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0002976256795689143, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007131678406367684, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00001709608190123969, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000017750856613471567, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004245585321146214, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000008623983978283523, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000008059235920405876, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014499835487522694, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000004735334637140381, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000003101799767013176, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9997098311383266, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002828981513568499,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0015874536692229567, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000006703415465223938,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.004067850027383827, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000023953765706777317,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.006420092573706385, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000020616508387012822,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.006869793600933364, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000002167284294114656,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.005115510668844783, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000408263625733463,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0025375537360560214, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000016304658262594706,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0006398731117922579, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000016970524266382113,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00013384280262723213, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00020063581212233513, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000790315776901395, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.000003990215803782263, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00001027032682645226, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004611601581924312, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000033384102303412297, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000045689689460528506, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000018456046156179448, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000005355819755164073, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000220556574926082, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9998557114825746, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005179809999505048,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0008235601143850599, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000017129077228030837,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0022133178074098484, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000008669197656133661,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0036910077001476253, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000005053142520206048,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.004222018994603422, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000036543804602901523,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.003431368109154391, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000017635196679395413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0019480621992232295, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000030917075773736307,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0006788410674620295, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000033700542521704284,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00003865444236750147, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00010891158225924764, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00006541187632939379, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000014140726109588021, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003577023337289291, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000003473166585870731, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000008617788030443542, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000012121715994550025, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014462779462305458, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000003120556031668923, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000018700021465087523, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999303492456073, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000047859074825595774,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0004141120318701683, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000009806619601262272,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0011646900896348483, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000008179122622960157,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.002045756574108618, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000075785776578028,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.002488615152461961, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000011462561151882857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.002185965074287121, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000021782916389371365,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0013857115498209862, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000016867453514529462,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0005930503348473114, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000301443124371654,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00012005032744216182, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000040283888235626205, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00004400196756685437, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000015909097158055486, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007904244500351494, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000001901580021006396, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000008682454772037458, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009016325136076867, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000678076975840447, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000003292960118971144, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009943391482784688, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999673647128524, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002530387052943458,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00020182208573230978, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000025288151520683048,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0005928523768386599, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000038311384616667796,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.001093728542731606, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000008676092589726504,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0014087963381908262, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000006566155659001635,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.001327217134554739, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000006738721916543549,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0009238877540672949, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000008050997578235096,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0004594017139363037, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000013356173591614666,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00013939718637183868, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000016672745051132463, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000023802198250074533, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00001298536443885526, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002751024266181356, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000588017963193255, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000609514544081271, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000001659303061232654, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000000821321943840103, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000021815113562734256, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000011207930792120734, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999851585892071, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009829334083526712,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0000953340029043727, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000006093281045312093,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0002919603838946414, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000017615690452942103,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0005643077828167686, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000054181703636115916,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0007667761644732965, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000026419896563160215,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0007700084666347576, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000002762238933913627,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0005815766658301026, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000001374236859208932,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.000325544233402588, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000021718624438411193,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0001246212324495486, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000021511404477661886, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000008979150526149725, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000008519802275727711, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000029881717615837882, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000002063780246568901, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000003037626100048036, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014958465396614003, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000020754093134957635, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000008649583259291588, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000000524464677135115, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999993449849224, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003361347945844607,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00004364708704085379, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000019580662999445574,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00013912508994272146, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000006575646384344205,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0002810917871146652, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000002420291288303009,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00040161500573309046, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000019356583485770227,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00042773159617529076, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000001834563309252098,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), -0.000347367486074089, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000002574670238559162,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00021451167572811896, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000026584831743029053,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00009650310172282537, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002664576010653398, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000016943490480131223, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000445841051921104, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000023428587237324386, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000005201516287906606, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000007211488142461032, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009503965692111817, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000002673445545620225, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000000545484235829976, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000014390771610737487, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999971946873958, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000004197440018386497,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00001936827746725363, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000008258933746231307,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00006415741911027765, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000053110411650507515,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0001352248747127786, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000011148386793875972,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00020258039237294702, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000001195252690215343,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0002278515574803212, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000008339411951268481,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00019756465675173547, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000010594551448955795,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00013273046502567315, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000007828300112125447,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00006758213275972767, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000023939257304252204, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000003845156584764905, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000016015000704477618, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000014667610605860533, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000005216313874025607, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005340545002910403, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000004098728774803029, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000002077710904672465, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000000450741273483424, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000013013806920496602, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999988341746511, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000048685282324006045,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000008330192337095466, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000633787384038171,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00002863503615876566, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000004845782728362508,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00006284522708480614, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000006582895033168724,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00009847022199908869, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000006735175324735595,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full((), 0.0001165429871233051, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000006153752013573861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00010728011354569677, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000005242317736170251,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00007761606696492717, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000052077715325144054,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00004371271178819247, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00001829964181724425, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000048098549867797416, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000011672524060117034, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000007220784328564323, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000003835145753502768, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009313511991544813, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000000480559808733018, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000015642574182699395, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004692417504144012, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014579572719129035, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999529912161, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000044789324442289504,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000034725408019520497, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000003750650535079162,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000012370926606954177, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000004777240728602702,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000028223437090865486, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000007837316567633812,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00004614935511578609, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000027991734278701144,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00005729579991273553, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000015682028820279313,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000055732267698830484, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000020170979699413646,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00004308562964280114, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000002927670795728415,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000026430510108013365, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000012546392516076923, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004240547315084217, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006936720992397698, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000023063932660141208, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000022423366315290487, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000008371276335126353, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000011997594435202303, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000005424779425580018, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000031775546607034507, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005320246691135476, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999998160959875, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012008251562550133,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000014030333138998202, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000938423595624857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000005173685345005587, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000300941992811674,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00001225096536850546, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000007754216671767946,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000020863155616513416, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000046898514901872317,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00002709786492380565, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000006408514542978806,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000277442841377742, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000008588518991894453,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00002277871247282028, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000009595236064533003,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000015053921817072805, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000790665850816375, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000031549078820540035, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000008214054833819739, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000002680586760848788, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000010063211288499622, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000005656824892517797, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000015342773155603603, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000023231159859586857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000014880404795462096, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000015013232834409785, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999302015868, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000025272105766689426,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000005494357401381652, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000004996426476458742,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000020947237592767544, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000019994044322614925,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000005140944308115696, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000418957714491545,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000009101683834253295, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000007148138382038683,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000012337784554801565, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000004779681940595178,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000013252152182592777, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000019562856563927773,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000011497812304895332, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000006363078433144846,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000008119105456833958, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004643000841643163, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000020968916157834457, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006937633688867253, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000001231180785595651, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000025625007010768517, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000003022040770551789, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000012174902276787653, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000013806579742444001,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000003225302069465647, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000001969062353144137, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999743008093, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000005150733041349465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000020854228461413665, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000006651554887714882,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000008211352456681631, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000003998392449119438,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000002085965925007549, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000020762210016015212,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000003833033666302558, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000011143246249721339,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000054112382469242646, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000033874944618578987,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000006080107888074082, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000021324860475624498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000555173131529185, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000021457785110724764,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000004162105251759977, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000025623387839834745, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000001277911970032952, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000004955769955827872, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000013159930627817834, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000009829790339142534, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000011807809173959167, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000007424902424868279, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004412316396087622, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000023324368310513424,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000011533367322804092, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999908210709, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003646274373650921,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000007671841912446446, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000049597438631700676,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000003116685776931369, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000025345931901711696,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000008185295915440909, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000006329960831018677,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000015587487069262223, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000005716294671938073,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000002287407771291884, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000013745046934570182,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000026818650351107674, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000014867578272400344,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000025682581606840726, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000016019054526201731,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000002033701829777735, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000013365972873056102, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000007244383042577383, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000031638055478621786, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000001044525099854131, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000002066511774837802, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000001754781545487185, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000003523155398127494, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004914730565705293, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000003665823738005618,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000017965401924119215, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999996819877, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000021183250933961244,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000027354794758006753, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000016350720733890876,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000011454820304915329, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000005354075319350005,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000031066213525955066, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000012080940902998423,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000006122661113499664, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000036569171607008696,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000009323470959333287, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000510901470387761,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000011381301917136133, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000004983312276607147,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000001139704075577995, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000737539827252978,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000009492426630394869, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000006617139078546686, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000038543114645060835, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000018517280171045183, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000007083659317885185, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000019520956543725228, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000002320898910468932, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000011122603328392671,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000001159376688481685, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000029830068432645293,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000010860312116856664, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999989312964, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000038689675291216215,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000009453564107008231, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000006058207448166842,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000040768495211473, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000012684358112672886,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000011405823569731546, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000048234403275930614,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000023234857231851215, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000001126380153582753,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000003665838165402388, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000003625661652902727,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000046500461699165674, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000015369531144878309,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000004856702562837107, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000004958036443562756,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000042396939855763937, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000031186812378481697, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000019361391925868397, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000010077794824170382, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000004309870182863455, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000014382060350969389, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000031784722978809945,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000004615743251539343,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000005303427103467398, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000001806285428006064,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000009897163929835521, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999996516503, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001680023973865754,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000003166547331952291, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000012362958353396321,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000014051553785538291, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000010918872758534294,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000004051366417156668, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000008211662196050072,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000008520584111881747, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000002591337288377456,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000139086268734431, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000012302304758372587,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000018301021487132808, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000011666525713535719,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000019891502987033094, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000011285693556881632,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000001814548866468871, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000014025675741333956, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000000922192258370555, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000051453042240786186, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000002408114434313335, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000000918385346246615, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000026599847910480984,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000000042871796958262, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000018144139118029375, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000008446418336935521,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000009393014442613698, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999998898706, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000029269750388241815,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000010280274043253105, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000010258127718643947,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000000469037503223423, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000026868263357192776,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000013923881588270678, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000010215719583347293,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000030200396529164405, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000030341404427383643,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000005093855918924384, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000126491032253105,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000006941561969253115, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000001906238391945843,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000007835999014937245, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000004612417273921599,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000007450458811574866, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000006030270931051332, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000041780962123189093, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000024791491157788154, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000012521419454751683, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000005292833687735786, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000017974018642994245,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000004388569115026798, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000019609621485792536,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000026806097976373242,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000008406465661863257, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999999966232, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000020091072344248352,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000032348317508052715,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000005709458130156454,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000001516327383189971, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000005724196939268177,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000004630695347441817, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000031895353117280617,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000010347749759503435, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000095551086975915,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000018012822194836395, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000006932449162267059,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000025385634743564235, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000008730888535249113,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000002970985077088398, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000025406646076718254,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000029376452498564803, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000002482355592494138, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000018049603198922722, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000011321148151594448, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000061098730118000125,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000028095758691191773, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000010723493053854654,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000000324471222909305, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000000495654563872958, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000021419293251775755,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000023237362586541578, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999899583, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000066451054161579446,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000009865679436750351,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000001503844304548703,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000004747858228936106,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000002909474470625014,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000014903855836611663, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000004517008605186782,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000034279783697201445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000018396133131921812,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000006151742686612928, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000019173214708773629,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000008954292994516636, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000007191642219308645,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000001084745222779003, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000036817902524769484,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000011132063890824609, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000009795897061687956, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000000744951765515685, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000049153626998197916, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000028136920986472643,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000013901137154059322, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000006135920698166508,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000020304166773597606,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000003650581144832584, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000008114058153745852,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000019965251617265346, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999999997104, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009826339493232492,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000002916289271117541,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000012458839809526398,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000001439917827614286,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000001136081942872994,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000004642519873526439, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000001458180729223178,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000010981248328563634,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000004760201513874023,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000002029520948685525, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000002005281926351588,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.000000003047419939283611, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000005692965891013187,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000003815819569420859, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000004101960638265388,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000040571337221623465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000037096123626722907, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000029419742668831344,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000002034062809659076, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000012280018140217574,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000006460366575690942, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000031918886316037634,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000011339203389309166,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000032220053017594424, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000008232123170432238,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000017557475143102289, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.99999999999919, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000041294737322387633,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000008355308652070829,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000004406543999681489,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000004229875005110857,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000006011567129257003,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000013997317853846782,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000003763866713866672,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000034020752482512714,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000021442715830611524,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000006469282842093421, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000036707055834688105,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000010009694729832743,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000006457321362004817,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000012938003009913775, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000008168505286293334,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000014229725473977753,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000013492718351282079, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000011131648670418914,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000008038276962430053, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000005095559532467125,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000002835149788401815, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000014073142054539327,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000005794437167118883,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000003487139925998161, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000005870244900843723,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000001990446853148911, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999997803, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002346911712718253,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000023201854169034982,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000001669555100751534,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000012035961850186897,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000004874032817501779,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000040850972926261856,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000023482892023864046,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000010194522374409617,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000015011931940262901,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000019928104739112077,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000001245640166582456,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000003174047514484875,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000006178245064947623,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000000422991316756468, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000011318907050654834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000004805515602953351,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000004717208478951883, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000000000403978822688431, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000030383495526400123,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000020154808384113582,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000001179493762245256, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000453023644037272,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000027477651288363966,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000019995237638378988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000035141718894942436,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000010718517581165633, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999423, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005171334842093867,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000006244694333342759,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000004408954172132678,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000033174938645883407,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000012791582233401553,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000011541300959305615,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000007186826592793183,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002955074938495945,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000025356592366518112,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000000593329521552471, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000019434430326101943,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000009718856960553711,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000104434892146743,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000013339147120962286,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000037600195926620076,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000015633442570528105,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000015862424420319577,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000001407454314089536,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000010999063706466391,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000007607872806948788,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000004665494312770172,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002157261407615398,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000012199421927545447,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000004921726894446402,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000018696738560924807,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000026247908184118332, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999852, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000027861467917110073,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000001629025847446949,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000036947762587336005,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000008857828045492785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000003739620197384028,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000031566618049095696,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000012859109138346983,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000008286913347248204,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000035107017144745846,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000001707703798879182,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000040214767367077843,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000028742287795272965,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000012250736785434612,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000004058723568483742,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000020571538449008263,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000004901421200063233,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000051333543477402905,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000047111485304175834,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000038176197496951325,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000002750063642738872,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000017586736428461324,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000003086926258500746,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000005101691341280964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000012479228520238045,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000009078090332975379,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.00000006713241235818896, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999963, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000185622823809438,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000004118822368239712,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000876168588705423,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000229109494233334,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000027538879702620627,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000008358849665544811,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000005619586023132011,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000022484352318183393,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000018570715160597738,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004752002900829905,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000026532861822093285,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000008211422650547216,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000005141632088406669,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000011918867449722791,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000008844826490224837,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000001481508402450954,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000015995532977348398,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000015161534053847748,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000012716073581425988,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000009374961590723108,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000006329414689292152,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000031102053234870126,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000002018346449240015,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000034965198966774965, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000040822830171533484,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000018849605120444098, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999991, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001395252447367525,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000001009360830617358,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000776712115876026,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000005740739724136226,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000002390787072282813,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000021430517843810727,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000053565363058944055,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000005902945521027841,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000003792430221814909,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000012786285525026959,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000002812036853452612,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000002266654750490405,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000012546478914963295,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000003378878599473075,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000001556977096732069,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000043186309826595696,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004801265913374001,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000004693874739577593,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004068033540998928,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000030695969229508697,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000002178171551828261,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000019001950159272878,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000007578902024633271,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000002258423765369555, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000017160377823868072,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.00000012173774212844132, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999999999998, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000018738728654048252,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000023974421125110683,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000010976858906076976,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000139351322789706,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000030221994468751073,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000005319949021017399,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000002951720758493802,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000001499659743302513,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000006464770655281349,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000003327110432549603,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000007131392605203523,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000006046367199753878,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000012734213572762082,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000009249119232091348,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000009760262374250483,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000121444745286981,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000013888175331704227,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000013987120669047127,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000012508033595711718,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000009551112659396687,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000007176627352598861,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000010925401093866823,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000002708020620365338,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000013389072918696555, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000006785683314544166,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), -0.0000000721677711056978, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000045844734362343966,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000005519225130576564,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000034744751490836405,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000032770399212798267,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000019600974178793977,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000012787642184046795,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000006517639424349667,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000036870966093499917,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000022013133240336773,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000008373225181675894,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000935810851480511,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000015588782401872947,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000010179241154197424,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000024451630830129224,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000050653408683670785,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000032954944683632686,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000003872772363441094,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000040124949155664023,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000003698545281021447,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000032712484364306393,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000022662772391666276,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004980136447962663,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000922605157823058,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000006569620294004132,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000025355436145020103,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.000000035404049486391726, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)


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


def two_sum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = xp.asarray(a, copy=True)
    b = xp.asarray(b, copy=True)
    hi[0] = (a) + (b)
    aa: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    aa = (hi[0]) - (b)
    bb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    bb = (hi[0]) - (aa)
    da: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    da = (a) - (aa)
    db: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    db = (b) - (bb)
    lo[0] = (da) + (db)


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


def cr_erf_fast[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    z = xp.asarray(z, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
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
                lambda z: utils._cast_bool(
                    xp, (z) < (xp.full((), 0.0625, dtype=xp.float64, device=device))
                ),
                cond_0,
                ...,
                z=z,
            )
            if xp.any(cond_0):
                c0: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
                c0 = xp.stack(
                    [
                        xp.full(
                            (), 1.1283791670955126, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000015335458324517626,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (), -0.37612638903183754, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000013488819958138915,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (), 0.11283791670954989, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.02686617064150544, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.005223974478269176, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0008537735898387047, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                )
                z2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    hi_z2h: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    hi_z2h = [z2h]
                    lo_z2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    lo_z2l = [z2l]
                    utils._apply_where_else_fill_with_out(
                        xp,
                        cond_0,
                        lambda hi_z2h, lo_z2l, z: a_mul(
                            xp, device, hi_z2h, lo_z2l, z, z
                        ),
                        0,
                        ...,
                        hi_z2h=hi_z2h,
                        lo_z2l=lo_z2l,
                        z=z,
                    )
                    z2h = utils._apply_where_with_out(
                        xp, cond_0, lambda hi_z2h: hi_z2h[0], z2h, ..., hi_z2h=hi_z2h
                    )
                    z2l = utils._apply_where_with_out(
                        xp, cond_0, lambda lo_z2l: lo_z2l[0], z2l, ..., lo_z2l=lo_z2l
                    )

                z4 = utils._apply_where_with_out(
                    xp, cond_0, lambda z2h: (z2h) * (z2h), z4, ..., z2h=z2h
                )
                c9: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                c9 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda c0, z2h: utils.mul_add_float64(
                        xp,
                        utils._index_flat(xp, c0, 7),
                        z2h,
                        utils._index_flat(xp, c0, 6),
                    ),
                    c9,
                    ...,
                    c0=c0,
                    z2h=z2h,
                )
                c5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                c5 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda c0, z2h: utils.mul_add_float64(
                        xp,
                        utils._index_flat(xp, c0, 5),
                        z2h,
                        utils._index_flat(xp, c0, 4),
                    ),
                    c5,
                    ...,
                    c0=c0,
                    z2h=z2h,
                )
                c5 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda c9, z4, c5: utils.mul_add_float64(xp, c9, z4, c5),
                    c5,
                    ...,
                    c9=c9,
                    z4=z4,
                    c5=c5,
                )
                if True:  # scope
                    hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    hi_th = [th]
                    lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    lo_tl = [tl]
                    utils._apply_where_else_fill_with_out(
                        xp,
                        cond_0,
                        lambda hi_th, lo_tl, z2h, c5: a_mul(
                            xp, device, hi_th, lo_tl, z2h, c5
                        ),
                        0,
                        ...,
                        hi_th=hi_th,
                        lo_tl=lo_tl,
                        z2h=z2h,
                        c5=c5,
                    )
                    th = utils._apply_where_with_out(
                        xp, cond_0, lambda hi_th: hi_th[0], th, ..., hi_th=hi_th
                    )
                    tl = utils._apply_where_with_out(
                        xp, cond_0, lambda lo_tl: lo_tl[0], tl, ..., lo_tl=lo_tl
                    )

                utils._apply_where_else_fill_with_out(
                    xp,
                    cond_0,
                    lambda h, l, c0, th: fast_two_sum(
                        xp, device, h, l, utils._index_flat(xp, c0, 2), th
                    ),
                    0,
                    ...,
                    h=h,
                    l=l,
                    c0=c0,
                    th=th,
                )
                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda l, tl, c0: (l[0]) + ((tl) + (utils._index_flat(xp, c0, 3))),
                    l[0],
                    ...,
                    l=l,
                    tl=tl,
                    c0=c0,
                )
                h_copy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                h_copy = utils._apply_where_with_out(
                    xp, cond_0, lambda h: h[0], h_copy, ..., h=h
                )
                if True:  # scope
                    hi_th_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    hi_th_0 = [th]
                    lo_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    lo_tl_0 = [tl]
                    utils._apply_where_else_fill_with_out(
                        xp,
                        cond_0,
                        lambda hi_th_0, lo_tl_0, z2h, h: a_mul(
                            xp, device, hi_th_0, lo_tl_0, z2h, h[0]
                        ),
                        0,
                        ...,
                        hi_th_0=hi_th_0,
                        lo_tl_0=lo_tl_0,
                        z2h=z2h,
                        h=h,
                    )
                    th = utils._apply_where_with_out(
                        xp, cond_0, lambda hi_th_0: hi_th_0[0], th, ..., hi_th_0=hi_th_0
                    )
                    tl = utils._apply_where_with_out(
                        xp, cond_0, lambda lo_tl_0: lo_tl_0[0], tl, ..., lo_tl_0=lo_tl_0
                    )

                tl = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda tl, z2h, l, c0: (
                        (tl)
                        + (
                            utils.mul_add_float64(
                                xp, z2h, l[0], utils._index_flat(xp, c0, 1)
                            )
                        )
                    ),
                    tl,
                    ...,
                    tl=tl,
                    z2h=z2h,
                    l=l,
                    c0=c0,
                )
                utils._apply_where_else_fill_with_out(
                    xp,
                    cond_0,
                    lambda h, l, c0, th: fast_two_sum(
                        xp, device, h, l, utils._index_flat(xp, c0, 0), th
                    ),
                    0,
                    ...,
                    h=h,
                    l=l,
                    c0=c0,
                    th=th,
                )
                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda l, z2l, h_copy, tl: (
                        (l[0]) + (utils.mul_add_float64(xp, z2l, h_copy, tl))
                    ),
                    l[0],
                    ...,
                    l=l,
                    z2l=z2l,
                    h_copy=h_copy,
                    tl=tl,
                )
                if True:  # scope
                    lo_tl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    lo_tl_0_1 = [tl]
                    utils._apply_where_else_fill_with_out(
                        xp,
                        cond_0,
                        lambda h, lo_tl_0_1, z: a_mul(
                            xp, device, h, lo_tl_0_1, h[0], z
                        ),
                        0,
                        ...,
                        h=h,
                        lo_tl_0_1=lo_tl_0_1,
                        z=z,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda lo_tl_0_1: lo_tl_0_1[0],
                        tl,
                        ...,
                        lo_tl_0_1=lo_tl_0_1,
                    )

                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                    l[0],
                    ...,
                    l=l,
                    z=z,
                    tl=tl,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full(
                            (),
                            0.0000000000000000000024881592825595072,
                            dtype=xp.float64,
                            device=device,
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

        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: xp.floor(
                (xp.full((), 16, dtype=xp.float64, device=device)) * (z)
            ),
            v,
            ...,
            z=z,
        )
        i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: xp.astype(
                (xp.full((), 16, dtype=xp.float64, device=device)) * (z), xp.uint32
            ),
            i,
            ...,
            z=z,
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, v: (
                ((z) - (xp.full((), 0.03125, dtype=xp.float64, device=device)))
                - ((xp.full((), 0.0625, dtype=xp.float64, device=device)) * (v))
            ),
            z,
            ...,
            z=z,
            v=v,
        )
        c: utils.ShapedArray[tuple[typing.Literal[13]], Device, utils.float64]
        c = utils._index_flat(
            xp,
            utils.Constant.eval(xp, device, C),
            xp.astype(
                (i) - (xp.full((), 1, dtype=xp.uint32, device=device)), xp.uint64
            ),
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
        z4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4_0 = utils._apply_where_with_out(
            xp, cond, lambda z2: (z2) * (z2), z4_0, ..., z2=z2
        )
        c9_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c9_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c, z: utils.mul_add_float64(
                xp, utils._index_flat(xp, c, 12), z, utils._index_flat(xp, c, 11)
            ),
            c9_0,
            ...,
            c=c,
            z=z,
        )
        c7: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c7 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c, z: utils.mul_add_float64(
                xp, utils._index_flat(xp, c, 10), z, utils._index_flat(xp, c, 9)
            ),
            c7,
            ...,
            c=c,
            z=z,
        )
        c5_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c5_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c, z: utils.mul_add_float64(
                xp, utils._index_flat(xp, c, 8), z, utils._index_flat(xp, c, 7)
            ),
            c5_0,
            ...,
            c=c,
            z=z,
        )
        c3h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c3l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            hi_c3h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_c3h = [c3h]
            lo_c3l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_c3l = [c3l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_c3h, lo_c3l, c, z: fast_two_sum(
                    xp,
                    device,
                    hi_c3h,
                    lo_c3l,
                    utils._index_flat(xp, c, 5),
                    (z) * (utils._index_flat(xp, c, 6)),
                ),
                0,
                ...,
                hi_c3h=hi_c3h,
                lo_c3l=lo_c3l,
                c=c,
                z=z,
            )
            c3h = utils._apply_where_with_out(
                xp, cond, lambda hi_c3h: hi_c3h[0], c3h, ..., hi_c3h=hi_c3h
            )
            c3l = utils._apply_where_with_out(
                xp, cond, lambda lo_c3l: lo_c3l[0], c3l, ..., lo_c3l=lo_c3l
            )

        c7 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c9_0, z2, c7: utils.mul_add_float64(xp, c9_0, z2, c7),
            c7,
            ...,
            c9_0=c9_0,
            z2=z2,
            c7=c7,
        )
        if True:  # scope
            hi_c3h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_c3h_0 = [c3h]
            lo_tl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1_2 = [tl]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_c3h_0, lo_tl_0_1_2, c3h, c5_0, z2: fast_two_sum(
                    xp, device, hi_c3h_0, lo_tl_0_1_2, c3h, (c5_0) * (z2)
                ),
                0,
                ...,
                hi_c3h_0=hi_c3h_0,
                lo_tl_0_1_2=lo_tl_0_1_2,
                c3h=c3h,
                c5_0=c5_0,
                z2=z2,
            )
            c3h = utils._apply_where_with_out(
                xp, cond, lambda hi_c3h_0: hi_c3h_0[0], c3h, ..., hi_c3h_0=hi_c3h_0
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda lo_tl_0_1_2: lo_tl_0_1_2[0],
                tl,
                ...,
                lo_tl_0_1_2=lo_tl_0_1_2,
            )

        c3l = utils._apply_where_with_out(
            xp, cond, lambda c3l, tl: (c3l) + (tl), c3l, ..., c3l=c3l, tl=tl
        )
        if True:  # scope
            hi_c3h_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_c3h_0_1 = [c3h]
            lo_tl_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_0 = [tl]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_c3h_0_1, lo_tl_0_0, c3h, c7, z4_0: fast_two_sum(
                    xp, device, hi_c3h_0_1, lo_tl_0_0, c3h, (c7) * (z4_0)
                ),
                0,
                ...,
                hi_c3h_0_1=hi_c3h_0_1,
                lo_tl_0_0=lo_tl_0_0,
                c3h=c3h,
                c7=c7,
                z4_0=z4_0,
            )
            c3h = utils._apply_where_with_out(
                xp,
                cond,
                lambda hi_c3h_0_1: hi_c3h_0_1[0],
                c3h,
                ...,
                hi_c3h_0_1=hi_c3h_0_1,
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda lo_tl_0_0: lo_tl_0_0[0], tl, ..., lo_tl_0_0=lo_tl_0_0
            )

        c3l = utils._apply_where_with_out(
            xp, cond, lambda c3l, tl: (c3l) + (tl), c3l, ..., c3l=c3l, tl=tl
        )
        c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            hi_th_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0_1 = [th]
            lo_tl_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1_2_3 = [tl]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_th_0_1, lo_tl_0_1_2_3, z, c3h: a_mul(
                    xp, device, hi_th_0_1, lo_tl_0_1_2_3, z, c3h
                ),
                0,
                ...,
                hi_th_0_1=hi_th_0_1,
                lo_tl_0_1_2_3=lo_tl_0_1_2_3,
                z=z,
                c3h=c3h,
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda hi_th_0_1: hi_th_0_1[0], th, ..., hi_th_0_1=hi_th_0_1
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda lo_tl_0_1_2_3: lo_tl_0_1_2_3[0],
                tl,
                ...,
                lo_tl_0_1_2_3=lo_tl_0_1_2_3,
            )

        if True:  # scope
            hi_c2h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_c2h = [c2h]
            lo_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_c2l = [c2l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_c2h, lo_c2l, c, th: fast_two_sum(
                    xp, device, hi_c2h, lo_c2l, utils._index_flat(xp, c, 4), th
                ),
                0,
                ...,
                hi_c2h=hi_c2h,
                lo_c2l=lo_c2l,
                c=c,
                th=th,
            )
            c2h = utils._apply_where_with_out(
                xp, cond, lambda hi_c2h: hi_c2h[0], c2h, ..., hi_c2h=hi_c2h
            )
            c2l = utils._apply_where_with_out(
                xp, cond, lambda lo_c2l: lo_c2l[0], c2l, ..., lo_c2l=lo_c2l
            )

        c2l = utils._apply_where_with_out(
            xp,
            cond,
            lambda c2l, z, c3l, tl: (c2l) + (utils.mul_add_float64(xp, z, c3l, tl)),
            c2l,
            ...,
            c2l=c2l,
            z=z,
            c3l=c3l,
            tl=tl,
        )
        if True:  # scope
            hi_th_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0_0 = [th]
            lo_tl_0_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_0_1 = [tl]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_th_0_0, lo_tl_0_0_1, z, c2h: a_mul(
                    xp, device, hi_th_0_0, lo_tl_0_0_1, z, c2h
                ),
                0,
                ...,
                hi_th_0_0=hi_th_0_0,
                lo_tl_0_0_1=lo_tl_0_0_1,
                z=z,
                c2h=c2h,
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda hi_th_0_0: hi_th_0_0[0], th, ..., hi_th_0_0=hi_th_0_0
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda lo_tl_0_0_1: lo_tl_0_0_1[0],
                tl,
                ...,
                lo_tl_0_0_1=lo_tl_0_0_1,
            )

        utils._apply_where_else_fill_with_out(
            xp,
            cond,
            lambda h, l, c, th: fast_two_sum(
                xp, device, h, l, utils._index_flat(xp, c, 2), th
            ),
            0,
            ...,
            h=h,
            l=l,
            c=c,
            th=th,
        )
        l[0] = utils._apply_where_with_out(
            xp,
            cond,
            lambda l, tl, z, c2l, c: (
                (l[0])
                + (
                    (tl)
                    + (utils.mul_add_float64(xp, z, c2l, utils._index_flat(xp, c, 3)))
                )
            ),
            l[0],
            ...,
            l=l,
            tl=tl,
            z=z,
            c2l=c2l,
            c=c,
        )
        if True:  # scope
            hi_th_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0_1_2 = [th]
            lo_tl_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1_2_3_4 = [tl]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda hi_th_0_1_2, lo_tl_0_1_2_3_4, z, h: a_mul(
                    xp, device, hi_th_0_1_2, lo_tl_0_1_2_3_4, z, h[0]
                ),
                0,
                ...,
                hi_th_0_1_2=hi_th_0_1_2,
                lo_tl_0_1_2_3_4=lo_tl_0_1_2_3_4,
                z=z,
                h=h,
            )
            th = utils._apply_where_with_out(
                xp,
                cond,
                lambda hi_th_0_1_2: hi_th_0_1_2[0],
                th,
                ...,
                hi_th_0_1_2=hi_th_0_1_2,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda lo_tl_0_1_2_3_4: lo_tl_0_1_2_3_4[0],
                tl,
                ...,
                lo_tl_0_1_2_3_4=lo_tl_0_1_2_3_4,
            )

        tl = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, l, tl: utils.mul_add_float64(xp, z, l[0], tl),
            tl,
            ...,
            z=z,
            l=l,
            tl=tl,
        )
        utils._apply_where_else_fill_with_out(
            xp,
            cond,
            lambda h, l, c, th: fast_two_sum(
                xp, device, h, l, utils._index_flat(xp, c, 0), th
            ),
            0,
            ...,
            h=h,
            l=l,
            c=c,
            th=th,
        )
        l[0] = utils._apply_where_with_out(
            xp,
            cond,
            lambda l, tl, c: (l[0]) + ((tl) + (utils._index_flat(xp, c, 1))),
            l[0],
            ...,
            l=l,
            tl=tl,
            c=c,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full(
                    (),
                    0.0000000000000000000018065624578158124,
                    dtype=xp.float64,
                    device=device,
                ),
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


def cr_erf_accurate_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    z = xp.asarray(z, copy=True)
    exceptions: utils.ShapedArray[
        tuple[typing.Literal[171], typing.Literal[3]], Device, utils.float64
    ]
    exceptions = xp.stack(
        [
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000006576217954228199,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000007420467337830571,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000000020859277702658307,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000006647701265177031,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000007501127616700243,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000003031026618274806,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000006719184576125862,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000007581787895569915,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000000585346045185708,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000013152435908456399,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000014840934675661142,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000000041712137199341673,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000013295402530354061,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000015002255233400486,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000006061986938685133,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000013438369152251724,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000001516357579113983,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000011706852444049265,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000026304871816912797,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000029681869351322285,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000000008337292875088384,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000026590805060708122,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000003000451046680097,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000012123443494454437,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000026876738304503448,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000003032715158227966,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000023413157210779364,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000052609743633825594,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000005936373870264457,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000000016633509231937157,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000053181610121416245,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000006000902093360194,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000024242643925582238,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000000053753476609006895,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000006065430316455932,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000004682193300300538,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000010521948726765119,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000011872747740528914,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000003293840631795744,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000010636322024283249,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000012001804186720389,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000048451343344551384,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000010750695321801379,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000012130860632911864,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000009360881465758398,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000021043897453530238,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000023745495481057828,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000006324791546857984,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000021272644048566498,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000024003608373440777,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000009663113063619806,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000021501390643602758,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000024261721265823727,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000018693721852775376,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000042087794907060475,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000047490990962115655,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000001054646535984794,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000042545288097132996,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000048007216746881555,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000019108981284915852,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000000043002781287205516,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000048523442531647454,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000371631150756194,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008417558981412095,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000009498198192423131,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000000042679888487516636,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008509057619426599,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000009601443349376311,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000364800038312416,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000008600556257441103,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000009704688506329491,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000007253160111178796,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000017018115238853198,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000019202886698752622,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000590563377537624,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000017201112514882206,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000019409377012658982,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000013070616990796922,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000034036230477706397,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000038405773397505244,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000000006883316237758336,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000034402225029764413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000038818754025317963,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000014655608129108493,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000007100041737187692,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000008011539181751224,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000012022584184423001,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000007173240647599296,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000008094135307313768,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000000036717516697296244,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000007246439558010899,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000008176731432876312,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000006132571115329613,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000002825452684614103,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000003188181946932642,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000019721522630525293,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000003220752058110543,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000036342295247519324,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000015050985147217546,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000004157799140474194,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000004691573931078709,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000000859913150077119,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000007086664818794486,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000007996444945716394,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000038710970849362035,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000011951719808500884,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000013486071642875166,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000016286670821213389,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000013594204216384413,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000001533941683101015,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000001413744492936136,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000016176867608580597,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000001825364039838455,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000018734757602637843,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000021584917350280946,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000024355971061535492,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000008312990233459977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000030078453403155655,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000033939900198573964,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000026862829007939393,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000006467736153893325,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000007298058734323684,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000000025799717640268603,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000008563023642000484,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000009662337484979688,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000052501555990719644,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000001250415666982057,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000014109429888323932,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000009585422447772874,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000013187235922832266,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000014880202286897495,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000026002593092962924,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000002121595019470663,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000023939636209842945,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000000015771486554730876,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000002414801970860215,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000027248122365798515,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000000005567266247312044,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000026568355314825033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000029979178641239906,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000002871901503392346,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000028617145430784643,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000003229099072583993,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000001348100455876584,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000004911809902036148,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000554238396619104,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000001046072421952686,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000005906537299585213,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000006664813638524541,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000005048709793414475,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000005947150728822259,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000006710640985979931,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000006317872232673793,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000014600430545250657,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000016474821657885817,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000006224239361112451,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000002606496993767427,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000029411169068642466,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000001807961929107324,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000003105688049544921,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000003504393694603985,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000016058872758389773,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000031346738550186217,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000003537100673641992,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000004553396342736977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000003626241080247202,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000040917748898168695,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000014983814262556199,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000408623664403944,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004610824300956386,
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
                        0.0000000000071943294220947524,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000008117931441114017,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000015116800266596737,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000008063850195275292,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000909908056692772,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000002940319542775604,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000961512544775233,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000010849507244253642,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000007965843864768203,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000011570079016408285,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000013055436123764048,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000004092541158032282,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000012386707505795179,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000013976902698444898,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000000092327388480268,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000012688567249923363,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000014317514945103923,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000003141456427466237,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000001840701657101652,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000020770094027116918,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000019862814935460015,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000001921020997052452,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000002167640072627037,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000001615587133892632,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000019593324707935703,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000022108699414572416,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000019129617907164665,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000028524498298840455,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000003218644963226296,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000001780063012413146,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000028689025908185298,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000003237209915905971,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000026051603288706826,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000028842067159400226,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000032544787718636863,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000004248424839406016,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000003783628990389237,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000004269368128773842,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000003231174267785264,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000006096229380221955,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000006878858230478042,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000034425894982767,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000006949067556377076,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000007841183061355213,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000003210615685165175,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000000861183534449219, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000009717415593181794,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000002548317469835303,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000009557941740450658,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000010784982340237148,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000008556163520692164,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000010646193180822608,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000001201294259411454, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000005185382939884116,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000001759267617269024, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000019851209286721283,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000012029296764977688,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000023022654851153497,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000025978284105272045,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000018764144670221423,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000002494276819198784, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000002814489999753168, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000009105388970452853,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000002902637007158057, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000032752751285176196,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000032531051311852155,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000040432335105421893,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (), 0.0000000004562300460998261, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000025218233698049636,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000004837001579984637, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000005457971814062743, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000005876274586828856,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000008742221678668245, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000009864540816340008, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000007291730287302142,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000013115377727637967, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000014799118996455166, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000025476828065256596,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000016148161761168272, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000001822124931819066, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000004531981433333188,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000017044993488489997, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000001923321555569078, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000000106918084488408,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000002378890469026725, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000002684290446051829, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000020919684384194454,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000002628591726693501, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000002966048143200568, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000009475085910971987,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000003874626921806542, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000004372048298833915, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000017113216429246344,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000057343975157627864, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000006470574692630989, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000024981855958560527,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000006731310383387637, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000007595470403868317, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000002508157184806617,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000007058866770828816, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000000796507820750601, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000006028541172549891,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000072593480935942455, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000008191297155506272, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000000426424143659576,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000001068384828755721, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000000012055431832088622, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000037204650215346015,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000015087269337079482, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000001702416040831941, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000007151004640991493,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000001600735092445263, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000001806236130353944, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000029289045717013704,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000003646223497845508, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000004114322633542999, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000010929976367029936,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000003793915458979823, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000000428097516563444, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000001526902267356591,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000041732254624400827, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000004708980671409923, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000193720216219684,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000875510550005634, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000009879078651986889, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000028824663414089655,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000013448066396241426, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000001517451795923596, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000009249101061795324,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000015684736630108904, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000017698330054794616, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000036095381078211296,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000018336427203032897, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000020690442454865528, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000012238773229016091,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000002074027038538104, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00000023402889022791648, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000000052673921922281304,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000000359826840819918, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000004060211109429711, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000027898228179394147,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000007336824974650833, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000008278720454020577, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000001832944763673524,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000007788748285898593, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000008788661303557078, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000001649370411394282,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000008261871509214256, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000009322523692215207, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000021085198365257124,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000009136815149891544, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000010309791868737412, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000040738325561166724,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000013753004466707905, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000015518603725194946, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000038714805985386566,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000015508168036708479, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000017499093732424335, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000003212573425170971,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000017128178686589922, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000019327080000218547, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000005349572505807952,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000022263095671247835, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002512121335044884, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000008512614964708996,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000023610151741774755, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002664120335733296, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000013449345362313243,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000027295329139631266, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000030799480760098513, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000000023328173879398708,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000003749917204454843, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004231328451820055, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000008342668937916194,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000003870001657596843, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004366829247035578, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000018587904573731628,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000043544105401790804, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.0000049134261384881375, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000000920701891666483,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000004952664322013644, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000005588483242531724, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000004452408473203516,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00000575158551488586, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006489969272693957, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000002835328732474504,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000060693420065841535, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006848519078123141, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000010989407290952018,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000006489371720243613, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000007322471856558873, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000029591361256009088,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000154219603909821, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00001740181881957677, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000019504209567750287,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00002244936920917202, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002533140052580971, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000018649941384201163,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000387864106546626, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00004376577772718583, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000002444761210792495,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.000041658920556161166, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00004700705805206622, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000007728501089574652,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00005352372195885906, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00006039505274611616, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000014820579459147435,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00005678824119994696, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000640786682371327, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000225544459279104,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00007391971986824173, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00008340947178494028, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000010263924742838256,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00013383552011617464, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00015101721181481312, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000003548874495109705,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00014622870038509463, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00016500141796992643, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000001525586131520093,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00014634995607496948, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00016513824036134493, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000004941145598310545,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00015860395303723723, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00017896539492557594, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000007725872472721213,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00016397232420320112, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001850229529528908, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000004719268213781264,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001988946457197904, dtype=xp.float64, device=device),
                    xp.full((), 0.0002244285717176582, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000386440847028297,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00022576801745268285, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00025475192316172653, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000000650530317154472,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00027711502812682127, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00031269081662326404, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000001540825931891338,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00031224330114812437, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.000352328824630471, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000011610749877772038,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00032074755111604025, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0003619248421647552, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000023968091679334706,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00039091985853017674, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00044110580189969146, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000000030475340342171814,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00039307264489601745, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004435349608128453, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000010966501820155903,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.00048801040889813696, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0005506607350123718, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000014496503886434062,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0014028303257713867, dtype=xp.float64, device=device),
                    xp.full((), 0.001582923476207768, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000010628857185021074,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0019438810245090857, dtype=xp.float64, device=device),
                    xp.full((), 0.0021934320886134624, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000010304451190053665,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003019464906865681, dtype=xp.float64, device=device),
                    xp.full((), 0.0034070909423395412, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000013246125958727326,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003215887161846503, dtype=xp.float64, device=device),
                    xp.full((), 0.003628727567804077, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000008180541403658053,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0032976715513425535, dtype=xp.float64, device=device),
                    xp.full((), 0.0037210103902403464, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000042384281945355915,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003326785275941036, dtype=xp.float64, device=device),
                    xp.full((), 0.0037538613501463475, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000000007276725434066961,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003644811460068348, dtype=xp.float64, device=device),
                    xp.full((), 0.004112711107547371, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000012663781790095274,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.003700335496668788, dtype=xp.float64, device=device),
                    xp.full((), 0.004175362428670326, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000043368086899420173,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0041756922299790635, dtype=xp.float64, device=device),
                    xp.full((), 0.004711736735244131, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000001802094942165941,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007215300953206339, dtype=xp.float64, device=device),
                    xp.full((), 0.008141453996771205, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000014474733045530126,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007733005848701945, dtype=xp.float64, device=device),
                    xp.full((), 0.008725588770091731, dtype=xp.float64, device=device),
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
                    xp.full((), 0.012218215880146037, dtype=xp.float64, device=device),
                    xp.full((), 0.013786094236715157, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000009852775259220907,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013761773028956653, dtype=xp.float64, device=device),
                    xp.full((), 0.01552751774843772, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000000939776569649218,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02067360772998311, dtype=xp.float64, device=device),
                    xp.full((), 0.02332434529727091, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000017347234759768069,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02308331462885195, dtype=xp.float64, device=device),
                    xp.full((), 0.026042105832437778, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000463408181995118,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.027941668881258333, dtype=xp.float64, device=device),
                    xp.full((), 0.031520593749636415, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000011791499763815318,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03235590208788464, dtype=xp.float64, device=device),
                    xp.full((), 0.036496989118175255, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000001913712924681231,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.045754512588796925, dtype=xp.float64, device=device),
                    xp.full((), 0.05159243379884067, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000011826289092049656,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.052928522002197186, dtype=xp.float64, device=device),
                    xp.full((), 0.05966771809620914, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000011465977485980664,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08493277571829683, dtype=xp.float64, device=device),
                    xp.full((), 0.09560643155656856, dtype=xp.float64, device=device),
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
                    xp.full((), 0.08590519197247677, dtype=xp.float64, device=device),
                    xp.full((), 0.09669570884264218, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000008954244647957977,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08658997020610325, dtype=xp.float64, device=device),
                    xp.full((), 0.09746267186787712, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000020372737731564534,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09183893003843348, dtype=xp.float64, device=device),
                    xp.full((), 0.10333852162986072, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000005320947283611633,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10351168498702427, dtype=xp.float64, device=device),
                    xp.full((), 0.11638460708499261, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000069388939039072,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10525498713678819, dtype=xp.float64, device=device),
                    xp.full((), 0.11833039542465197, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000020732932120635007,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10712593993524508, dtype=xp.float64, device=device),
                    xp.full((), 0.12041786657396797, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000006938893903907216,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11442522279049103, dtype=xp.float64, device=device),
                    xp.full((), 0.12855373739807863, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000023616646519579948,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11553116152356481, dtype=xp.float64, device=device),
                    xp.full((), 0.1297852666116616, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013877787807814434,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.1189131907810864, dtype=xp.float64, device=device),
                    xp.full((), 0.13354939440818253, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000013123567313215002,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.12089577234014279, dtype=xp.float64, device=device),
                    xp.full((), 0.1357545645064225, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000000000000000008205520318593737,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    i: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    j: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    if True:  # scope
        i = xp.full((), 0, dtype=xp.uint64, device=device)
        j = xp.full((), 171, dtype=xp.uint64, device=device)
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
                        ((i) + (xp.full((), 1, dtype=xp.uint64, device=device))) >= (j),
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
                    k = ((i) + (j)) // (xp.full((), 2, dtype=xp.uint64, device=device))
                    if True:  # scope
                        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                            (), dtype=xp.bool, device=device
                        )
                        cond_0 = utils._cast_bool(
                            xp,
                            (
                                utils._index_flat(
                                    xp, utils._index_flat(xp, exceptions, k), 0
                                )
                            )
                            <= (z),
                        )
                        if True:  # scope
                            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0 = cond_0
                            if xp.any(cond_0_0):
                                i = utils._apply_where_with_out(
                                    xp, cond_0_0, lambda k: k, i, ..., k=k
                                )

                        if True:  # scope
                            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_0_1 = ~(cond_0)
                            if xp.any(cond_0_0_1):
                                j = utils._apply_where_with_out(
                                    xp, cond_0_0_1, lambda k: k, j, ..., k=k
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
                lambda z, exceptions, i: utils._cast_bool(
                    xp,
                    (z)
                    == (utils._index_flat(xp, utils._index_flat(xp, exceptions, i), 0)),
                ),
                cond_0_0_1_2,
                ...,
                z=z,
                exceptions=exceptions,
                i=i,
            )
            if xp.any(cond_0_0_1_2):
                h[0] = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda exceptions, i: utils._index_flat(
                        xp, utils._index_flat(xp, exceptions, i), 1
                    ),
                    h[0],
                    ...,
                    exceptions=exceptions,
                    i=i,
                )
                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda exceptions, i: utils._index_flat(
                        xp, utils._index_flat(xp, exceptions, i), 2
                    ),
                    l[0],
                    ...,
                    exceptions=exceptions,
                    i=i,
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
                        return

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

        p: utils.ShapedArray[tuple[typing.Literal[15]], Device, utils.float64]
        p = xp.stack(
            [
                xp.full((), 1.1283791670955126, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    0.00000000000000001533545961316588,
                    dtype=xp.float64,
                    device=device,
                ),
                xp.full((), -0.37612638903183754, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    0.000000000000000013391897206017919,
                    dtype=xp.float64,
                    device=device,
                ),
                xp.full((), 0.11283791670955126, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    -0.00000000000000000401756909398479,
                    dtype=xp.float64,
                    device=device,
                ),
                xp.full((), -0.026866170645131252, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    0.000000000000000000460810242646118,
                    dtype=xp.float64,
                    device=device,
                ),
                xp.full((), 0.005223977625442188, dtype=xp.float64, device=device),
                xp.full((), -0.0008548327023451197, dtype=xp.float64, device=device),
                xp.full((), 0.00012055332982524353, dtype=xp.float64, device=device),
                xp.full((), -0.000014925651265067278, dtype=xp.float64, device=device),
                xp.full((), 0.000001646275630305491, dtype=xp.float64, device=device),
                xp.full(
                    (), -0.00000016607507810046507, dtype=xp.float64, device=device
                ),
                xp.full((), 0.00000005223262589242022, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(
            xp, cond_0_1, lambda z: (z) * (z), z2, ..., z=z
        )
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h[0] = utils._apply_where_with_out(
            xp, cond_0_1, lambda p: utils._index_flat(xp, p, 14), h[0], ..., p=p
        )
        if True:  # scope
            a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            a = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), 19, dtype=xp.int32, device=device),
                a,
                ...,
            )
            if True:  # scope
                break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                    (), dtype=xp.bool, device=device
                )
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                )
                while True:
                    if True:  # scope
                        cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda a: utils._cast_bool(
                                xp,
                                (a) <= (xp.full((), 11, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            a=a,
                        )
                        if xp.any(cond_0_0_1_2_3):
                            if True:  # scope
                                break_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0,
                                    ...,
                                )
                                if xp.all(break_0):
                                    break

                                cond_0_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3,
                                    ...,
                                )

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1, break_0: (cond_0_1) & (~(break_0)),
                            cond_0_1,
                            ...,
                            cond_0_1=cond_0_1,
                            break_0=break_0,
                        )

                    h[0] = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda h, z2, p, a: utils.mul_add_float64(
                            xp,
                            h[0],
                            z2,
                            utils._index_flat(
                                xp,
                                p,
                                xp.astype(
                                    (
                                        (a)
                                        // (
                                            xp.full(
                                                (), 2, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    + (xp.full((), 4, dtype=xp.int32, device=device)),
                                    xp.uint64,
                                ),
                            ),
                        ),
                        h[0],
                        ...,
                        h=h,
                        z2=z2,
                        p=p,
                        a=a,
                    )
                    a = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda a: (a) - (xp.full((), 2, dtype=xp.int32, device=device)),
                        a,
                        ...,
                        a=a,
                    )
                    if xp.all(break_0):
                        break

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                    cond_0_1,
                    ...,
                    cond_0_1=cond_0_1,
                    r_return=r_return,
                )

        l[0] = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda: xp.full((), 0, dtype=xp.float64, device=device),
            l[0],
            ...,
        )
        if True:  # scope
            a_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            a_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), 11, dtype=xp.int32, device=device),
                a_0,
                ...,
            )
            if True:  # scope
                break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                    (), dtype=xp.bool, device=device
                )
                break_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    break_0_1,
                    ...,
                )
                while True:
                    if True:  # scope
                        cond_0_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda a_0: utils._cast_bool(
                                xp,
                                (a_0)
                                <= (xp.full((), 7, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            a_0=a_0,
                        )
                        if xp.any(cond_0_0_1_2_3_4):
                            if True:  # scope
                                break_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0_1,
                                    ...,
                                )
                                if xp.all(break_0_1):
                                    break

                                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4,
                                    ...,
                                )

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1, break_0_1: (cond_0_1) & (~(break_0_1)),
                            cond_0_1,
                            ...,
                            cond_0_1=cond_0_1,
                            break_0_1=break_0_1,
                        )

                    if True:  # scope
                        if True:  # scope
                            hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            hi_th = [th]
                            lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            lo_tl = [tl]
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond_0_1,
                                lambda hi_th, lo_tl, h, z: a_mul(
                                    xp, device, hi_th, lo_tl, h[0], z
                                ),
                                0,
                                ...,
                                hi_th=hi_th,
                                lo_tl=lo_tl,
                                h=h,
                                z=z,
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda hi_th: hi_th[0],
                                th,
                                ...,
                                hi_th=hi_th,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda lo_tl: lo_tl[0],
                                tl,
                                ...,
                                lo_tl=lo_tl,
                            )

                        tl = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                            tl,
                            ...,
                            l=l,
                            z=z,
                            tl=tl,
                        )
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1,
                            lambda h, l, th, z: a_mul(xp, device, h, l, th, z),
                            0,
                            ...,
                            h=h,
                            l=l,
                            th=th,
                            z=z,
                        )
                        l[0] = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tl, z, l: utils.mul_add_float64(xp, tl, z, l[0]),
                            l[0],
                            ...,
                            tl=tl,
                            z=z,
                            l=l,
                        )
                        if True:  # scope
                            lo_tl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            lo_tl_0 = [tl]
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond_0_1,
                                lambda h, lo_tl_0, p, a_0: fast_two_sum(
                                    xp,
                                    device,
                                    h,
                                    lo_tl_0,
                                    utils._index_flat(
                                        xp,
                                        p,
                                        xp.astype(
                                            (
                                                (a_0)
                                                // (
                                                    xp.full(
                                                        (),
                                                        2,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            + (
                                                xp.full(
                                                    (), 4, dtype=xp.int32, device=device
                                                )
                                            ),
                                            xp.uint64,
                                        ),
                                    ),
                                    h[0],
                                ),
                                0,
                                ...,
                                h=h,
                                lo_tl_0=lo_tl_0,
                                p=p,
                                a_0=a_0,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda lo_tl_0: lo_tl_0[0],
                                tl,
                                ...,
                                lo_tl_0=lo_tl_0,
                            )

                        l[0] = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda l, tl: (l[0]) + (tl),
                            l[0],
                            ...,
                            l=l,
                            tl=tl,
                        )

                    a_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda a_0: (
                            (a_0) - (xp.full((), 2, dtype=xp.int32, device=device))
                        ),
                        a_0,
                        ...,
                        a_0=a_0,
                    )
                    if xp.all(break_0_1):
                        break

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
            a_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            a_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), 7, dtype=xp.int32, device=device),
                a_0_1,
                ...,
            )
            if True:  # scope
                break_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                    (), dtype=xp.bool, device=device
                )
                break_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    break_0_1_2,
                    ...,
                )
                while True:
                    if True:  # scope
                        cond_0_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda a_0_1: utils._cast_bool(
                                xp,
                                (a_0_1)
                                < (xp.full((), 1, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2_3_4_5,
                            ...,
                            a_0_1=a_0_1,
                        )
                        if xp.any(cond_0_0_1_2_3_4_5):
                            if True:  # scope
                                break_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0_1_2,
                                    ...,
                                )
                                if xp.all(break_0_1_2):
                                    break

                                cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4_5,
                                    ...,
                                )

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda cond_0_1, break_0_1_2: (cond_0_1) & (~(break_0_1_2)),
                            cond_0_1,
                            ...,
                            cond_0_1=cond_0_1,
                            break_0_1_2=break_0_1_2,
                        )

                    if True:  # scope
                        if True:  # scope
                            hi_th_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            hi_th_0 = [th]
                            lo_tl_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            lo_tl_0_1 = [tl]
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond_0_1,
                                lambda hi_th_0, lo_tl_0_1, h, z: a_mul(
                                    xp, device, hi_th_0, lo_tl_0_1, h[0], z
                                ),
                                0,
                                ...,
                                hi_th_0=hi_th_0,
                                lo_tl_0_1=lo_tl_0_1,
                                h=h,
                                z=z,
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda hi_th_0: hi_th_0[0],
                                th,
                                ...,
                                hi_th_0=hi_th_0,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda lo_tl_0_1: lo_tl_0_1[0],
                                tl,
                                ...,
                                lo_tl_0_1=lo_tl_0_1,
                            )

                        tl = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                            tl,
                            ...,
                            l=l,
                            z=z,
                            tl=tl,
                        )
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond_0_1,
                            lambda h, l, th, z: a_mul(xp, device, h, l, th, z),
                            0,
                            ...,
                            h=h,
                            l=l,
                            th=th,
                            z=z,
                        )
                        l[0] = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda tl, z, l: utils.mul_add_float64(xp, tl, z, l[0]),
                            l[0],
                            ...,
                            tl=tl,
                            z=z,
                            l=l,
                        )
                        if True:  # scope
                            lo_tl_0_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            lo_tl_0_0 = [tl]
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond_0_1,
                                lambda h, lo_tl_0_0, p, a_0_1: fast_two_sum(
                                    xp,
                                    device,
                                    h,
                                    lo_tl_0_0,
                                    utils._index_flat(
                                        xp,
                                        p,
                                        xp.astype(
                                            (a_0_1)
                                            - (
                                                xp.full(
                                                    (), 1, dtype=xp.int32, device=device
                                                )
                                            ),
                                            xp.uint64,
                                        ),
                                    ),
                                    h[0],
                                ),
                                0,
                                ...,
                                h=h,
                                lo_tl_0_0=lo_tl_0_0,
                                p=p,
                                a_0_1=a_0_1,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda lo_tl_0_0: lo_tl_0_0[0],
                                tl,
                                ...,
                                lo_tl_0_0=lo_tl_0_0,
                            )

                        l[0] = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda l, p, a_0_1, tl: (
                                (l[0])
                                + (
                                    (
                                        utils._index_flat(
                                            xp, p, xp.astype(a_0_1, xp.uint64)
                                        )
                                    )
                                    + (tl)
                                )
                            ),
                            l[0],
                            ...,
                            l=l,
                            p=p,
                            a_0_1=a_0_1,
                            tl=tl,
                        )

                    a_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda a_0_1: (
                            (a_0_1) - (xp.full((), 2, dtype=xp.int32, device=device))
                        ),
                        a_0_1,
                        ...,
                        a_0_1=a_0_1,
                    )
                    if xp.all(break_0_1_2):
                        break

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
            lo_tl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1_2 = [tl]
            utils._apply_where_else_fill_with_out(
                xp,
                cond_0_1,
                lambda h, lo_tl_0_1_2, z: a_mul(xp, device, h, lo_tl_0_1_2, h[0], z),
                0,
                ...,
                h=h,
                lo_tl_0_1_2=lo_tl_0_1_2,
                z=z,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lo_tl_0_1_2: lo_tl_0_1_2[0],
                tl,
                ...,
                lo_tl_0_1_2=lo_tl_0_1_2,
            )

        l[0] = utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
            l[0],
            ...,
            l=l,
            z=z,
            tl=tl,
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
                return

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
            )


def cr_erf_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    z = xp.asarray(z, copy=True)
    exceptions: utils.ShapedArray[
        tuple[typing.Literal[5], typing.Literal[3]], Device, utils.float64
    ]
    exceptions = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.8677245158042577, dtype=xp.float64, device=device),
                    xp.full((), 0.7802329471695563, dtype=xp.float64, device=device),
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
                    xp.full((), 1.3461263912952595, dtype=xp.float64, device=device),
                    xp.full((), 0.9430520626189848, dtype=xp.float64, device=device),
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
                    xp.full((), 1.975168349637948, dtype=xp.float64, device=device),
                    xp.full((), 0.9947828311053847, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000006071908693624694,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.8445257001055797, dtype=xp.float64, device=device),
                    xp.full((), 0.9999424815655079, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000005528545462809469,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9948548540264539, dtype=xp.float64, device=device),
                    xp.full((), 0.8405539965384614, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000000000000000000025034997691081706,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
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
            i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            i = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 0, dtype=xp.int32, device=device), i, ...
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
                        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                            (), dtype=xp.bool, device=device
                        )
                        cond_0 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda i: utils._cast_bool(
                                xp,
                                (i) >= (xp.full((), 5, dtype=xp.int32, device=device)),
                            ),
                            cond_0,
                            ...,
                            i=i,
                        )
                        if xp.any(cond_0):
                            if True:  # scope
                                r_break = utils._apply_where_with_out(
                                    xp,
                                    cond_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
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
                        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda z, exceptions, i: utils._cast_bool(
                                xp,
                                (z)
                                == (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp, exceptions, xp.astype(i, xp.uint64)
                                        ),
                                        0,
                                    )
                                ),
                            ),
                            cond_0_0,
                            ...,
                            z=z,
                            exceptions=exceptions,
                            i=i,
                        )
                        if xp.any(cond_0_0):
                            h[0] = utils._apply_where_with_out(
                                xp,
                                cond_0_0,
                                lambda exceptions, i: utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(i, xp.uint64)
                                    ),
                                    1,
                                ),
                                h[0],
                                ...,
                                exceptions=exceptions,
                                i=i,
                            )
                            l[0] = utils._apply_where_with_out(
                                xp,
                                cond_0_0,
                                lambda exceptions, i: utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp, exceptions, xp.astype(i, xp.uint64)
                                    ),
                                    2,
                                ),
                                l[0],
                                ...,
                                exceptions=exceptions,
                                i=i,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return

                                cond_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0,
                                    ...,
                                )
                                r_break = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_break,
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

                    i = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda i: (i) + (xp.full((), 1, dtype=xp.int32, device=device)),
                        i,
                        ...,
                        i=i,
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

        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda z: utils._cast_bool(
                    xp, (z) < (xp.full((), 0.125, dtype=xp.float64, device=device))
                ),
                cond_0_0_1,
                ...,
                z=z,
            )
            if xp.any(cond_0_0_1):
                utils._apply_where_else_fill_with_out(
                    xp,
                    cond_0_0_1,
                    lambda h, l, z: cr_erf_accurate_tiny(xp, device, h, l, z),
                    0,
                    ...,
                    h=h,
                    l=l,
                    z=z,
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
                        return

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

        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: xp.floor((xp.full((), 8, dtype=xp.float64, device=device)) * (z)),
            v,
            ...,
            z=z,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: xp.astype(
                (xp.full((), 8, dtype=xp.float64, device=device)) * (z), xp.uint32
            ),
            i_0,
            ...,
            z=z,
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, v: (
                ((z) - (xp.full((), 0.0625, dtype=xp.float64, device=device)))
                - ((xp.full((), 0.125, dtype=xp.float64, device=device)) * (v))
            ),
            z,
            ...,
            z=z,
            v=v,
        )
        p: utils.ShapedArray[tuple[typing.Literal[27]], Device, utils.float64]
        p = utils._index_flat(
            xp,
            utils.Constant.eval(xp, device, C2),
            xp.astype(
                (i_0) - (xp.full((), 1, dtype=xp.uint32, device=device)), xp.uint64
            ),
        )
        h[0] = utils._apply_where_with_out(
            xp, cond, lambda p: utils._index_flat(xp, p, 26), h[0], ..., p=p
        )
        if True:  # scope
            j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            j = utils._apply_where_with_out(
                xp, cond, lambda: xp.full((), 17, dtype=xp.int32, device=device), j, ...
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
                        cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda j: utils._cast_bool(
                                xp,
                                (j) <= (xp.full((), 10, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2,
                            ...,
                            j=j,
                        )
                        if xp.any(cond_0_0_1_2):
                            if True:  # scope
                                break_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0,
                                    ...,
                                )
                                if xp.all(break_0):
                                    break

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
                            lambda cond, break_0: (cond) & (~(break_0)),
                            cond,
                            ...,
                            cond=cond,
                            break_0=break_0,
                        )

                    h[0] = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda h, z, p, j: utils.mul_add_float64(
                            xp,
                            h[0],
                            z,
                            utils._index_flat(
                                xp,
                                p,
                                xp.astype(
                                    (xp.full((), 8, dtype=xp.int32, device=device))
                                    + (j),
                                    xp.uint64,
                                ),
                            ),
                        ),
                        h[0],
                        ...,
                        h=h,
                        z=z,
                        p=p,
                        j=j,
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda j: (j) - (xp.full((), 1, dtype=xp.int32, device=device)),
                        j,
                        ...,
                        j=j,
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

        l[0] = utils._apply_where_with_out(
            xp, cond, lambda: xp.full((), 0, dtype=xp.float64, device=device), l[0], ...
        )
        if True:  # scope
            j_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            j_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), 10, dtype=xp.int32, device=device),
                j_0,
                ...,
            )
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
                        cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda j_0: utils._cast_bool(
                                xp,
                                (j_0)
                                <= (xp.full((), 7, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2_3,
                            ...,
                            j_0=j_0,
                        )
                        if xp.any(cond_0_0_1_2_3):
                            if True:  # scope
                                break_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0_1,
                                    ...,
                                )
                                if xp.all(break_0_1):
                                    break

                                cond_0_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3,
                                    ...,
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

                    if True:  # scope
                        if True:  # scope
                            hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            hi_th = [th]
                            lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            lo_tl = [tl]
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond,
                                lambda hi_th, lo_tl, h, z: a_mul(
                                    xp, device, hi_th, lo_tl, h[0], z
                                ),
                                0,
                                ...,
                                hi_th=hi_th,
                                lo_tl=lo_tl,
                                h=h,
                                z=z,
                            )
                            th = utils._apply_where_with_out(
                                xp, cond, lambda hi_th: hi_th[0], th, ..., hi_th=hi_th
                            )
                            tl = utils._apply_where_with_out(
                                xp, cond, lambda lo_tl: lo_tl[0], tl, ..., lo_tl=lo_tl
                            )

                        tl = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                            tl,
                            ...,
                            l=l,
                            z=z,
                            tl=tl,
                        )
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond,
                            lambda h, l, p, j_0, th: two_sum(
                                xp,
                                device,
                                h,
                                l,
                                utils._index_flat(
                                    xp,
                                    p,
                                    xp.astype(
                                        (xp.full((), 8, dtype=xp.int32, device=device))
                                        + (j_0),
                                        xp.uint64,
                                    ),
                                ),
                                th,
                            ),
                            0,
                            ...,
                            h=h,
                            l=l,
                            p=p,
                            j_0=j_0,
                            th=th,
                        )
                        l[0] = utils._apply_where_with_out(
                            xp, cond, lambda l, tl: (l[0]) + (tl), l[0], ..., l=l, tl=tl
                        )

                    j_0 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda j_0: (
                            (j_0) - (xp.full((), 1, dtype=xp.int32, device=device))
                        ),
                        j_0,
                        ...,
                        j_0=j_0,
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

        if True:  # scope
            j_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            j_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), 7, dtype=xp.int32, device=device),
                j_0_1,
                ...,
            )
            if True:  # scope
                break_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                    (), dtype=xp.bool, device=device
                )
                break_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    break_0_1_2,
                    ...,
                )
                while True:
                    if True:  # scope
                        cond_0_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda j_0_1: utils._cast_bool(
                                xp,
                                (j_0_1)
                                < (xp.full((), 0, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            j_0_1=j_0_1,
                        )
                        if xp.any(cond_0_0_1_2_3_4):
                            if True:  # scope
                                break_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    break_0_1_2,
                                    ...,
                                )
                                if xp.all(break_0_1_2):
                                    break

                                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_0_1_2_3_4,
                                    ...,
                                )

                        cond = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda cond, break_0_1_2: (cond) & (~(break_0_1_2)),
                            cond,
                            ...,
                            cond=cond,
                            break_0_1_2=break_0_1_2,
                        )

                    if True:  # scope
                        if True:  # scope
                            hi_th_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            hi_th_0 = [th]
                            lo_tl_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            lo_tl_0 = [tl]
                            utils._apply_where_else_fill_with_out(
                                xp,
                                cond,
                                lambda hi_th_0, lo_tl_0, h, z: a_mul(
                                    xp, device, hi_th_0, lo_tl_0, h[0], z
                                ),
                                0,
                                ...,
                                hi_th_0=hi_th_0,
                                lo_tl_0=lo_tl_0,
                                h=h,
                                z=z,
                            )
                            th = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda hi_th_0: hi_th_0[0],
                                th,
                                ...,
                                hi_th_0=hi_th_0,
                            )
                            tl = utils._apply_where_with_out(
                                xp,
                                cond,
                                lambda lo_tl_0: lo_tl_0[0],
                                tl,
                                ...,
                                lo_tl_0=lo_tl_0,
                            )

                        tl = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                            tl,
                            ...,
                            l=l,
                            z=z,
                            tl=tl,
                        )
                        utils._apply_where_else_fill_with_out(
                            xp,
                            cond,
                            lambda h, l, p, j_0_1, th: two_sum(
                                xp,
                                device,
                                h,
                                l,
                                utils._index_flat(
                                    xp,
                                    p,
                                    xp.astype(
                                        (xp.full((), 2, dtype=xp.int32, device=device))
                                        * (j_0_1),
                                        xp.uint64,
                                    ),
                                ),
                                th,
                            ),
                            0,
                            ...,
                            h=h,
                            l=l,
                            p=p,
                            j_0_1=j_0_1,
                            th=th,
                        )
                        l[0] = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda l, p, j_0_1, tl: (
                                (l[0])
                                + (
                                    (
                                        utils._index_flat(
                                            xp,
                                            p,
                                            xp.astype(
                                                (
                                                    (
                                                        xp.full(
                                                            (),
                                                            2,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    )
                                                    * (j_0_1)
                                                )
                                                + (
                                                    xp.full(
                                                        (),
                                                        1,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint64,
                                            ),
                                        )
                                    )
                                    + (tl)
                                )
                            ),
                            l[0],
                            ...,
                            l=l,
                            p=p,
                            j_0_1=j_0_1,
                            tl=tl,
                        )

                    j_0_1 = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda j_0_1: (
                            (j_0_1) - (xp.full((), 1, dtype=xp.int32, device=device))
                        ),
                        j_0_1,
                        ...,
                        j_0_1=j_0_1,
                    )
                    if xp.all(break_0_1_2):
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


def erf[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded error function for binary64 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = erf_impl(xp, device, x)
    return out


def erf_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ux: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ux = utils._view_float64_as_uint64(xp, t)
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
                    > (
                        xp.full((), 4618353132899493414, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0):
                os: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                os = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x: xp.copysign(
                        xp.full((), 1, dtype=xp.float64, device=device), x
                    ),
                    os,
                    ...,
                    x=x,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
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
                        ux=ux,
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
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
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
                        ux=ux,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda os: os, out, ..., os=os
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
                        lambda os: (
                            (os)
                            - (
                                (
                                    xp.full(
                                        (),
                                        0.00000000000000005551115123125783,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (os)
                            )
                        ),
                        out,
                        ...,
                        os=os,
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

        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda z: utils._cast_bool(
                    xp,
                    (z)
                    < (
                        xp.full(
                            (),
                            0.0000000000000000004336808689942018,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0,
                ...,
                z=z,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: utils._cast_bool(
                            xp, (x) == (xp.full((), 0, dtype=xp.float64, device=device))
                        ),
                        cond_0_1_0_1,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1, lambda x: x, out, ..., x=x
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

                y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda x: (utils.Constant.eval(xp, device, CH)) * (x),
                    y,
                    ...,
                    x=x,
                )
                sx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                sx = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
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
                    hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    hi_h = [h]
                    lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    lo_l = [l]
                    utils._apply_where_else_fill_with_out(
                        xp,
                        cond_0_0,
                        lambda hi_h, lo_l, sx: a_mul(
                            xp,
                            device,
                            hi_h,
                            lo_l,
                            utils.Constant.eval(xp, device, CH),
                            sx,
                        ),
                        0,
                        ...,
                        hi_h=hi_h,
                        lo_l=lo_l,
                        sx=sx,
                    )
                    h = utils._apply_where_with_out(
                        xp, cond_0_0, lambda hi_h: hi_h[0], h, ..., hi_h=hi_h
                    )
                    l = utils._apply_where_with_out(
                        xp, cond_0_0, lambda lo_l: lo_l[0], l, ..., lo_l=lo_l
                    )

                l = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda sx, l: utils.mul_add_float64(
                        xp, utils.Constant.eval(xp, device, CL), sx, l
                    ),
                    l,
                    ...,
                    sx=sx,
                    l=l,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda l, h, y: (
                        (l)
                        + (
                            (h)
                            - (
                                (y)
                                * (
                                    xp.full(
                                        (),
                                        81129638414606680000000000000000,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    ),
                    l,
                    ...,
                    l=l,
                    h=h,
                    y=y,
                )
                res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                res = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda l, y: utils.mul_add_float64(
                        xp,
                        l,
                        xp.full(
                            (),
                            0.00000000000000000000000000000001232595164407831,
                            dtype=xp.float64,
                            device=device,
                        ),
                        y,
                    ),
                    res,
                    ...,
                    l=l,
                    y=y,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda res: res, out, ..., res=res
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
            tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                h_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
                h_h = [h]
                l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_l = [l]
                tmp = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda h_h, l_l, z: cr_erf_fast(xp, device, h_h, l_l, z),
                    tmp,
                    ...,
                    h_h=h_h,
                    l_l=l_l,
                    z=z,
                )
                h = utils._apply_where_with_out(
                    xp, cond, lambda h_h: h_h[0], h, ..., h_h=h_h
                )
                l = utils._apply_where_with_out(
                    xp, cond, lambda l_l: l_l[0], l, ..., l_l=l_l
                )

            err = utils._apply_where_with_out(
                xp, cond, lambda tmp: tmp, err, ..., tmp=tmp
            )

        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        u = utils._apply_where_with_out(xp, cond, lambda h: h, u, ..., h=h)
        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(xp, cond, lambda l: l, v, ..., l=l)
        t = utils._apply_where_with_out(xp, cond, lambda x: x, t, ..., x=x)
        u = utils._apply_where_with_out(
            xp,
            cond,
            lambda u, t: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, u))
                ^ (
                    (utils._view_float64_as_uint64(xp, t))
                    & (xp.full((), 9223372036854775808, dtype=xp.uint64, device=device))
                ),
            ),
            u,
            ...,
            u=u,
            t=t,
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda v, t: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, v))
                ^ (
                    (utils._view_float64_as_uint64(xp, t))
                    & (xp.full((), 9223372036854775808, dtype=xp.uint64, device=device))
                ),
            ),
            v,
            ...,
            v=v,
            t=t,
        )
        left: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        left = utils._apply_where_with_out(
            xp,
            cond,
            lambda u, err, v: (u) + (utils.mul_add_float64(xp, err, -(u), v)),
            left,
            ...,
            u=u,
            err=err,
            v=v,
        )
        right: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        right = utils._apply_where_with_out(
            xp,
            cond,
            lambda u, err, v: (u) + (utils.mul_add_float64(xp, err, u, v)),
            right,
            ...,
            u=u,
            err=err,
            v=v,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda left, right: utils._cast_bool(xp, (left) == (right)),
                cond_0_0_1,
                ...,
                left=left,
                right=right,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda left: left, out, ..., left=left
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
            h_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            h_h_0 = [h]
            l_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_l_0 = [l]
            utils._apply_where_else_fill_with_out(
                xp,
                cond,
                lambda h_h_0, l_l_0, z: cr_erf_accurate(xp, device, h_h_0, l_l_0, z),
                0,
                ...,
                h_h_0=h_h_0,
                l_l_0=l_l_0,
                z=z,
            )
            h = utils._apply_where_with_out(
                xp, cond, lambda h_h_0: h_h_0[0], h, ..., h_h_0=h_h_0
            )
            l = utils._apply_where_with_out(
                xp, cond, lambda l_l_0: l_l_0[0], l, ..., l_l_0=l_l_0
            )

        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda x, h, l: xp.where(
                    utils._cast_bool(
                        xp, (x) >= (xp.full((), 0, dtype=xp.float64, device=device))
                    ),
                    (h) + (l),
                    (-(h)) + (-(l)),
                ),
                out,
                ...,
                x=x,
                h=h,
                l=l,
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
